"""The vision pre-pass (code/media_pass.py) with a stub client: no network, no key, temporary cache."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import helpers  # noqa: F401  (puts code/ on sys.path)
import media_pass as mp


class StubClient:
    def __init__(self, refuse=False):
        self.calls = 0
        self.refuse = refuse
        self.messages = SimpleNamespace(create=self.create)
        self.models = SimpleNamespace(retrieve=lambda m: SimpleNamespace(capabilities={"image_input": {"supported": True}}))

    def create(self, **kw):
        self.calls += 1
        self.last = kw
        usage = SimpleNamespace(input_tokens=1200, output_tokens=300, cache_creation_input_tokens=0,
                                cache_read_input_tokens=0)
        if self.refuse:
            return SimpleNamespace(content=[], stop_reason="refusal", usage=usage, model=mp.MODEL, _request_id="r")
        block = SimpleNamespace(type="tool_use", name="record_media_description", id="t1",
                                input={"summary": "A cup on a counter.", "on_screen_text": ["Order ahead"],
                                       "timeline": [{"start_s": 0, "end_s": 3, "shows": "cup"}],
                                       "first_product_or_demo_s": 0.0})
        return SimpleNamespace(content=[block], stop_reason="tool_use", usage=usage, model=mp.MODEL, _request_id="r")


class Pure(unittest.TestCase):
    def test_image_tokens(self):
        self.assertEqual(mp.image_tokens(360, 640), 13 * 23)
        self.assertEqual(mp.image_tokens(600, 600), 22 * 22)
        self.assertEqual(mp.image_tokens(1600, 1600), mp.image_tokens(800, 800))   # downscaled to MAX_EDGE

    def test_frame_times(self):
        t = mp.frame_times_ms(10.006, {2768, 3000, 3020, 4000})
        self.assertTrue({2768, 3000, 4000} <= set(t))   # distinct boundaries all kept, even 232 ms apart
        self.assertNotIn(3020, t)                       # a near-duplicate boundary (< 50 ms) merges
        self.assertNotIn(1000 * 3, [x for x in t if x not in {2768, 3000, 4000}])
        self.assertTrue(all(abs(g - b) >= 250 for g in t if g % 1000 == 0 and g not in {3000, 4000}
                            for b in (2768, 3000, 4000)))
        self.assertLessEqual(len(mp.frame_times_ms(200.0, set())), mp.MAX_FRAMES)
        self.assertLessEqual(len(mp.frame_times_ms(30.0, set(range(0, 30000, 100)))), mp.MAX_FRAMES)

    def test_inventory_covers_every_media_file(self):
        items = mp.inventory()
        self.assertEqual(len(items), 88)
        self.assertTrue(all(i["exists"] for i in items))
        self.assertEqual(sum(i["kind"] == "video" for i in items), 28)
        v = next(i for i in items if i["path"].endswith("scheduled-pickup-1094349916323568.mp4"))
        self.assertIn(3000, v["frames_ms"])          # case_01's segment boundary 00:03 is sampled

    def test_leaked_markup_is_rejected(self):
        from pydantic import ValidationError
        bad = {"summary": "s", "products": "One cup.</products>\n<parameter name=\"setting\">Brown backdrop."}
        with self.assertRaises(ValidationError):
            mp.MediaDescription.model_validate(bad)
        mp.MediaDescription.model_validate({"summary": "s", "on_screen_text": ["50% off <today>"]})  # plain text ok
        entry = {"sha256": "x", "model": mp.MODEL, "prompt_sha": "p", "description": bad}
        self.assertFalse(mp.cached_ok(entry, "x", "p"))

    def test_salvage_moves_leaked_fields(self):
        raw = {"summary": "s", "setting": 'Warm room.</setting>\n<parameter name="timeline">'
                                          '[{"start_s": 0.0, "end_s": 1.0, "shows": "woman"}]'}
        fixed = mp.salvage_leaked_fields(raw)
        d = mp.MediaDescription.model_validate(fixed)
        self.assertEqual(d.setting, "Warm room.")
        self.assertEqual(d.timeline[0].shows, "woman")
        self.assertIsNone(mp.salvage_leaked_fields({"summary": "clean"}))
        self.assertIsNone(mp.salvage_leaked_fields({"summary": "s", "setting": 'x</setting><parameter name="bogus">y'}))

    def test_media_section(self):
        cache = {"m/a.jpg": {"kind": "image", "description": {"summary": "s"}}}
        txt = mp.media_section({"ad_1": ["m/a.jpg"], "ad_2": ["m/none.jpg"]}, cache)
        self.assertIn('"ad_id":"ad_1"', txt)
        self.assertNotIn("ad_2", txt)
        self.assertIsNone(mp.media_section({"ad_2": ["m/none.jpg"]}, cache))


class Paid(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mediapass-"))
        self.patches = [mock.patch.object(mp, "CACHE_DIR", self.tmp),
                        mock.patch.object(mp, "DESCRIPTIONS", self.tmp / "descriptions.json"),
                        mock.patch.object(mp, "USAGE", self.tmp / "usage.jsonl")]
        for p in self.patches:
            p.start()
        self.image = next(i["path"] for i in mp.inventory() if i["kind"] == "image")
        self.video = "media/starbucks/scheduled-pickup-1094349916323568.mp4"

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_describes_caches_and_skips(self):
        client = StubClient()
        r = mp.run_pass(1.0, only=[self.image, self.video], client=client)
        self.assertEqual((r["described"], client.calls), (2, 2))
        cache = json.loads((self.tmp / "descriptions.json").read_text(encoding="utf-8"))
        self.assertEqual(cache[self.video]["description"]["summary"], "A cup on a counter.")
        self.assertTrue(cache[self.video]["frames_ms"])
        imgs = [c for c in client.last["messages"][0]["content"] if c["type"] == "image"]
        self.assertEqual(len(imgs), len(cache[self.video]["frames_ms"]))
        self.assertEqual(client.last["output_config"], {"effort": "low"})
        usage = [json.loads(x) for x in (self.tmp / "usage.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual({u["step"] for u in usage}, {"VISION"})
        r2 = mp.run_pass(1.0, only=[self.image, self.video], client=client)        # cached: no new calls
        self.assertEqual((r2["described"], client.calls), (0, 2))

    def test_budget_stops_before_spending(self):
        client = StubClient()
        with self.assertRaises(mp.BudgetExceeded):
            mp.run_pass(0.0001, only=[self.video], client=client)
        self.assertEqual(client.calls, 0)

    def test_refusal_is_recorded_not_cached(self):
        r = mp.run_pass(1.0, only=[self.image], client=StubClient(refuse=True))
        self.assertEqual(r["described"], 0)
        self.assertEqual(r["failed"][0]["error"], "refusal")
        self.assertFalse((self.tmp / "descriptions.json").exists())


if __name__ == "__main__":
    unittest.main()

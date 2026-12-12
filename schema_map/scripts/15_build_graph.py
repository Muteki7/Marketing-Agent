"""Step 15: render schema_map/graph.html from schema_map/catalog.json (self-contained, no external libraries).
Databases expand to tables and columns. Solid = declared, dashed = checked, dotted = guessed. Click a line for evidence."""
import json
from common import ROOT

cat = json.loads((ROOT / "schema_map" / "catalog.json").read_text(encoding="utf-8"))

# Slim the payload: drop per-file media dict and long samples.
nodes = []
for n in cat["nodes"]:
    nodes.append(dict(id=n["id"], database=n["database"], kind=n["kind"], rows=n["rows"], row_meaning=n["row_meaning"],
                      primary_key=n.get("primary_key", []),
                      columns=[dict(name=c["name"], type=c.get("type", ""), pk=c.get("pk", False),
                                    nulls=c.get("nulls"), distinct=c.get("distinct")) for c in n["columns"]]))
payload = dict(nodes=nodes, links=cat["links"], link_kinds=cat["link_kinds"])

POS = {
    "marketing_requests.csv": (20, 40), "sample_marketing_requests.csv": (20, 430), "sample_output.csv": (20, 800),
    "campaign_briefs": (330, 20), "case_scopes": (330, 190), "ad_limits": (330, 660),
    "delivery_report": (660, 250), "ads": (660, 650), "media": (990, 860),
    "outcome_reports": (990, 20), "secondary_reports": (990, 280), "video_segment_metrics": (990, 560),
    "ab_tests": (1270, 400),
}

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Schema map – Orchestrate December dataset</title>
<style>
 :root{--bg:#fafaf9;--ink:#1c1917;--mute:#78716c;--line:#57534e;--hi:#c2410c;--panel:#ffffff;
       --sqlite:#1d4ed8;--csv:#15803d;--markdown:#b45309;--files:#7e22ce}
 *{box-sizing:border-box} body{margin:0;font:13px/1.4 system-ui,Segoe UI,sans-serif;color:var(--ink);background:var(--bg);display:flex;height:100vh}
 #stage{flex:1;overflow:auto;position:relative} svg{display:block}
 #side{width:380px;border-left:1px solid #e7e5e4;background:var(--panel);overflow:auto;padding:14px 16px}
 h1{font-size:15px;margin:0 0 6px} h2{font-size:13px;margin:16px 0 6px;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}
 .btn{font:inherit;border:1px solid #d6d3d1;background:#fff;border-radius:6px;padding:3px 9px;cursor:pointer;margin:0 4px 4px 0}
 .btn:hover{border-color:var(--ink)}
 .node rect.box{fill:#fff;stroke-width:1.5} .node text{font-size:12px;fill:var(--ink);pointer-events:none}
 .node .hdr{cursor:pointer} .node .db{font-size:10.5px;fill:var(--mute)} .node .col{cursor:pointer;pointer-events:all}
 .node .col:hover{fill:var(--hi)} .node .pk{font-weight:600}
 .edge{fill:none;stroke:var(--line);stroke-width:1.4;opacity:.75} .edge.declared{stroke-dasharray:none}
 .edge.checked{stroke-dasharray:7 4} .edge.guessed{stroke-dasharray:1.5 4;stroke-linecap:round;stroke-width:2}
 .edge.sel{stroke:var(--hi);opacity:1;stroke-width:2.6} .edge.dim{opacity:.12}
 .hit{fill:none;stroke:transparent;stroke-width:12;cursor:pointer}
 dl{display:grid;grid-template-columns:120px 1fr;gap:3px 8px;margin:0} dt{color:var(--mute)} dd{margin:0;word-break:break-word}
 .legend svg{display:inline-block;vertical-align:middle;margin-right:6px}
 .li{padding:3px 4px;border-radius:4px;cursor:pointer;font-size:12px} .li:hover,.li.sel{background:#fff7ed}
 .tag{display:inline-block;font-size:10.5px;padding:0 5px;border-radius:3px;border:1px solid #d6d3d1;color:var(--mute);margin-left:4px}
 .muted{color:var(--mute)}
</style></head><body>
<div id="stage"><svg id="svg" width="1520" height="1100"></svg></div>
<aside id="side">
 <h1>Schema map</h1>
 <div class="muted">Click a database header to expand it into its table and columns. Drag a header to move it.
  Click a line (or an item in the list) for its evidence. Click a column to highlight its links.</div>
 <div style="margin-top:8px"><button class="btn" id="expand">Expand all</button><button class="btn" id="collapse">Collapse all</button><button class="btn" id="clear">Clear selection</button></div>
 <h2>Legend</h2>
 <div class="legend">
  <div><svg width="46" height="10"><line x1="0" y1="5" x2="46" y2="5" stroke="#57534e" stroke-width="2"/></svg>declared in schema (primary keys only)</div>
  <div><svg width="46" height="10"><line x1="0" y1="5" x2="46" y2="5" stroke="#57534e" stroke-width="2" stroke-dasharray="7 4"/></svg>checked by matching values</div>
  <div><svg width="46" height="10"><line x1="0" y1="5" x2="46" y2="5" stroke="#57534e" stroke-width="2.4" stroke-dasharray="1.5 4" stroke-linecap="round"/></svg>guessed (naming / free text)</div>
  <div class="muted" style="margin-top:4px">No FOREIGN KEY is declared in any database, so every cross-table line is checked or guessed.</div>
 </div>
 <h2 id="dtitle">Details</h2><div id="detail" class="muted">Nothing selected.</div>
 <h2>All links</h2><div id="list"></div>
</aside>
<script>
const DATA = __DATA__;
const POS = __POS__;
const COLOR = {sqlite:'var(--sqlite)',csv:'var(--csv)',markdown:'var(--markdown)',files:'var(--files)'};
const W = 230, HDR = 44, ROW = 16;
const svg = document.getElementById('svg'), NS = 'http://www.w3.org/2000/svg';
const byId = Object.fromEntries(DATA.nodes.map(n => [n.id, n]));
const expanded = {}; let selLink = null, selCol = null;
const pos = {}; DATA.nodes.forEach(n => pos[n.id] = {x:(POS[n.id]||[40,40])[0], y:(POS[n.id]||[40,40])[1]});
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const el = (tag, attrs={}, parent=svg) => { const e = document.createElementNS(NS, tag);
  for (const [k,v] of Object.entries(attrs)) e.setAttribute(k, v); parent.appendChild(e); return e; };
const h = id => HDR + (expanded[id] ? byId[id].columns.length * ROW + 8 : 0);

function anchor(id, cols, towardX) {
  const p = pos[id], n = byId[id], right = towardX > p.x + W/2;
  const x = right ? p.x + W : p.x;
  if (expanded[id] && cols && cols.length) {
    const i = n.columns.findIndex(c => cols.some(k => c.name === k || k.startsWith(c.name)));
    if (i >= 0) return {x, y: p.y + HDR + i*ROW + ROW/2 + 2, right};
  }
  return {x, y: p.y + HDR/2, right};
}

function render() {
  svg.innerHTML = '';
  const gE = el('g'), gN = el('g');
  // edges
  DATA.links.forEach(l => {
    let d;
    if (l.source === l.target) {           // declared PK self-loop
      const p = pos[l.source], x = p.x + W, y = p.y + 14;
      d = `M${x},${y} c26,-14 26,22 0,14`;
    } else {
      const a = anchor(l.source, l.source_columns, pos[l.target].x + W/2);
      const b = anchor(l.target, l.target_columns, pos[l.source].x + W/2);
      const dx = Math.max(40, Math.abs(b.x - a.x) / 2);
      d = `M${a.x},${a.y} C${a.x + (a.right?dx:-dx)},${a.y} ${b.x + (b.right?dx:-dx)},${b.y} ${b.x},${b.y}`;
    }
    const touches = selCol && ((l.source === selCol.t && l.source_columns.some(c => c.startsWith(selCol.c))) ||
                               (l.target === selCol.t && l.target_columns.some(c => c.startsWith(selCol.c))));
    const cls = ['edge', l.kind, selLink === l.id || touches ? 'sel' : '', (selLink || selCol) && !(selLink === l.id || touches) ? 'dim' : ''].join(' ');
    el('path', {d, class: cls}, gE);
    const hit = el('path', {d, class: 'hit'}, gE);
    const t = document.createElementNS(NS, 'title'); t.textContent = `${l.kind}: ${l.source}.${l.source_columns.join('+')} → ${l.target}.${l.target_columns.join('+')}`; hit.appendChild(t);
    hit.addEventListener('click', ev => { ev.stopPropagation(); select(l.id); });
  });
  // nodes
  DATA.nodes.forEach(n => {
    const p = pos[n.id], g = el('g', {class: 'node', transform: `translate(${p.x},${p.y})`}, gN);
    el('rect', {class: 'box', width: W, height: h(n.id), rx: 7, stroke: COLOR[n.kind]}, g);
    el('rect', {width: W, height: HDR, rx: 7, fill: COLOR[n.kind], opacity: .09}, g);
    const hdr = el('rect', {class: 'hdr', width: W, height: HDR, fill: 'transparent'}, g);
    const t1 = el('text', {x: 10, y: 17, class: 'db'}, g); t1.textContent = `${n.database}  ·  ${n.kind}`;
    const t2 = el('text', {x: 10, y: 35, 'font-weight': 600}, g);
    t2.textContent = `${expanded[n.id] ? '▾' : '▸'} ${n.id}  (${Number(n.rows).toLocaleString()} rows)`;
    if (expanded[n.id]) n.columns.forEach((c, i) => {
      const ct = el('text', {x: 14, y: HDR + i*ROW + 13, class: 'col' + (c.pk ? ' pk' : '')}, g);
      ct.textContent = `${c.pk ? '🔑 ' : ''}${c.name}`;
      const ty = el('text', {x: W - 10, y: HDR + i*ROW + 13, 'text-anchor': 'end', class: 'db'}, g); ty.textContent = c.type;
      ct.addEventListener('click', ev => { ev.stopPropagation(); selCol = {t: n.id, c: c.name}; selLink = null; showColumn(n, c); render(); });
    });
    drag(hdr, n);
  });
}

function drag(handle, n) {
  handle.addEventListener('mousedown', e => {
    const sx = e.clientX, sy = e.clientY, ox = pos[n.id].x, oy = pos[n.id].y; let moved = false;
    const mv = ev => { const dx = ev.clientX - sx, dy = ev.clientY - sy; if (Math.abs(dx) + Math.abs(dy) > 3) moved = true;
      pos[n.id] = {x: Math.max(0, ox + dx), y: Math.max(0, oy + dy)}; if (moved) render(); };
    const up = () => { window.removeEventListener('mousemove', mv); window.removeEventListener('mouseup', up);
      if (!moved) { expanded[n.id] = !expanded[n.id]; showNode(n); render(); } };
    window.addEventListener('mousemove', mv); window.addEventListener('mouseup', up);
  });
}

const fmtRate = r => r == null ? '—' : (r * 100).toFixed(2).replace(/\.00$/, '') + '%';
function select(id) {
  selLink = id; selCol = null; const l = DATA.links.find(x => x.id === id);
  document.getElementById('dtitle').textContent = 'Link evidence';
  const rows = [
    ['Kind', `${l.kind} <span class="tag">${esc(DATA.link_kinds[l.kind])}</span>`],
    ['From', esc(`${l.source}.${l.source_columns.join(' + ')}`)], ['To', esc(`${l.target}.${l.target_columns.join(' + ')}`)],
    ['Match rate', fmtRate(l.match_rate) + (l.combined_match_rate != null ? ` (both request files: ${fmtRate(l.combined_match_rate)})` : '')],
    ['Unmatched rows', l.unmatched_rows ?? '—'], ['Cardinality', esc(l.cardinality ?? '—')],
  ];
  if (l.cardinality_detail) rows.push(['Detail', esc(l.cardinality_detail)]);
  if (l.unmatched_examples && l.unmatched_examples.length) rows.push(['Unmatched e.g.', esc(l.unmatched_examples.join(', '))]);
  if (l.unmatched_explained) rows.push(['Note', esc(l.unmatched_explained)]);
  rows.push(['Documented', l.documented_in_problem_statement ? 'yes – described in problem_statement.md' : 'no']);
  rows.push(['Evidence', esc(l.evidence)], ['Script', esc(l.script)]);
  document.getElementById('detail').innerHTML = '<dl>' + rows.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('') + '</dl>';
  document.querySelectorAll('.li').forEach(x => x.classList.toggle('sel', x.dataset.id === id));
  render();
}
function showNode(n) {
  document.getElementById('dtitle').textContent = 'Table';
  document.getElementById('detail').innerHTML = `<dl><dt>Table</dt><dd>${esc(n.id)}</dd><dt>Source</dt><dd>${esc(n.database)}</dd>
   <dt>Rows</dt><dd>${Number(n.rows).toLocaleString()}</dd><dt>Primary key</dt><dd>${esc(n.primary_key.join(', '))}</dd>
   <dt>One row is</dt><dd>${esc(n.row_meaning)}</dd></dl>`;
}
function showColumn(n, c) {
  document.getElementById('dtitle').textContent = 'Column';
  document.getElementById('detail').innerHTML = `<dl><dt>Column</dt><dd>${esc(n.id)}.${esc(c.name)}</dd><dt>Type</dt><dd>${esc(c.type)}</dd>
   <dt>Nulls</dt><dd>${c.nulls ?? '—'}</dd><dt>Distinct</dt><dd>${c.distinct ?? '—'}</dd><dt>Primary key</dt><dd>${c.pk ? 'yes' : 'no'}</dd></dl>`;
}
function list() {
  const order = {declared: 2, checked: 0, guessed: 1};
  document.getElementById('list').innerHTML = [...DATA.links].sort((a, b) => order[a.kind] - order[b.kind]).map(l =>
    `<div class="li" data-id="${esc(l.id)}"><span class="tag">${l.kind}</span> ${esc(l.source)}.${esc(l.source_columns.join('+'))} → ${esc(l.target)}.${esc(l.target_columns.join('+'))}</div>`).join('');
  document.querySelectorAll('.li').forEach(x => x.addEventListener('click', () => select(x.dataset.id)));
}
document.getElementById('expand').onclick = () => { DATA.nodes.forEach(n => expanded[n.id] = true); render(); };
document.getElementById('collapse').onclick = () => { DATA.nodes.forEach(n => expanded[n.id] = false); render(); };
document.getElementById('clear').onclick = () => { selLink = null; selCol = null; document.getElementById('detail').textContent = 'Nothing selected.';
  document.querySelectorAll('.li').forEach(x => x.classList.remove('sel')); render(); };
svg.addEventListener('click', () => {});
list(); render();
</script></body></html>
"""

data_js = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
html = HTML.replace("__DATA__", data_js).replace("__POS__", json.dumps(POS))
out = ROOT / "schema_map" / "graph.html"
out.write_text(html, encoding="utf-8")
print(f"wrote {out.relative_to(ROOT)} ({len(html):,} bytes) nodes={len(nodes)} links={len(payload['links'])}")

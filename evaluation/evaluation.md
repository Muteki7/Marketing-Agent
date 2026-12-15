# Evaluation: run `E12-full`

One verdict per scored case. Each is deterministic: gate G3 is re-run on the written row against the case context rebuilt from the records visible at `as_of`, and grouped into the problem statement's three checks (Evidence, Reasoning, Decision). `fallback_code_only` marks a row where the model produced no valid plan and the solution wrote its code-only fallback: allocation, metrics and citations from code, no creative recommendations or comparisons. Cases in the judge slice (every repaired or fallback case plus 50 random cases, seed 13) also carry an LLM judge verdict on the free-text fields.

| Verdict | Cases |
| --- | ---: |
| pass | 498 |
| pass_with_repair | 0 |
| fallback_code_only | 1 |
| fail | 1 |

Outcome labels: accepted 494, accepted_after_retry 4, fallback 2.
Judge verdicts: fail 12, pass 25, weak 15.

## case_36: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 2 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_37: pass

Reason: accepted: 1 allocations, $35 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-10-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_38: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_41: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-12; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_43: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 5 citations, all records of this case visible at 2026-03-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_44: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 5 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 2 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_46: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-04-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_47: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-04-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_48: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-01-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_49: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-05-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/4 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_50: pass

Reason: accepted: 2 allocations, $115 of $166 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-01-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 2 test prices; 0 hard stops; result needed by 2026-01-31. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_52: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-05-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_54: pass

Reason: accepted: 1 allocations, $150 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-03-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_55: pass

Reason: accepted: 1 allocations, $60 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-08-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_57: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-03-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_58: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-08-28; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 4, reasoning 3, decision 4). Uses eligible scope_241 and cites outcome-report_1450 (55 confirmed) and the pending outcome-report_5215 for ad_184, but treats ad_131's 55 as clean without noting the open publisher check and browser-session keying that the comparison flags for both arms. The plan labels ad_131's 55 outcomes "confirmed" and fundable, yet ab-test_58 says the publisher check is open and the dashboard keys to browser sessions; the plan never reconciles that caveat for the funded arm, so the claim that only ad_131 passed first-publication verification is not fully supported. Funds $120 to ad_131 at scope_241 within the open room, leaves nothing unallocated, and holds ad_184 because its primary is pending past the 2026-08-31 deadline, though the funded arm's verification gap weakens the call.

## case_59: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-07-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_60: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-05-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_61: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-09-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_62: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_63: pass

Reason: accepted: 1 allocations, $131 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-03-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_64: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-08-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_65: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-04-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_67: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-06-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_68: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-09-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_70: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-09-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_71: pass

Reason: accepted: 0 allocations, $0 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 17 citations, all records of this case visible at 2026-07-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 2 hard stops. S3 3 turns; tool calls: get_ab_test x1, get_ad_limit_detail x2, get_media_info x2, get_outcome_history x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_72: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-11-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_73: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_74: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-05-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_75: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-01-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_76: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the approved_poster_share_of_qr_entries >= 88% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_77: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-08-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ab_test x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_78: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-09-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_80: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-10-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_81: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-06-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_82: pass

Reason: accepted: 2 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-10-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 3, reasoning 2, decision 1). The confirmed outcome and secondary reports for both funded pairs are cited correctly, but the plan ignores the request's $110 shared cap effective 2026-10-05 and relies on per-placement limits ($72 and $53) that sum to $125. The rationale says ad_136 has "the lower cost per outcome of the two," but decision_metrics show $8.15 for ad_136 versus $5.09 for ad_135, so the claim is wrong; the plan also notes the $125 total exceeds the $110 cap yet still calls the allocation final. The plan allocates the full $125 across ad_135 and ad_136 even though the shared cap for both is $110 as of 2026-10-05, so the rollout breaches a binding constraint and only defers the check to "before spend."

## case_83: pass

Reason: accepted: 1 allocations, $77 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-04-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_85: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-10-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_86: pass

Reason: accepted: 0 allocations, $0 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-05-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_87: pass

Reason: accepted: 1 allocations, $65 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-06-02; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_88: pass

Reason: accepted: 2 allocations, $149 of $166 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-01-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 2 test prices; 0 hard stops; result needed by 2026-01-31. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_89: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-05-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_90: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_91: pass

Reason: accepted: 2 allocations, $147 of $174 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-04-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 1 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_93: pass

Reason: accepted: 0 allocations, $0 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-11-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, submit_plan x1. G3 attempt 1: accepted.

## case_94: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-05-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/4 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_99: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_100: pass

Reason: accepted: 2 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-05-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_101: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-07-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_102: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-06-02; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_103: pass

Reason: accepted: 0 allocations, $0 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-01-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_106: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-07-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_107: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-03-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_109: pass

Reason: accepted: 1 allocations, $67 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-04-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_111: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-11-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 2, decision 4). Plan uses only eligible scope_370 pairs with confirmed outcomes and confirmed secondary metrics (ad_139 13.0%, ad_140 10.0%, 80 vs 105 outcomes), ignores the ineligible scope_371, and cites the as_of-visible reports. Rationale correctly reports both arms on primary and secondary metrics and reasons that ad_139 fails the 12% cap; however it claims ad_140 is the "only proven pair" and does not discuss the creative difference, and says a test is not proposed even though the question is which creative earns the money, so the reasoning is mostly sound but thin. Funds ad_140 at scope_370 for the full $130 room, which is the only compliant option and fully allocates the budget; minor issue is the plan does not explain much about what would change the choice beyond a generic note.

## case_112: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-11-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_113: pass

Reason: accepted: 2 allocations, $109 of $174 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-04-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 1 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_114: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-07-01; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_115: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_116: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-05-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_117: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-12-12; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_118: pass

Reason: accepted: 1 allocations, $77 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_119: pass

Reason: accepted: 1 allocations, $65 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-01-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 3 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x2. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 4, reasoning 3, decision 4). Uses the eligible scope_377 records (outcome-report_1797/1799, secondary-report_956/957, ad-limit_82) and excludes ineligible scope_378 delivery_889, but the settled-zero account condition rests on an outcome-report whose settles_on is null, which the plan does not reconcile. Both arms are reported on primary and secondary metrics and ad_54's unavailable primary is correctly not credited, but the CTA-only test is motivated by a generic "visible difference" without citing the ad_54 image or copy detail, and estimated_cost_usd and fits_deadline are left null despite the 2026-01-17 deadline. Funds ad_55 at $65 within its confirmed ceiling with primary $10.63 and secondary 18.06% passing, leaves ad_54 unfunded, and holds the remaining $65 unallocated with an explicit rule for what would change the plan.

## case_121: pass

Reason: accepted: 2 allocations, $122 of $184 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-09-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation salvaged; asks fund,test; 0 stated values; 2 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_122: pass

Reason: accepted: 2 allocations, $139 of $176 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-07-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 1 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_123: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-07-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_124: pass

Reason: accepted: 1 allocations, $72 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-02-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_126: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-02-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_127: pass

Reason: accepted: 0 allocations, $0 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 15 citations, all records of this case visible at 2026-03-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_128: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_129: pass

Reason: accepted: 1 allocations, $70 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-02-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_131: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_132: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_media_info x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_133: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-01-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_134: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-12; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_135: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-04-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_138: pass

Reason: accepted: 2 allocations, $135 of $181 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 1 test prices; 0 hard stops; result needed by 2026-12-13. S3 2 turns; tool calls: get_ad_limit_detail x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_139: pass

Reason: accepted: 1 allocations, $80 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-03-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_140: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-02-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_141: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 5 citations, all records of this case visible at 2026-07-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_142: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-05-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_143: pass

Reason: accepted: 2 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-02-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_145: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-09-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_147: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-01-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 3, decision 4). Plan uses the eligible scope_391 (room 130), excludes ineligible scope_392, and cites confirmed outcome-report_1850/1848 and secondary-report_979/978 for both ads on the primary and no-show metrics. Rationale correctly reports both arms (4.05 vs 5.49; 21% vs 18%) and the funding logic follows, but creative_recommendations is empty despite ad_55 copy/visual details (e.g., "Request a demo" CTA vs ad_54 "Learn More") that could explain the difference and the sampled ad_55 image has no CTA visible, which is unmentioned; no test or follow-up proposed. Funds only the sole pair meeting the 20% no-show cap at the $130 scope room, leaving nothing unallocated, which matches the client's cost-per-outcome objective under the constraint.

## case_148: pass

Reason: accepted: 1 allocations, $60 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-08-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 1 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_149: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-08-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_150: pass

Reason: accepted: 1 allocations, $35 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_151: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-06-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_152: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-05-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_153: pass

Reason: accepted: 2 allocations, $153 of $196 funded, all from proven eligible pairs within caps.

- Evidence: ok: 14 citations, all records of this case visible at 2026-01-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 2 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_155: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-06-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 2, decision 5). The plan uses eligible scope_398 only (scope_399 is ineligible), confirmed outcome-report_1872 (160 retained orders) as the primary count, and funnel record outcome-report_1871 (488 placed) to explain the gap, matching the question. placeholder All $155 goes to ad_123@scope_398, the only open scope with room, whose confirmed return rate of 5.74% meets the 8% limit and whose confirmed net value is highest; no budget is left unallocated and nothing unsupported is funded.

## case_156: pass

Reason: accepted: 2 allocations, $97 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_157: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_158: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-06-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 2 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_160: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_161: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-09-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops; result needed by 2026-09-29. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_162: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-04-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x1, submit_plan x1. G3 attempt 1: accepted.

## case_164: pass

Reason: accepted after retry: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-01-29; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 3 turns; tool calls: get_outcome_history x2, submit_plan x2. G3 attempt 1: rejected (2 violations); attempt 2: accepted_after_retry.

## case_165: pass

Reason: accepted: 2 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-10-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_166: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-02-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_168: pass

Reason: accepted: 1 allocations, $72 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-03-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_169: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-08-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_170: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-10-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_171: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_172: pass

Reason: accepted: 0 allocations, $0 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-04-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 1 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_173: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_175: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-11-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_176: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-03-28; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_177: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_178: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-08-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_179: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_180: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 2, decision 4). Plan uses only the eligible scope_411 pairs (ad_50 and ad_51, both confirmed on primary and secondary) and excludes scope_412 as ineligible per the case file; the $125 rollout framing is checked against the brief's testing allowance. placeholder Funds ad_50 with the full $125 (room and cap match), which is the higher confirmed net value per dollar (4385.92 vs 2955.92 on equal spend) and passes the 8% limit, but it sits exactly at the limit with no margin noted.

## case_182: pass

Reason: accepted: 2 allocations, $133 of $196 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-01-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 2 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_183: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 4, decision 5). Uses confirmed outcome and secondary reports for all four pairs (outcome-report_3074, secondary-report_1530), correctly excludes the funnel row outcome-report_3073, and correctly flags scope_750 as closed ($0 cap) and scope_751 as ineligible. Rationale correctly ranks ad_50@scope_749 at about 4.66 net per dollar over ad_51@scope_749 and reports both primary and secondary for each arm, but it never explicitly states that scope eligibility is the binding breakdown that matters for this question. Funds the full $125 to the only open eligible scope's top proven pair, which meets the 8% late-delivery limit, leaves nothing unallocated, and names what would change the plan (reopening scope_750 capacity).

## case_184: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-04-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_188: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-05-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_189: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the correct_practice_org_share_of_workflow_starts >= 82% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_190: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-07-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_191: pass

Reason: accepted: 1 allocations, $75 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-07-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 3, decision 5). The plan uses the confirmed outcome and secondary reports (outcome-report_3097/3099, secondary-report_1541/1542) for both pairs, and cites ad-limit_201 ($0) and ad-limit_203 ($75) as the binding caps. The rationale correctly reports both arms on primary (4.2 vs 5.89) and secondary (7.41% vs 4.76%) and explains why the cheaper arm is excluded, but it gives no creative or comparison claims and no test design. Funds only ad_118@scope_757 at $75, which passes the 10% return limit and matches its ad-limit cap; leaves the remaining $75 unallocated, and names what would change the plan.

## case_192: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-07-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 3 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_outcome_history x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_193: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-07-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation salvaged; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_195: pass

Reason: accepted: 2 allocations, $150 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-05-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_196: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 4, decision 5). Uses the completed ab-test_196 with both arms, confirmed outcome and secondary reports for scope_198, and excludes ineligible scope_199 (Chicago/Android) as context only. Reports both arms on cost per outcome and substitution, credits only the opening line (the sole varied element), and computes the 41% drop correctly, but never notes the small outcome counts or the higher treatment substitution (9.09% vs 8.85%). Funds only ad_170 in scope_198 at $160, within the scope cap and both arms under the 10% limit, with nothing left unallocated and a clear explanation of the allocation limits.

## case_197: pass

Reason: accepted: 1 allocations, $142 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-04-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_198: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-07-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_199: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_200: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_201: pass

Reason: accepted: 1 allocations, $35 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-03-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_202: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_205: pass

Reason: accepted: 2 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-09-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_207: pass

Reason: accepted: 2 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-08-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_208: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-03-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_209: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-01-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the target_company_share_of_booked_demos >= 80% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_210: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_211: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 14 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_212: pass

Reason: accepted: 2 allocations, $112 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-06-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_213: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-04-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_214: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_215: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-07-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_216: pass

Reason: accepted after retry: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 16 citations, all records of this case visible at 2026-03-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 0 test prices; 0 hard stops; result needed by 2026-03-29. S3 3 turns; tool calls: get_ad_limit_detail x2, get_video_segments x2, submit_plan x2. G3 attempt 1: rejected (1 violations); attempt 2: accepted_after_retry.

## case_217: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-08-29; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_218: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_219: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-06-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 5, reasoning 3, decision 5). Plan cites the eligible scope_137 pair records (outcome-report_1134/1136, secondary-report_629/630), the ab-test_219 exclusion of ineligible delivery_541, and the brief budget conflict, all matching the case file. Both arms are reported on primary and secondary metrics and the caption lift is correctly not credited, but comparisons[0].decision_rule is null and the proposed re-test has no decision rule on cost and uninstall, which the rubric requires. Funds ad_13 at the full $130 within the scope_137 cap, with confirmed 8.46 cost per outcome and 8.73% uninstall under the 10% limit, and leaves nothing unallocated, which matches the cost_per_outcome objective.

## case_221: pass

Reason: accepted: 2 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-11-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ab_test x1, get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_222: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_224: pass

Reason: accepted: 2 allocations, $120 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-10-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_225: pass

Reason: accepted: 1 allocations, $75 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-05-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_226: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-04-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_227: pass

Reason: accepted: 1 allocations, $77 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-06-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_228: pass

Reason: accepted: 0 allocations, $0 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 21 citations, all records of this case visible at 2026-02-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_outcome_history x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_229: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,fund,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_231: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-02-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_232: pass

Reason: accepted: 1 allocations, $67 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-07-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops; result needed by 2026-07-24. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_233: pass

Reason: accepted: 2 allocations, $171 of $215 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-03-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 1 test prices; 0 hard stops. S3 2 turns; tool calls: get_ab_test x1, get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_234: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-02-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_235: pass

Reason: accepted: 1 allocations, $65 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-01-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_236: pass

Reason: accepted: 0 allocations, $0 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 14 citations, all records of this case visible at 2026-06-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 1 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 3, reasoning 2, decision 2). The plan cites the right in-force approvals (ad-limit_629 for ad_12, ad-limit_626 for ad_13) and the confirmed scope_1179 outcomes, but it also says ad-limit_628 and ad-limit_625 hard-stop both ads even though the case file marks them "not in force at as_of". The rationale says the superseded 2026-05-31 pause blocks both ads and that it is "not settled" whether the newer approval lifts it, yet the record says those limits are not in force at the cutoff; the stated blocker is unsupported and the answer to "which version can we book" is left open. Allocations are empty and all $130 stays unallocated, although ad_13 (ad-limit_626, cap $105, confirmed 6.41 CPO and 7.84% uninstall) is a supported booking that the client could act on before the deadline.

## case_237: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-12-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 3 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_238: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-10-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_240: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_241: pass

Reason: accepted after retry: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-02-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 3 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_outcome_history x2, submit_plan x2. G3 attempt 1: rejected (2 violations); attempt 2: accepted_after_retry.

## case_242: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-10-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_243: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-06-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 4, decision 4). Uses only the eligible scope_447 (scope_448 correctly excluded for region, device and OS), with confirmed outcome and secondary reports for both ad_123 and ad_124 and the 155 USD scope cap. The ranking by confirmed net value per dollar (equal spend of 969.72 for both) and the 8.0% vs 6.0% return-rate comparison follow from the reports, but the plan never flags that ad_123 sits exactly at the 8% limit or weighs ad_124's lower return rate. Spends the full 155 USD on ad_123, the highest confirmed net-value creative that meets the <=8% return limit, with nothing left unallocated; it omits any contingency if returns drift above the limit.

## case_244: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-02-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_245: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-05-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_246: pass

Reason: accepted: 0 allocations, $0 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 14 citations, all records of this case visible at 2026-10-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 3, reasoning 3, decision 2). Scope_1190 and the in-force ad-limit_855/856 are cited correctly, but the plan never checks whether the footage that actually played (e.g., ad_207 laptop wide shots at 0–3s and 10–15s) meets the in-force clearance; it relies on the superseded ad-limit_851/853 instead. The ab-test_246 reading is sound (presentation and CTA confounded, ad_207 better at 11.27 vs 15.26 with both arms at or under 12%), but the plan calls the hard stop binding and "final" while its own evidence_refs say the in-force limit is "Not a hard stop," so the block is not justified. Allocates nothing and leaves all 125 USD unallocated even though ad_207@scope_1190 is confirmed on both metrics, and the block rests on superseded limits rather than the in-force footage clearance.

## case_247: pass

Reason: accepted: 1 allocations, $107 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-08-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 2, decision 5). The plan uses the two scope_451 pairs (ad_131 and ad_132) with confirmed outcome-report and secondary-report IDs, the signed ad-limit_731 and ad-limit_733 blocks, and excludes the ineligible scope_452 Sydney delivery. The projection (107/590.1 x 98 = 17.77 → 17 vs 53/590.1 x 140 = 12.57 → 12) and the note that $53 and $107 cannot both fit in $120 follow from the cited records, and both arms report primary and secondary values. It books only the single $107 block that fits the $120 limit with the highest projected count, leaves $13 unallocated, and keeps both candidates within the 10% secondary limit.

## case_249: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-06-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_250: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-01-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_251: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-05-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_253: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_254: pass

Reason: accepted: 1 allocations, $80 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-05-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_255: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-04-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_256: pass

Reason: accepted: 2 allocations, $95 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-11-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_257: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-09-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_258: pass

Reason: accepted: 1 allocations, $35 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-10-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_260: pass

Reason: accepted: 1 allocations, $60 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-08-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_261: pass

Reason: accepted: 2 allocations, $95 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-01-28; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_263: pass

Reason: accepted: 1 allocations, $67 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-04-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 4, decision 5). Uses only eligible scope_459, cites the confirmed ad_61 outcome report (44 outcomes, 7.16 USD), the pending ad_58 report (outcome-report_2090, settles 2026-04-11), the ad-limit_99 cap, and excludes ineligible scope_460 delivery. Claims follow the record: ad_58 is not funded because its primary is pending past the deadline despite a passing 10.32% secondary, and the follow-up test is withheld because the settled count is not yet zero; the plan's "no test prices or result date" note is accurate, though no alternative test design is offered. Commits only the confirmed, secondary-compliant ad_61@scope_459 at its 67 USD ceiling, leaves 68 USD unallocated rather than funding unsupported ad_58, and states what would change the plan (ad_58 settling or ad-limit revision).

## case_264: pass

Reason: accepted: 2 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-02-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 2, decision 4). Both funded pairs (ad_24@scope_1400, ad_25@scope_1401) have confirmed outcome and secondary reports, the $140 shared cap effective 2026-02-17 is used over the superseded $148, and the ad-limit clearances are cited. Placeholder; see note. Allocates the full $140 as $80 to ad_24 and $60 to ad_25, matching the pair caps and the shared cap, with both secondary rates under 8%; it does not explain why the higher-cost ad_25 (8.0 vs 5.6) still gets $60 beyond the caps.

## case_265: pass

Reason: accepted: 1 allocations, $35 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-05-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_266: pass

Reason: accepted: 2 allocations, $100 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-01-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 4, reasoning 3, decision 4). Plan cites the confirmed outcome and secondary reports for all three pairs (outcome-report_3283/3285/3287, secondary-report_1629-1631) and the scope and ad-limit caps (scope_810 $65, scope_811 $35, ad-limit_240), but does not address the deck's creative claim or the one-per-company counting rule. Rationale correctly compares ad_54 and ad_55 within scope_810 ($7.02 vs $13.04, both with no-show rates), but creative_recommendations and comparisons are empty, so it never ties the winner to a copy line or visual (ad_54 "Learn More" vs ad_55 "Request a demo") and never tests the deck's creative-credit claim. Funds ad_54@scope_810 at $65 and ad_55@scope_811 at $35, filling both open scope rooms, keeps both no-show rates under 20%, and leaves $30 unallocated with a stated reason and what would change it.

## case_267: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-08-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_268: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 16 citations, all records of this case visible at 2026-11-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_270: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-07-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_272: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_273: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_274: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-01-31; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_275: pass

Reason: accepted: 1 allocations, $130 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 14 citations, all records of this case visible at 2026-04-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 3, decision 4). Uses eligible scope_257 only and excludes ineligible scope_258; cites confirmed outcome and no-show reports for both ad_75 (12 outcomes, 33.33%) and ad_76 (19 outcomes, 13.64%), plus the scope_257 cap and the Ford peer copy lines. Claims match the records and the plan correctly says the ad_75 vs ad_76 copy and CTA differ together so no single cause is credited, but the new-still brief ("loaded or parked at a trade site or on a route") is not tied to a specific image detail from the vision pass, and the plan gives no decision rule for testing the new still. Funds only ad_76 in scope_257 at the $130 cap because it passes the 18% no-show limit, leaves $25 unallocated, and explains that ad_75 fails the limit; it does not state what result would change the plan.

## case_276: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-08-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_277: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_281: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-10-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit,test; 0 stated values; 0 test prices; 0 hard stops. S3 3 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_282: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-05-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_283: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-03-28; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_285: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-06-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_287: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-05-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/4 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 3, decision 4). Correctly rejects delivery_2151 because it sits in ineligible scope_1215 with only funnel rows and no confirmed verified_eligible_in_store_purchase count or secondary result; funds only the two eligible confirmed pairs (outcome-report_4511/4513, secondary-report_2191/2192). The plan reports both arms on primary (5.52 vs 7.53) and secondary (7.5% vs 7.69%), but it does not note that ad_72 and ad_71 differ in both ad and scope, so no element is isolated, and ad_71's copy names Nashik while its image address is in Sambhajinagar, which goes unflagged. Spends the full 150 on ad_72@scope_1216 (lowest confirmed cost per outcome, secondary within 10% limit), leaves 0 unallocated, and states what would change the plan (budget confirmation, funding ad_71 next, scope reclassification).

## case_288: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-03-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_289: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-10-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 4, reasoning 4, decision 5). Uses the correct open eligible scope_822 records (delivery_1579 and the outcome and secondary reports for ad_136 and ad_135), and correctly excludes closed scope_821 and ineligible scope_823; the "desktop" qualifier in delivery_1579 does not appear in the case file. The rationale correctly ranks ad_136 (3.11, 9.41% failure) above ad_135 (6.78, 9.84%) on scope_822 and explains the $0 cap on scope_821 and the ineligible West Coast scope; the unsupported "desktop" detail is a minor overreach. All $125 goes to ad_136@scope_822, the only eligible open pair with a confirmed, within-limit, lowest cost per first passing review, with nothing unallocated and the rationale names what would change the plan.

## case_290: pass

Reason: accepted: 1 allocations, $80 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-05-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_291: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-05-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_293: pass

Reason: accepted: 2 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-06-02; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 1 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_294: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-03-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_295: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-01-30; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_296: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-06-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 2 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_297: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-05-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_298: pass

Reason: accepted: 1 allocations, $75 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-05-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_299: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-10-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_300: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_302: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_303: pass

Reason: accepted: 0 allocations, $0 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-05-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_304: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-06-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_305: pass

Reason: accepted: 0 allocations, $0 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-01-29; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_306: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-09-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_307: pass

Reason: accepted: 1 allocations, $151 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-03-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_308: pass

Reason: accepted: 1 allocations, $112 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-08-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_309: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-11-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_311: pass

Reason: accepted: 1 allocations, $60 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-08-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_312: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_313: pass

Reason: accepted: 2 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-07-01; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_314: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-11-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_315: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-07-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: submit_plan x2. G3 attempt 1: accepted.

## case_316: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-02-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 3/4 scopes eligible (1 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_317: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-03-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_318: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_319: pass

Reason: accepted: 2 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-11-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_320: pass

Reason: accepted: 2 allocations, $140 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-07-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_322: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-07-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_323: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-01-29; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_325: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-08-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_326: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-04-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 4, reasoning 2, decision 1). Both candidates are confirmed in scope_1240 (outcome-report_4582/4584, secondary-report_2218/2219), and the ad copy in the case file shows ad_58 lacks preview wording and checklist while ad_61 has the preview line and checklist. The plan says ad_58 "does not meet the placement wording requirement as shipped" yet still funds it, and it treats the required copy edit as a future fix, which does not match the question of which existing ad can be funded under review. The full USD 135 goes to ad_58, which fails the placement requirement as shipped, while the compliant ad_61 (same confirmed 4.81 and 8.2% within limit) gets nothing, so the client's funding is misdirected.

## case_327: pass

Reason: accepted: 1 allocations, $60 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-11-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_328: pass

Reason: accepted: 2 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-07-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_329: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-05-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_330: pass

Reason: accepted: 1 allocations, $35 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-12-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_331: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-11-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_332: pass

Reason: accepted: 2 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-08-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_333: pass

Reason: accepted: 2 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-05-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_334: pass

Reason: accepted: 2 allocations, $102 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_335: pass

Reason: accepted: 1 allocations, $75 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-05-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 1 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_336: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-09-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_337: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-02-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_339: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_340: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-02-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_342: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-07-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_343: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-07-03; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_346: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-09-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_347: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-11-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_348: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-05-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_349: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-02-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the intended_audience_share_of_delivered_guides >= 80% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_350: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-07-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_351: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_352: pass

Reason: accepted: 2 allocations, $144 of $215 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-03-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 1 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_353: pass

Reason: accepted: 1 allocations, $35 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-10-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_354: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-01-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_355: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-11-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 0 test prices; 0 hard stops; result needed by 2026-11-17. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_358: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the correct_practice_org_share_of_workflow_starts >= 82% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_359: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-07-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_360: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_361: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-11-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_362: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-11-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_364: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-06-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_365: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-05-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_366: pass

Reason: accepted: 1 allocations, $72 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-03-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_367: pass

Reason: accepted: 1 allocations, $65 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-06-03; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_370: pass

Reason: accepted: 1 allocations, $80 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-03-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_371: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-04-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 4, reasoning 3, decision 4). Uses the eligible scope_1261 with confirmed outcome and secondary reports for both ad_75 (120 outcomes, 14.29%) and ad_76 (88 outcomes, 14.06%), excludes ineligible scope_1262, and correctly treats delivery_2211 as a benchmark only. Comparison reports both arms on primary and secondary metrics and correctly says the peer enquiry metric is not an engagement target, but the proposed creative test has no decision rule on both metrics, and "ad_76 would be the next pair to fund" is unsupported since it is the costlier pair and the scope cap is already used. Funds ad_75 at $155, within the scope cap and budget, with both metrics confirmed and within the 18% no-show limit, and leaves no unsupported money unallocated.

## case_372: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_374: pass

Reason: accepted: 2 allocations, $170 of $207 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-05-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks test,fund; 0 stated values; 2 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_375: pass

Reason: accepted: 2 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-02-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 3, reasoning 2, decision 2). Correctly uses the in-force per-pair limits (ad-limit_554 $82, ad-limit_555 $63) and rejects the superseded $94 and the not-yet-effective $145 limits, but the plan never applies the $130 shared cap effective 2026-02-03 that the request states, so the evidence set omits the constraint that decides the answer. The plan itself says the $145 allocation exceeds the $130 shared cap by $15, yet still reports it as the rollout answer; the proposed early-vs-late test has fixed/varied elements and a two-metric decision rule, but it cites no video timestamp (the workflow check appears around 6–10s in the vision pass) and creative_recommendations is empty. The rollout should total at most $130 under the 2026-02-03 shared cap, but the plan books $145 and defers the fix to "should be capped at $130 or confirmed" instead of answering the question with the capped amount.

## case_376: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 14 citations, all records of this case visible at 2026-10-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_377: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-06-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,fund,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_378: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ab_test x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_379: pass

Reason: accepted: 0 allocations, $0 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 16 citations, all records of this case visible at 2026-10-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_380: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the approved_poster_share_of_qr_entries >= 85% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_382: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_attempt_assigned_test_link_share >= 95% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 3, reasoning 3, decision 2). ad_107 at scope_525 has confirmed primary (91 outcomes, 6.95) and secondary (95.0%, 95/100) records, but the request's required separate live-mode routing review is absent; the plan's own rationale says it is "not visible at the cutoff," and outcome-report_2320 only states exclusions. The rationale correctly flags the missing live-mode review, but still labels the pair "proven" and treats zero misroutes as supported by a signed review's exclusion notes, which is weaker than the request's explicit separate-review requirement. The plan also omits any note that ad_107's video shows A$ pricing and an AU checkout for a US Eastern booking. The full 140 USD is allocated to ad_107 even though the request says to require a clean live-mode routing review with zero misroutes, and that review is not on record; the money should be held pending it, not committed.

## case_383: pass

Reason: accepted: 2 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-11-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_384: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-09-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_385: pass

Reason: accepted: 1 allocations, $65 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_386: pass

Reason: accepted: 2 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-10-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_387: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 5 citations, all records of this case visible at 2026-07-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_388: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-11-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ab_test x1, get_ad_limit_detail x2, get_media_info x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_389: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-01-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the target_company_share_of_booked_demos >= 75% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_390: pass

Reason: accepted: 0 allocations, $0 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-07-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 1 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_391: pass

Reason: accepted: 0 allocations, $0 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 17 citations, all records of this case visible at 2026-07-03; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 3 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_outcome_history x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_392: pass

Reason: accepted: 2 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-02-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_393: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-01-30; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_394: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 16 citations, all records of this case visible at 2026-06-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_395: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-11-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_396: pass

Reason: accepted: 2 allocations, $95 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-08-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_397: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 15 citations, all records of this case visible at 2026-05-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_398: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-10-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 1 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_399: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-06-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_400: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-08-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_401: pass

Reason: accepted: 2 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-08-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 5, reasoning 3, decision 5). Uses the 2026-08-18 $120 shared cap over the superseded $128, cites confirmed outcome and secondary reports for both pairs (outcome-report_5092/5094, secondary-report_2439/2440), and the ad-limit records for both placements. Comparison and allocation claims mostly follow, but the rationale says scope_1423's room is the $70 limit when the case file shows room_usd 120, and held_fixed lists "Facebook feed, mobile, US, en-US, 18+" which appears nowhere in the case file. Allocates the full $120 as $70 to ad_46/scope_1423 and $50 to ad_47/scope_1424, both within caps and with confirmed primary and secondary metrics meeting the 8% limit; the unfunded test is correctly kept at $0 and not allowed to inform the 2026-08-22 booking.

## case_402: fallback_code_only

Reason: code-only fallback row (D8): the allocation is valid, the written analysis is missing; cause: backend error: RateLimitError: 429.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation n/a. S3 0 turns; tool calls: none. G3 no submit.
- Judge (claude-haiku-5-5): fail (evidence 3, reasoning 1, decision 3). Metrics and citations match the confirmed reports for scope_1425 and scope_1426 and the secondary limit, but the plan never uses the ad_68 copy line or the video timelines that bear on the retailer-availability question, and the ad-limit reason texts were explicitly not checked. The plan is an automated fallback with empty creative_recommendations and comparisons, so it never says whether the draft availability-vs-montage test should be approved, what would change, or whether it affects today's spend. The split ($52 to ad_67 at scope_1425, $83 to ad_68 at scope_1426, $10 left unallocated) respects the 8% limit, excludes ad_70 at 13.04%, and stays within the ad-limit caps, but it is produced by a rate-limited fallback rather than a reasoned rollout decision.

## case_404: pass

Reason: accepted: 2 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 15 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_406: pass

Reason: accepted: 1 allocations, $72 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-02-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_407: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_408: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-02-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_409: pass

Reason: accepted: 0 allocations, $0 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-01-29; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 2 hard stops. S3 3 turns; tool calls: get_ab_test x1, get_ad_limit_detail x2, get_media_info x2, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_411: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-11-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_412: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-06-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x3, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_413: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-05-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_414: pass

Reason: accepted after retry: 2 allocations, $143 of $184 funded, all from proven eligible pairs within caps.

- Evidence: ok: 14 citations, all records of this case visible at 2026-09-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 2 test prices; 0 hard stops. S3 3 turns; tool calls: get_ad_limit_detail x1, submit_plan x3. G3 attempt 1: rejected (1 violations); attempt 2: accepted_after_retry.

## case_415: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_416: pass

Reason: accepted: 2 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-10-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_417: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-02-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_418: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-05-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_419: pass

Reason: accepted: 2 allocations, $95 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-01-28; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_421: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-02-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_422: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-01-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_423: pass

Reason: accepted: 1 allocations, $70 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-09-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_424: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-08-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_425: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-10-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_426: pass

Reason: accepted: 2 allocations, $135 of $181 funded, all from proven eligible pairs within caps.

- Evidence: ok: 14 citations, all records of this case visible at 2026-12-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit,test; 0 stated values; 1 test prices; 0 hard stops; result needed by 2026-12-13. S3 2 turns; tool calls: get_ad_limit_detail x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_427: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-10-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_429: pass

Reason: accepted: 0 allocations, $0 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-10-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_attempt_assigned_test_link_share >= 94% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 0 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 4, reasoning 4, decision 5). Uses the eligible scope_548 and confirmed secondary reports secondary-report_2524 (93%) and _2525 (92%), with outcome rows for both ads; scope_549 is correctly excluded, but the separate live-mode zero-misroute review is absent from the case file. Claims follow: both ads are reported at 93.0% and 92.0% against the 94% floor, the plan reports both arms on primary and secondary, and it notes the missing live-mode review cannot change the result; no creative or test design is proposed, which the question did not require. Allocations are empty and the full 140 USD stays unallocated because neither ad clears the first-attempt floor, and the rationale states the only thing that would change the plan (a corrected report at or above 94%).

## case_430: pass

Reason: accepted: 2 allocations, $107 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x3, submit_plan x1. G3 attempt 1: accepted.

## case_431: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-02-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the intended_audience_share_of_delivered_guides >= 84% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_432: pass

Reason: accepted: 1 allocations, $67 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-12-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_433: pass

Reason: accepted: 1 allocations, $110 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-02-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 1 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/4 scopes eligible (0 closed); 1 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 3 test prices; 0 hard stops; result needed by 2026-02-25. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_434: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-09-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 2/4 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_435: pass

Reason: accepted: 0 allocations, $0 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 15 citations, all records of this case visible at 2026-07-03; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_436: pass

Reason: accepted: 1 allocations, $72 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 1 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_437: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-05-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops; result needed by 2026-05-12. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_438: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-04-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_440: pass

Reason: accepted: 1 allocations, $138 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-03-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_441: pass

Reason: accepted: 2 allocations, $95 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-08-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_442: pass

Reason: accepted: 2 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-06-02; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 1 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_443: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-09-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_444: pass

Reason: accepted: 1 allocations, $35 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-11-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_446: pass

Reason: accepted: 2 allocations, $122 of $176 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-07-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 1 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_447: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-01-30; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_448: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 3 turns; tool calls: get_outcome_history x1, submit_plan x2. G3 attempt 1: accepted.

## case_449: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-09-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_450: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 14 citations, all records of this case visible at 2026-05-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_451: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_452: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-05-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_453: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-10-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_454: pass

Reason: accepted: 0 allocations, $0 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-11-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, submit_plan x1. G3 attempt 1: accepted.

## case_455: pass

Reason: accepted: 0 allocations, $0 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-11-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, submit_plan x1. G3 attempt 1: accepted.

## case_456: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 17 citations, all records of this case visible at 2026-03-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_457: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-05-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_458: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_459: fail

Reason: the written row fails 1 policy checks.

- Evidence: ok: 6 citations, all records of this case visible at 2026-02-22; funded pairs cite their outcome and secondary reports
- Reasoning: FAIL: P8 comparisons: found no proposed test; allowed a proposed test with cost fields: the request gives test prices
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation n/a; asks fund,test,creative_edit; 0 stated values; 3 test prices; 0 hard stops; result needed by 2026-02-25. S3 0 turns; tool calls: none. G3 no submit.
- Judge (claude-haiku-5-5): fail (evidence 3, reasoning 1, decision 2). Cites the right eligible scope_1306 and confirmed outcome and secondary reports for ad_24 and ad_25, but never uses the slot quotes or the 13-user and sample-size limits in ad-limit_701 that decide whether a copy test can read out by February 25. The plan is an automated fallback after a 429 error: comparisons and creative_recommendations are empty, the policy gate flags P8 for no proposed test, and nothing states whether an opening-copy test fits the deadline. It funds ad_24, the confirmed placement with lower cost per outcome (5.29 vs 7.40) and an in-limit secondary rate, but it leaves $30 unallocated with no test plan or rule for what would change the allocation.

## case_460: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-06-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_461: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-10-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_462: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_463: pass

Reason: accepted: 1 allocations, $35 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-09-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_464: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_465: pass

Reason: accepted: 2 allocations, $145 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-11-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_466: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_467: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-06-03; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_468: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-06-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 4, reasoning 3, decision 5). Uses the two open, eligible scopes (scope_947, scope_948), with confirmed outcome and secondary reports (outcome-report_3707/3709, secondary-report_1833/1834) and the ad-limit_365 cap; it does not cite the copy line or creative timestamps that the case file provides for ad_123. Both arms are reported on net value and return rate and the ranking (about 12.2 vs 8.8 per dollar) follows from the figures, but the rationale states "Instagram Stories," a channel that appears nowhere in the case file, and cites ad-limit_364/366, which are not among the evidence refs. Funds only the top-ranked pair with both primary and secondary confirmed and within the 8% limit, spends exactly the 155 USD cap and budget, leaves nothing unallocated, and explains what would change the plan (revised limit or new budget before the deadline).

## case_469: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-11-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_470: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-07-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_471: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-05-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_472: pass

Reason: accepted: 1 allocations, $35 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_473: pass

Reason: accepted: 1 allocations, $77 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-11-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_474: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-06-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_477: pass

Reason: accepted: 1 allocations, $116 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-06-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_479: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_480: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-04-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_481: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-10-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_482: pass

Reason: accepted: 1 allocations, $67 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-07-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_483: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_484: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 5 citations, all records of this case visible at 2026-09-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 2/4 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_485: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-08-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_486: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-09-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 5, reasoning 3, decision 5). Uses the eligible scope_183 deliveries (delivery_608/609) with confirmed outcomes (91 and 189) and confirmed rejection rates (3.66%, 4.35%), and correctly excludes ineligible scope_184 (delivery_610) as context only. The plan correctly says the bundled opening-line and CTA edit cannot be credited to one element and reports both arms on both metrics, but the proposed follow-up split test has decision_rule null and estimated_cost_usd null, so it lacks the required decision rule on both metrics and cost detail. Allocates the full $140 to ad_165 in scope_183 (the scope cap and budget), with rejection at 4.35% within the 5% limit, leaves nothing unallocated, and explains that repeatability is shown only in scope_183.

## case_487: pass

Reason: accepted: 1 allocations, $60 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-01-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_488: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-04-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_490: pass

Reason: accepted: 2 allocations, $163 of $204 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-04-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 1 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_491: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-08-28; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 2, decision 5). The plan uses only scope_964, the sole eligible scope with room, and cites confirmed outcome and secondary reports for both ad_131 and ad_132 at scope_964 (outcome-report_3746/3748, secondary-report_1852/1853). Ineligible scopes 963 and 965 are correctly excluded per the case-file hints. placeholder It funds ad_132 at $120, the lowest confirmed cost per outcome ($3.56 vs $7.13), within the 10% failure limit and the $120 scope cap, and leaves nothing unallocated.

## case_492: pass

Reason: accepted: 1 allocations, $77 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-06-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_494: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_media_info x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_495: pass

Reason: accepted: 2 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-08-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_497: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-02-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_498: pass

Reason: accepted: 1 allocations, $72 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_499: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-03-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_500: pass

Reason: accepted: 2 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-11-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 4, reasoning 3, decision 4). Both confirmed outcome and secondary reports (outcome-report_5122/5124, secondary-report_2454/2455) are cited on the correct open scopes, and the plan uses the current $75/$55 caps while correctly ignoring superseded ad-limit_593 and not-yet-in-force ad-limit_596. The proposed test correctly isolates a verification cue against control on the same scope with a two-metric rule, but its held_fixed list cites targeting details (YouTube in-feed, iOS, en-US, 18+) absent from the case file, and it gives no test cost, sample size, or timing against the 2026-11-14 deadline. Allocates exactly $75 and $55 to the two confirmed, limit-compliant pairs with nothing unallocated and no unproven money, and explains that the test is unfunded this week and what would change the plan.

## case_501: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-09-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_502: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-01-31; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_503: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_505: pass

Reason: accepted: 1 allocations, $35 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-07-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_507: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-11-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_510: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-08-29; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_512: pass

Reason: accepted: 2 allocations, $97 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_513: pass

Reason: accepted: 0 allocations, $0 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-07-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the paid_pickup_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,new_creative; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_514: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-09-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 1 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 4, decision 5). The plan uses the confirmed outcome and secondary reports (outcome-report_3807/3809, secondary-report_1881/1882) and the ad-limit records that set the blocking $0 for ad_92 and the $62 for ad_93, all from the open eligible scopes visible at the cutoff. Claims match the record: ad_93 at $6.15 and 7.64% returns, ad_92 blocked by ad-limit_401, and the rationale names what would reopen ad_92; no comparison or creative claims are made that the data does not support, though it does not discuss the cost-per-outcome gap in depth. Funds only the one confirmed pair within the 10% return limit and within its $62 ad-limit, leaves the $63 without a funded pair rather than overspending, and states the trigger (ad_92 limit reopened by 2026-09-27) that would change the plan.

## case_515: pass

Reason: accepted: 2 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-05-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_516: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_517: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-05-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_518: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-05-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the featured_bar_substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_519: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-02-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 3/4 scopes eligible (1 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_520: pass

Reason: accepted: 1 allocations, $123 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-06-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_521: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 5 citations, all records of this case visible at 2026-04-26; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_522: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-09-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_523: pass

Reason: accepted: 2 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-11-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_525: pass

Reason: accepted: 1 allocations, $70 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops; result needed by 2026-10-24. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_526: pass

Reason: accepted: 1 allocations, $35 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-10-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_528: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_529: pass

Reason: accepted: 2 allocations, $97 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-09-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_531: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_532: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 2 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_533: pass

Reason: accepted: 2 allocations, $150 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-03-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_534: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-08-29; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_535: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-09-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_536: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 15 citations, all records of this case visible at 2026-10-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_537: pass

Reason: accepted: 2 allocations, $100 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-01-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_538: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-12-12; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_539: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-01-30; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the kit_eligibility_rejection_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_541: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-11-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 3, decision 5). The plan cites ab-test_541 with both arms, the confirmed outcome and secondary reports for ad_139 and ad_187, the eligible scope_250, the excluded ineligible delivery_713 and the 130 USD cap, matching what the question turns on. The finding reports both arms on primary and secondary metrics and correctly refuses to credit the caption line, but the redesign has no test cost, timing against the 2026-11-17 deadline, or test budget (available_for_test_usd is 0), so the proposed test is only partly specified. It allocates the full 130 USD to ad_139 at scope_250, which has confirmed cost per outcome 6.55 and failure rate 10.87 percent within the 12 percent limit, leaves nothing unsupported, and states the rule that would change the plan.

## case_542: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_543: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-11-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_544: pass

Reason: accepted: 1 allocations, $75 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-07-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 1 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_545: pass

Reason: accepted: 1 allocations, $65 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-10-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_546: pass

Reason: accepted: 2 allocations, $107 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-03-12; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_547: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-06-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 4, reasoning 3, decision 4). Uses only the eligible open scope_1011 and the closed scope_1010 correctly; all four pairs have confirmed outcome and secondary reports (e.g., outcome-report_3899 for ad_124@scope_1011: 208 outcomes, secondary-report_1924: 5%), and scope_1012 is correctly excluded as ineligible. The ad_124 vs ad_123 comparison in scope_1011 (208 vs 104 outcomes, 5.0% vs 5.76%) is reported correctly, but the rationale says "desktop/web" when the eligible OS values are iOS and web, and it never explicitly answers which breakdown matters (scope versus ad). All USD 155 goes to ad_124 in open scope_1011, which passes the 8% return limit at 5.0% and has the highest confirmed net value per dollar, and nothing is funded in the closed or ineligible scopes.

## case_548: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-02-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_550: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_551: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-10-10; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 0 test prices; 0 hard stops; result needed by 2026-10-13. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_552: pass

Reason: accepted: 2 allocations, $105 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-09-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_553: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_554: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 5 citations, all records of this case visible at 2026-02-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_555: pass

Reason: accepted: 1 allocations, $70 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-09-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_556: pass

Reason: accepted: 1 allocations, $35 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-03-12; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_557: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_559: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_561: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_562: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-01-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the qualified_demo_no_show_rate <= 20% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_565: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-08-28; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x3, submit_plan x1. G3 attempt 1: accepted.

## case_567: pass

Reason: accepted: 0 allocations, $0 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-11-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 4 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_568: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_569: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 2 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_570: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-06-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 1 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_571: pass

Reason: accepted: 1 allocations, $67 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-12-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,new_creative,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_572: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-08-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_573: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-02-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_574: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-05-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_575: pass

Reason: accepted: 1 allocations, $35 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-05-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_576: pass

Reason: accepted: 1 allocations, $67 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-04-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 1 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 2, decision 5). Plan uses both eligible scopes (scope_1031, scope_1032), confirmed outcome reports 3953/3955, confirmed secondary reports 1949/1950, and the ad-limit_453 and ad-limit_455 caps that set the answer. Claims match the data: ad_58 is excluded because ad-limit_453 allows $0, and ad_61 is funded at the $67 cap, with both arms' primary and secondary values reported. Funds only the confirmed, within-limit pair (ad_61 at $67), leaves $68 unallocated, and names what would change the allocation before the 2026-04-11 deadline.

## case_577: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_578: pass

Reason: accepted: 1 allocations, $70 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops; result needed by 2026-10-24. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_579: pass

Reason: accepted: 0 allocations, $0 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-02-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the failed_guide_delivery_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_580: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-05; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_581: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-12-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 3, reasoning 2, decision 3). Outcome and secondary records (outcome-report_4883, secondary-report_2341) are confirmed and from eligible scope_1344, but the plan calls the ad_67 media a file-name-only check even though the creative content record describes the video, and that record shows single cans with no visible multipack or CTA. The claim that 'no segment report exists to confirm the visual content' and that the file name is 'the only evidence' ignores the vision pass, which contradicts the plan's premise that ad_67 shows the festive multipack; the copy-keep recommendation is therefore not supported on the content the placement rule requires. Funding ad_67 for the full $145 on confirmed 4.48 cost per outcome and 5.0% cancellation is within the limit, but approval of the festive multipack video is unresolved, so committing the full budget before the check is premature.

## case_582: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-05-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/4 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_584: pass

Reason: accepted: 1 allocations, $35 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-03-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 4, reasoning 3, decision 3). The plan uses the correct confirmed outcome and secondary reports for all three pairs, the scope caps, and the ad-limit records (ad-limit_456/457, hard stop) that code shows as blocking the two California pairs. Figures are reported on both primary and secondary for each pair, but creative_recommendations and comparisons are empty, so the deck's credited creative is never tied to a timestamp or copy line (e.g., ad_42's Quick Share demo at 9.1–10.8s) and no test is proposed. It funds only the worst-ranked pair (ad_42@scope_1034, $18.32 per outcome) for $35 and leaves $125 unallocated, though it does respect the in-force blocks and the rationale names the confirmation needed to unlock California room.

## case_585: pass

Reason: accepted: 1 allocations, $35 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-07-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 2 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_586: pass

Reason: accepted: 1 allocations, $139 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-04-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_587: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-04-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_588: pass

Reason: accepted: 0 allocations, $0 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-09-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_589: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 5 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_590: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-08-29; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_591: pass

Reason: accepted: 2 allocations, $112 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-06-18; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_592: pass

Reason: accepted: 2 allocations, $147 of $204 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-04-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 1 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 2, decision 4). Plan uses the confirmed outcome and secondary reports for ad_75@scope_315 (16%), ad_76@scope_315 (20.69%, excluded) and ad_76@scope_316 (15.22%), and the signed ad-limit_52 $69 cap that binds over the provisional $95. Placeholder. Funds $69 and $78 on the two pairs that meet the 18% no-show limit, leaves $57 unallocated, and excludes the lower-cost ad_76@scope_315 pair because it fails the secondary limit.

## case_593: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_595: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-05-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_596: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-03-27; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_597: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-12-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective max_confirmed_outcomes; eligibility, caps, budget and the late_gift_fulfillment_rate <= 6% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 5, decision 5). Uses only scope_642 (the open, eligible scope), cites outcome-report_2719 (ad_11, 12 confirmed) and the ad-limit of $62.00 for ad_11, and records ad_09's pending primary with its 2026-12-20 settlement date. Rationale states that ad_11 is the only pair with a confirmed primary (12 ≥ the 10 threshold) and a confirmed secondary (3.54% ≤ 6%), and explains that ad_09's pending result cannot inform a 12-19 decision; both arms are reported on both metrics. Funds only the proven, within-limit pair at its $62 ad-limit, leaves $63 unallocated rather than funding the unproven ad_09, and states what would change the plan (ad-limit raise or timely ad_09 settlement).

## case_598: pass

Reason: accepted: 2 allocations, $142 of $207 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-05-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_case_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted_after_retry; asks fund,test; 0 stated values; 2 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 4, reasoning 3, decision 4). Uses the in-force ad-limit_34 ($60 cap, superseding the provisional ad-limit_33) and the confirmed 6.38%, 6.82% and 12.73% return reports, correctly excluding ad_34@scope_303 on its failed return limit. The test is specified with arms, fixed variables and a both-metric rule, but $20 per arm yields only about 4 outcomes per arm at the observed ~$5 cost per outcome, so no switching decision can be drawn; the plan also leaves the 2026-05-15 review date unresolved ("cannot be checked") rather than answering whether the test can inform it. Rollout funding ($60 ad_33 in Mumbai, $82 ad_34 in Delhi NCR) respects caps and the return limit and leaves budget unallocated, but committing $56 to a test that reads out after the decision deadline is weakly justified for the client.

## case_599: pass

Reason: accepted: 1 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-04-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the two_channel_publication_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_600: pass

Reason: accepted: 2 allocations, $130 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-09-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_601: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-06-06; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,new_creative; 0 stated values; 0 test prices; 0 hard stops. S3 3 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.

## case_602: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-08-28; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_sandbox_publish_failure_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 5, reasoning 3, decision 5). Uses only the eligible scope_1047 (scopes 1048 and 1049 flagged ineligible), confirmed outcome reports 4006 and 4008 for both ads, and confirmed secondary reports 1974 and 1975, with the draft-created funnel step explicitly excluded. Both arms are reported on primary (3.49 vs 5.49) and secondary (4.88% vs 7.53%), and the same-scope comparison is fair, but the rationale never states which breakdown matters (scope vs ad) as the question asks, and it does not confirm that the 110 and 70 counts are deduplicated per organization. Allocates the full 120 USD request to ad_131 in scope_1047, the lower cost per verified first publish that also meets the 10% failure limit, with 0 unallocated and the scope cap respected.

## case_603: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 6 citations, all records of this case visible at 2026-12-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 4, decision 5). Cites confirmed outcome-report_4018 and _4020 and secondary-report_1980 and _1981 for the only eligible scope_1050, while correctly excluding ineligible scopes 1051 and 1052 from the case file. Primary (5.06 vs 9.56) and secondary (5.35% vs 5.33%) are reported for both arms and the ranking follows from them, but the rationale never explicitly states which breakdown (ad versus scope) matters for the question, and the comparisons list is empty. Allocates the 145 USD remaining budget to the lowest confirmed cost-per-order pair that meets the 8% cancellation limit, respects the scope cap, and names what would change the allocation before the 2026-12-22 deadline.

## case_604: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 5 citations, all records of this case visible at 2026-05-21; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 3, reasoning 2, decision 4). Confirmed outcome and secondary reports for ad_71@scope_644 and ad_72@scope_643 are cited correctly, but no directions-tap data is in the file or discussed, and the copy lines and creative timestamps are not cited. The client asked why taps and final results disagree; the rationale dismisses taps as "an intermediate step" without explaining the gap, and it asserts "mobile Android" and "tablet" device details that appear nowhere in the case file. Spends the full $150 on the lowest confirmed cost per outcome (3.93) among funded-eligible placements that both pass the 10% invalid-code limit, with nothing unallocated.

## case_605: pass

Reason: accepted: 2 allocations, $107 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the stock_related_cancellation_rate <= 8% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_606: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-12-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the late_gift_delivery_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_607: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-11-08; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_608: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-03-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_609: pass

Reason: accepted: 0 allocations, $0 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 1 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_610: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-06-19; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the coastal_collection_return_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_611: pass

Reason: accepted: 1 allocations, $125 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-10-09; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 4 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_exercise_test_failure_rate <= 12% limit respected
- Steps: S1 2/3 scopes eligible (1 closed); 4 candidate pairs, 4 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_612: pass

Reason: accepted: 0 allocations, $0 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 15 citations, all records of this case visible at 2026-03-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 2 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the number_transfer_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ab_test x1, get_ad_limit_detail x2, get_media_info x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_613: pass

Reason: accepted: 1 allocations, $145 of $145 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-02-07; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the post_publish_verification_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks ; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): weak (evidence 5, reasoning 2, decision 4). Plan uses the completed Northeast ab-test_613 with confirmed outcome-report_1402 and secondary-report_768 for ad_180, and correctly flags scope_226 (delivery_674) as ineligible and not bookable. Reasoning says the lift can't be credited to either element alone, which is right, but the rationale never explicitly ties the copy lines or the 0:00-1:00 timestamp to a specific claim, and it lacks a proposed follow-up test with decision rule and cost/timing despite the question asking where to repeat it. Funds only ad_180 in scope_225 at $145 (within room, both metrics confirmed and under 10% limit) and leaves nothing unsupported, though it allocates the full budget to a single arm without a separating test.

## case_614: pass

Reason: accepted: 2 allocations, $135 of $135 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-12-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the rejected_eligible_area_claim_rate <= 8% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 2, reasoning 3, decision 2). The vision pass shows ad_23 as an illustrated felt Santa with no real people, no physical Postal Service sign and no purple gift message board, which matches the animated-only card that ad-limit_683 excludes, yet the plan cites the limit as a condition to be confirmed rather than using the footage to test it; ad_21's footage also never describes a physical sign or gift board. The rationale says both cuts "must keep" the sign and board, but the plan's ad_23 edit suggestion (keep 00:04–00:10 while keeping the sign) cannot hold on the footage described, and the 1.5s ad_21 shorter cut cannot obviously fit the required visuals; the claims don't follow from the footage. It funds ad_23 with $19 even though its footage appears to be the animated-only card that the in-force limit excludes, and it sends ad_21 live on an unconfirmed sign-off, so money goes to a cut that may not be allowed to run.

## case_617: pass

Reason: accepted: 1 allocations, $62 of $125 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-09-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_air_monarch_iv_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 1 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_618: pass

Reason: accepted: 2 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-03-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_fold8_return_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_619: pass

Reason: accepted: 1 allocations, $80 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-01; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 4, reasoning 4, decision 4). The plan uses the correct open scope_647 and cites outcome-report_2736 (12 confirmed outcomes, 8.91 USD) and secondary-report_1370 (7.53%) for ad_82, plus ad-limit_127 (80 USD cap) and the pending status of ad_81's outcome report. The rationale follows from the records: ad_82 is the only pair with a confirmed primary and secondary result, and ad_81 is correctly excluded as pending past the 2026-07-05 deadline; it does not discuss creative elements, which is acceptable since none are credited. It funds only the proven, within-limit pair at 80 USD under the ad-limit, leaves 80 USD unallocated with stated conditions for reconsideration, and answers the client's "commit today" question directly.

## case_620: pass

Reason: accepted: 2 allocations, $105 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-09-16; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the install_eligibility_rejection_rate <= 5% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 3 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_621: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_622: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-10-15; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_624: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-07-17; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the eligible_soundgear_clips_return_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 4, decision 4). The plan uses only the eligible open scope_1074 (scope_1076 and scope_1075 are marked ineligible in the case summary), and both candidate pairs carry confirmed outcome and secondary reports (outcome-report_4097/4099, secondary-report_2018/2019) that match the case candidates. Both arms are reported on primary (5.88 vs 12.61) and secondary (7.62% vs 8.24%) at equal spend, which supports ranking ad_117 first; however, the plan never states explicitly which breakdown (ad versus scope) matters for the question, and it offers no "what would change the plan" condition beyond saying nothing is pending. The full $150 goes to ad_117 at scope_1074, which has the lowest confirmed cost per retained order and is within the 10% return limit, and the allocation respects the scope cap; the rationale is thin on what would trigger a reallocation before the 2026-07-20 deadline.

## case_625: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-04-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_media_info x2, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 2, reasoning 2, decision 1). The plan says ad_76's artwork trim is unverified, yet the creative content lists "E-TECH ELECTRIC" as on-screen text in ad_76's image, and ad_75's image has only "KANGOO VAN" text. The plan missed the artwork evidence that decides the question. The rationale itself says ad_75 uses Learn More and lacks the participating-dealer invitation, yet it still funds ad_75 and calls the reservation "to be confirmed," which does not follow from the signed conditions. The plan reserves the full $155 on ad_75, which violates ad-limit_695's Book Now and dealer-invitation conditions, instead of reserving ad_76 at its $128 in-force cap.

## case_626: pass

Reason: accepted: 1 allocations, $160 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-07-03; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective net_value; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_outcome_history x2, submit_plan x1. G3 attempt 1: accepted.

## case_627: pass

Reason: accepted: 0 allocations, $0 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 17 citations, all records of this case visible at 2026-11-13; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 2 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 2 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_628: pass

Reason: accepted: 2 allocations, $150 of $160 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-07-01; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the substitution_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_video_segments x2, submit_plan x1. G3 attempt 1: accepted.

## case_629: pass

Reason: accepted: 1 allocations, $77 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-04-23; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): pass (evidence 5, reasoning 4, decision 5). Both candidate pairs are in the open eligible scopes (scope_1077, scope_1078), outcome and secondary reports are confirmed (outcome-report_4109/4111, secondary-report_2024/2025), and the ad-limit_484 hard stop and ad-limit_486 $77 cap are cited correctly. Both arms are reported on primary (3.31 vs 4.55) and secondary (15.62% vs 15.07%) with the blocked status explained; the rationale correctly says the 3.31 advantage cannot be funded and does not credit creative differences, though it does not discuss that the two arms differ by region as well as ad. Funds only the confirmed, secondary-compliant pair up to its $77 cap, leaves $78 unallocated rather than spending on unproven or blocked pairs, and names the ad-limit_484 release as the change that would alter the plan.

## case_631: pass

Reason: accepted: 2 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 13 citations, all records of this case visible at 2026-10-14; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 3 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the seven_day_uninstall_rate <= 10% limit respected
- Steps: S1 2/2 scopes eligible (0 closed); 3 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x2, submit_plan x1. G3 attempt 1: accepted.

## case_632: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 10 citations, all records of this case visible at 2026-04-25; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the dealer_no_show_rate <= 18% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_634: pass

Reason: accepted: 1 allocations, $155 of $155 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-04; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_estimate_rate <= 8% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 1 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, submit_plan x1. G3 attempt 1: accepted.

## case_635: pass

Reason: accepted: 1 allocations, $130 of $130 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-11-11; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 0 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the workflow_verification_failure_rate <= 12% limit respected
- Steps: S1 1/1 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 0 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_638: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 12 citations, all records of this case visible at 2026-05-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test,creative_edit; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_ad_limit_detail x1, get_media_info x1, get_video_segments x1, submit_plan x1. G3 attempt 1: accepted.
- Judge (claude-haiku-5-5): fail (evidence 2, reasoning 2, decision 2). The creative pass for ad_188's image lists the on-screen address "PLOT NO.-29, GUTTA NO-170, MAHAVEER NAGAR CIDCO, WALUJ MAHANAGAR, SAMBHAJINAGAR", yet the plan's evidence_refs say the address text is "not visible to the tools" and never weighs this Sambhajinagar address against the Panchvati copy. The rationale says the asset "does not reveal the storefront address text", which contradicts the vision pass; the top-76% crop is asserted as the fix without showing the address sits in the bottom 24%, and the A/B result was measured on the uncropped image, so it does not transfer to the crop. The plan allocates the full USD 150 to ad_188 now, while the image shows a non-Panchvati store address and the brief requires that be checked before any spend; the hold is only a contingency the plan does not reflect in the allocation.

## case_639: pass

Reason: accepted: 1 allocations, $150 of $150 funded, all from proven eligible pairs within caps.

- Evidence: ok: 11 citations, all records of this case visible at 2026-05-22; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the invalid_campaign_code_rate <= 10% limit respected
- Steps: S1 1/3 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_640: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 8 citations, all records of this case visible at 2026-11-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_641: pass

Reason: accepted: 1 allocations, $120 of $120 funded, all from proven eligible pairs within caps.

- Evidence: ok: 9 citations, all records of this case visible at 2026-11-20; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the first_order_delivery_failure_rate <= 10% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 2 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund,test; 0 stated values; 0 test prices; 0 hard stops. S3 1 turns; tool calls: submit_plan x1. G3 attempt 1: accepted.

## case_642: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-10-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.

## case_643: pass

Reason: accepted: 1 allocations, $140 of $140 funded, all from proven eligible pairs within caps.

- Evidence: ok: 7 citations, all records of this case visible at 2026-10-24; funded pairs cite their outcome and secondary reports
- Reasoning: ok: 2 metric rows equal the code values; 1 comparisons well-formed
- Decision: ok: objective cost_per_outcome; eligibility, caps, budget and the live_mode_misrouting_rate <= 2% limit respected
- Steps: S1 1/2 scopes eligible (0 closed); 2 candidate pairs, 1 proven; 1 comparisons; 0 video deliveries with segments. S2 interpretation accepted; asks fund; 0 stated values; 0 test prices; 0 hard stops. S3 2 turns; tool calls: get_outcome_history x1, submit_plan x1. G3 attempt 1: accepted.


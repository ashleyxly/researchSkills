# Round 7: Literature Review Quality Check

## 1. Quality Check Summary

总体判断：这份文献综述可以作为进入下一阶段 idea generation 的输入，但不应直接作为论文 related work 定稿。它已经覆盖 cloud-edge LLM/SLM collaboration、prompt sanitization、local/token-level DP、cryptographic private inference、serving systems 和 benchmark/survey，但仍有三个限制：CCF status 未完全核验、核心论文多为 paper-page-level only、PRISM 等 direct competitors 必须 PDF-level deep read 后再生成具体 idea。

## 2. Missing Coverage

- CCS、USENIX Security、OSDI、SOSP、NSDI、EuroSys 没有保留强相关论文，需要后续更细 proceedings search。
- EMNLP/Findings EMNLP 的 prompt privacy 和 DP rewriting 方向覆盖不足。
- 真实 edge device energy/battery evaluation 覆盖不足。
- 隐式隐私泄露、attribute inference 和 reconstruction attack 相关 benchmark 还可以补充。
- 商业闭源 LLM API 的 black-box privacy wrapper 论文可能仍有遗漏。

## 3. Suspicious or Weak Entries

- LLM-PBE：与 inference privacy 不完全同一任务，更适合作为 evaluation/background，不应作为 direct competitor。
- General LLM privacy surveys：只作为 taxonomy/background，不进入核心 competitor。
- Splitwise：不解决 privacy，只作为 system/evaluation reference。
- EdgeShard：主要是协同推理/边缘计算，需要 PDF-level reading 确认是否有实质 privacy mechanism。

## 4. CCF Verification Needed

所有 `needs verification` 的 venue/rank 都需要后续核验，尤其：

- AAAI 2026 / PRISM
- ACL 2025 / PrivacyRestore
- ICML 2024 / Split-and-Denoise
- ICLR 2026 / DP-Fusion
- NeurIPS 2022 / Iron
- IEEE S&P 2024 / BOLT
- NDSS 2025 / BumbleBee
- NDSS 2026 / NEXUS
- ISCA 2024 / Splitwise
- Findings ACL 2022/2023 / THE-X, TextObfuscator, CusText
- PVLDB / LLM-PBE
- IEEE TPDS / Floe
- IEEE IoT Journal / EdgeShard

## 5. Papers That Need PDF-Level Reading

| Paper | Why PDF-Level Reading Is Needed |
|---|---|
| PRISM | closest competitor; need exact routing policy, privacy guarantee and experiments |
| PrivacyRestore | need exact removal/restoration mechanism and privacy leakage evaluation |
| Split-and-Denoise | need exact split point, LDP mechanism, utility loss and assumptions |
| Floe | need distinguish privacy claims from personalization/locality claims |
| CipherGPT | need protocol assumptions and scalability numbers |
| DP-Fusion | need formal token-level DP definition and applicability to prompts/cloud-edge |
| InferDPT | need closed-box DP mechanism and practical constraints |
| Casper | need privacy detection and web deployment details |
| BumbleBee/BOLT/Iron | need runtime/communication baselines |

## 6. Direct Competitor Risk Recheck

- PRISM remains High and may have been the most serious novelty threat. It should be treated as the first paper to deep read.
- PrivacyRestore remains High for prompt privacy but less direct for cloud-edge collaboration.
- Split-and-Denoise remains High for split+LDP.
- CipherGPT remains High if future claims use broad “private LLM inference”; otherwise it is a strong baseline rather than identical competitor.
- Floe remains High for cloud-edge collaboration, but privacy risk depends on whether it provides formal privacy beyond local specialization.
- DP-Fusion and InferDPT remain Medium-High method competitors.

## 7. Gap Quality Check

| Gap | Specific | Experimentally Verifiable | Clearly Different | Potential Contribution | Risk |
|---|---|---|---|---|---|
| Implicit Privacy-Aware Cloud Routing | yes | yes | depends on PRISM PDF read | strong | High |
| Black-Box Compatible Cloud-Edge Privacy Wrapper | yes | yes | yes vs split/internal methods | strong | Medium |
| Formal Privacy for Semantic Sketch Collaboration | yes | yes | yes if formalized beyond PRISM | strong | High |
| Multi-Route Privacy-Cost-Utility Optimization | yes | yes | yes if routes and objective are new | medium-strong | Medium-High |
| Edge-Side Utility Prediction and Repair | yes | yes | yes if tied to privacy-preserving inference | medium | Low-Medium |

## 8. Recommended Fixes Before Moving to Idea Generation

1. Treat PRISM, PrivacyRestore and Split-and-Denoise as mandatory deep reads before committing to any idea.
2. Keep all CCF status as `needs verification` until checked against a definitive CCF source.
3. Do not claim any experimental improvement or specific metric yet.
4. Keep LLM-PBE, surveys and Splitwise as background/evaluation references, not competitors.
5. For idea generation, require each idea to explicitly state how it differs from PRISM.

## 9. Final Decision

Needs minor fixes before idea generation.

Reason: the search is broad enough to support idea generation, but the novelty risk from PRISM/Split-and-Denoise/PrivacyRestore is high. Idea generation should proceed only with those competitors explicitly in view and with no unsupported citation or metric claims.

## Research Search State Update

- Current Round: Round 7
- Completed: quality check, risk recheck, gap check, final RESEARCH_LIT.md revision
- Next Round: complete
- Candidate Papers So Far: 23
- Core Papers Selected: 15
- Possible Direct Competitors Found: 7
- Verification Issues: CCF verification, PDF-level reading, publication status for some arXiv papers
- Waiting for User Confirmation: no; entire flow completed by explicit user instruction

当前 Round 已完成。整个论文调研流程结束。

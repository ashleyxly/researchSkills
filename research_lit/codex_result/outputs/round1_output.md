# Round 1: Search Strategy Planning

## 1. Search Goals

本次搜索覆盖以下论文类型：

- foundational papers: Transformer private inference, secure inference, DP text sanitization。
- recent papers: 2024-2026 cloud-edge LLM inference、privacy-aware routing、token-level DP。
- direct competitors: 同时处理 LLM inference、prompt/input privacy、edge/cloud collaboration 或本地-云端协作的论文。
- survey papers: LLM privacy risks、cryptography-based privacy-preserving LLM lifecycle。
- benchmark / dataset papers: privacy leakage assessment、LLM privacy evaluation benchmark。
- system papers: Splitwise、EdgeShard、Floe、cloud-edge serving systems。
- privacy / security papers: HE/MPC/2PC/DP/private inference。
- application papers: web-based LLM prompt sanitization、closed-box LLM inference privacy。

## 2. Field Decomposition

| Subdirection | Why Search | Keywords | Venues | Expected Type |
|---|---|---|---|---|
| Cloud-edge LLM/SLM collaborative inference | 直接对应 cloud-edge collaboration | cloud-edge LLM inference, edge SLM, LLM SLM collaboration | AAAI, TPDS, IoT Journal, arXiv, Systems venues | possible direct competitor / system paper |
| Privacy-aware routing and semantic sketch | 最接近“按敏感度决定本地/云端/协作路径”的 novelty 风险 | privacy-aware routing, semantic sketch, adaptive privacy | AAAI, arXiv, NLP/Security | direct competitor |
| Prompt/text sanitization for cloud LLM | 用户 prompt 在发往云端前被处理，是 practical privacy layer | prompt sanitization, PII removal, text sanitization, local DP | ACL, EMNLP, arXiv | possible direct competitor / method |
| Token-level and semantic DP | 提供形式化隐私保证，影响 future idea 的 privacy definition | token-level privacy, dchi privacy, local differential privacy | ICLR, ACL, EMNLP, arXiv | method inspiration / direct competitor |
| Cryptographic private Transformer/GPT inference | 强 privacy baseline，但通常成本高、cloud-edge 结构弱 | private transformer inference, MPC, HE, secure two-party GPT | NeurIPS, IEEE S&P, NDSS, ACL Findings, IACR | baseline / competitor |
| LLM serving systems | 提供 latency/bandwidth/energy baseline，但通常隐私弱 | LLM phase splitting, model partition, edge serving | ISCA, OSDI, SOSP, NSDI, EuroSys, arXiv | system/evaluation reference |
| Privacy risk and benchmark | 为 threat model、evaluation protocol 提供依据 | PII leakage, LLM privacy benchmark, membership inference | PVLDB, CCS, S&P, arXiv | benchmark / background |

## 3. Venue and CCF Strategy

| Venue | Field | Likely Role | CCF Status Handling | Why Relevant |
|---|---|---|---|---|
| NeurIPS | AI/ML | private Transformer inference, DP mechanisms | needs verification unless sourced | Iron appears here |
| ICML | AI/ML | LLM privacy mechanisms | needs verification unless sourced | Split-and-Denoise appears here |
| ICLR | AI/ML | LLM DP inference | needs verification unless sourced | DP-Fusion appears here |
| ACL | NLP | prompt privacy, text sanitization | needs verification unless sourced | PrivacyRestore, THE-X |
| EMNLP | NLP | prompt privacy, DP rewriting | needs verification unless sourced | DP-GTR/FedCoT style works |
| CCS | Security | secure inference, privacy attacks | needs verification unless sourced | target searched |
| USENIX Security | Security | practical secure systems | needs verification unless sourced | target searched |
| NDSS | Security | secure transformer inference | needs verification unless sourced | BumbleBee, NEXUS |
| IEEE S&P | Security | secure inference | needs verification unless sourced | BOLT |
| OSDI/SOSP/NSDI/EuroSys | Systems | distributed serving | needs verification unless sourced | no strong exact match expected |

## 4. Search Query Plan

| Query | Search target | Purpose | Expected paper type | CCF filtering needed |
|---|---|---|---|---|
| privacy-preserving inference large language models cloud edge collaboration | web/arXiv | broad search | direct competitor | yes |
| cloud-edge LLM inference privacy-aware routing semantic sketch | arXiv | competitor | direct competitor | yes |
| LLM SLM cloud edge privacy preserving inference | arXiv/Semantic Scholar | competitor | system/method | yes |
| private LLM inference prompt sanitization local differential privacy | ACL/arXiv | competitor | method | yes |
| split inference large language model local differential privacy | ICML/arXiv | competitor | method | yes |
| privacy-preserving prompt large language models ACL EMNLP | ACL Anthology | NLP | method | yes |
| secure two-party GPT inference CipherGPT | IACR/web | crypto baseline | method/system | yes |
| private transformer inference NeurIPS Iron | NeurIPS/OpenReview | crypto baseline | peer-reviewed | yes |
| BOLT privacy-preserving transformer inference IEEE S&P | IEEE/IACR | crypto baseline | peer-reviewed | yes |
| BumbleBee secure two-party inference large transformers NDSS | NDSS | crypto baseline | peer-reviewed | yes |
| secure transformer inference non-interactive NDSS NEXUS | NDSS | crypto baseline | peer-reviewed | yes |
| Splitwise efficient generative LLM inference phase splitting | ISCA/web | system baseline | system paper | yes |
| EdgeShard efficient LLM inference collaborative edge computing | arXiv/IEEE | cloud-edge | system paper | yes |
| LLM privacy benchmark PII leakage PVLDB | PVLDB/web | evaluation | benchmark | yes |
| cryptography-based privacy-preserving large language models survey | Springer/web | survey | survey | no |

Competitor-oriented queries are explicitly included in rows 1-6 and 13.

## 5. Venue-Targeted Search Plan

### AI / ML

- NeurIPS 2022 private Transformer inference Iron
- ICML 2024 Split-and-Denoise protect LLM inference local differential privacy
- ICLR 2026 token-level differentially private inference LLM DP-Fusion
- AAAI 2026 PRISM privacy-aware routing cloud-edge LLM

### NLP

- ACL 2025 PrivacyRestore privacy-preserving inference LLM
- ACL 2023 TextObfuscator inference privacy cloud PLM
- ACL 2023 CusText differential privacy text sanitization
- EMNLP 2025 DP-GTR prompt protection local DP

### Security / Privacy

- IEEE S&P 2024 BOLT privacy-preserving transformer inference
- NDSS 2025 BumbleBee secure two-party inference large transformers
- NDSS 2026 secure transformer inference non-interactive
- IACR ePrint 2023 CipherGPT secure two-party GPT inference

### Systems / Networking

- ISCA 2024 Splitwise LLM inference phase splitting
- IEEE TPDS 2026 Floe federated specialization LLM-SLM inference
- IEEE IoT Journal 2025 EdgeShard collaborative edge computing LLM inference
- OSDI/SOSP/NSDI/EuroSys cloud edge LLM inference searched for exact match

### Web / Data / IR

- PVLDB 2024 LLM-PBE privacy benchmark
- Web-based LLM prompt sanitization Casper

## 6. Inclusion Criteria

- 2021-2026。
- 直接涉及 LLM/Transformer inference privacy、prompt/input privacy、cloud-edge/edge-cloud/LLM-SLM collaboration、secure inference、or serving systems useful as baseline。
- 有可查证论文页或正式 proceedings/arXiv/OpenReview/Anthology 页面。
- 可标注 peer-reviewed/preprint/status。

## 7. Exclusion Criteria

- 只讨论一般隐私政策或合规，不涉及模型推理或系统实现。
- 只做训练阶段隐私，且无法服务 inference topic。
- 只有博客、新闻或项目介绍且无论文来源。
- 年份不在 2021-2026，且非必要 foundational。
- 关键词相似但问题明显不同，例如天文 spectrograph、代码可读性等误召回。

## 8. Stop Criteria

- 执行约 15 条主 query 和若干 venue-targeted query。
- 候选池不超过 40 篇。
- 至少保留 3-5 篇 possible/direct competitors。
- 每个核心子方向至少 2 篇代表论文。
- 连续多个 query 只返回重复或弱相关结果时停止扩展。

## Research Search State Update

- Current Round: Round 1
- Completed: search strategy, competitor-oriented query plan, venue-targeted plan
- Next Round: Round 2 Broad Search and Venue-Targeted Search
- Candidate Papers So Far: 0
- Core Papers Selected: 0
- Possible Direct Competitors Found: 0
- Verification Issues: CCF status still needs source-level verification
- Waiting for User Confirmation: skipped by explicit user instruction to execute all rounds

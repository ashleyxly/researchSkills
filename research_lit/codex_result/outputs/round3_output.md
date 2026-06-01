# Round 3: Deduplication, Canonicalization, and Ranking

## Removed or Merged Duplicates

| Duplicate Entry | Merged Into | Reason |
|---|---|---|
| PRISM arXiv, PRISM ResearchGate/AAAI listing | PRISM canonical entry | Same title/authors; arXiv used as stable source, accepted AAAI status retained as needs verification |
| InferDPT / PrivInfer variants | InferDPT canonical entry | Same arXiv ID 2310.12214 and overlapping authors; title changed across versions |
| BOLT IEEE S&P result and IACR ePrint | BOLT canonical entry | Same title/authors; ePrint used as open source, S&P status retained |
| EdgeShard arXiv and IEEE IoT Journal web snippets | EdgeShard canonical entry | Same paper family; arXiv used as auditable source, journal status needs verification |
| DP-Fusion arXiv and OpenReview | DP-Fusion canonical entry | Same title/authors; OpenReview used for ICLR 2026 status |
| THE-X Microsoft/ACL/arXiv mirrors | THE-X canonical entry | ACL Anthology is canonical for peer-reviewed version |

## Canonical Paper Table

| ID | Paper | Authors | Year | Venue/Status | CCF Status | Type | Relevance | Novelty Risk | Evidence Level | Source URLs |
|---|---|---|---|---|---|---|---|---|---|---|
| P01 | PRISM | Zhan et al. | 2025/2026 | arXiv; accepted AAAI 2026 | needs verification | direct competitor | Most direct cloud-edge + privacy-aware routing + semantic sketch | High | paper-page-level only | https://arxiv.org/abs/2511.22788 |
| P02 | PrivacyRestore | Zeng et al. | 2025 | ACL 2025 | needs verification | direct competitor | Privacy-preserving LLM inference via privacy removal/restoration | High | paper-page-level only | https://aclanthology.org/2025.acl-long.532/ |
| P03 | Split-and-Denoise | Mai et al. | 2024 | ICML 2024 | needs verification | direct competitor | Client-side split + LDP for LLM inference | High | paper-page-level only | https://icml.cc/virtual/2024/poster/33633 |
| P04 | Floe | Tian et al. | 2026 | arXiv; accepted TPDS | needs verification | possible direct competitor | Cloud LLM + edge SLM + privacy/personalization | High | paper-page-level only | https://arxiv.org/abs/2602.14302 |
| P05 | CipherGPT | Hou/Liu et al. | 2023 | IACR ePrint | needs verification | direct competitor | Secure two-party GPT inference | High | PDF-level from ePrint snippet | https://eprint.iacr.org/2023/1147 |
| P06 | InferDPT | Tong et al. | 2023/2026 | arXiv | needs verification | possible direct competitor | Closed-box LLM inference with DP perturbation/extraction | Medium | paper-page-level only | https://arxiv.org/abs/2310.12214 |
| P07 | DP-Fusion | Thareja et al. | 2025/2026 | ICLR 2026 OpenReview | needs verification | possible direct competitor | Token-level DP inference | Medium | paper-page-level only | https://openreview.net/forum?id=WLK37mn0El |
| P08 | Token-Level Privacy in LLMs | Harel et al. | 2025 | arXiv | needs verification | method inspiration | Contextual/semantic token-level privacy | Medium | paper-page-level only | https://arxiv.org/abs/2503.03652 |
| P09 | Casper | Chong et al. | 2024/2025 | arXiv / CSCloud DOI | needs verification | supporting work | Local prompt sanitization browser extension | Medium | paper-page-level only | https://arxiv.org/abs/2408.07004 |
| P10 | TextObfuscator | Zhou et al. | 2023 | Findings ACL 2023 | needs verification | method inspiration | Representation perturbation for cloud PLM inference | Medium | paper-page-level only | https://aclanthology.org/2023.findings-acl.337/ |
| P11 | CusText | Chen et al. | 2023 | Findings ACL 2023 | needs verification | method inspiration | DP text sanitization | Medium | paper-page-level only | https://aclanthology.org/2023.findings-acl.355/ |
| P12 | Preempting Text Sanitization Utility | Carpentier et al. | 2024/2025 | arXiv | needs verification | evaluation reference | SLM predicts sanitized prompt utility before cloud call | Low | paper-page-level only | https://arxiv.org/abs/2411.11521 |
| P13 | Iron | Hao et al. | 2022 | NeurIPS 2022 | needs verification | supporting work | Private Transformer inference baseline | Medium | paper-page-level only | https://proceedings.neurips.cc/paper_files/paper/2022/hash/64e2449d74f84e5b1a5c96ba7b3d308e-Abstract-Conference.html |
| P14 | BOLT | Pang et al. | 2024 | IEEE S&P 2024 / ePrint | needs verification | supporting work | Efficient private Transformer inference | Medium | paper-page-level only | https://eprint.iacr.org/2023/1893 |
| P15 | BumbleBee | Lu et al. | 2025 | NDSS 2025 | needs verification | supporting work | Secure two-party large Transformer inference | Medium | paper-page-level only | https://www.ndss-symposium.org/ndss-paper/bumblebee-secure-two-party-inference-framework-for-large-transformers/ |
| P16 | NEXUS | Zhang et al. | 2026 | NDSS 2026 | needs verification | supporting work | Non-interactive secure Transformer inference | Medium | paper-page-level only | https://www.ndss-symposium.org/ndss-paper/secure-transformer-inference-made-non-interactive/ |
| P17 | THE-X | Chen et al. | 2022 | Findings ACL 2022 | needs verification | supporting work | HE-based Transformer inference | Low | paper-page-level only | https://aclanthology.org/2022.findings-acl.277/ |
| P18 | MPCFormer | Li et al. | 2022 | arXiv | needs verification | supporting work | MPC + KD for private Transformer inference | Medium | paper-page-level only | https://arxiv.org/abs/2211.01452 |
| P19 | Splitwise | Patel et al. | 2024 | ISCA 2024 | needs verification | evaluation reference | LLM inference phase-splitting system baseline | Low | paper-page-level only | https://www.microsoft.com/en-us/research/publication/splitwise-efficient-generative-llm-inference-using-phase-splitting/ |
| P20 | EdgeShard | Zhang et al. | 2024/2025 | arXiv / IEEE IoT Journal needs verification | needs verification | system paper | Collaborative edge computing for LLM inference | Medium | paper-page-level only | https://arxiv.org/abs/2405.14371 |
| P21 | LLM-PBE | Li et al. | 2024 | PVLDB | needs verification | benchmark / dataset | LLM privacy leakage assessment | Low | abstract-level only | https://doi.org/10.14778/3681954.3681994 |
| P22 | Cryptography-based privacy-preserving LLMs survey | Luo et al. | 2026 | Artificial Intelligence Review | non-CCF / needs verification | survey | Crypto lifecycle survey | Background only | paper-page-level only | https://link.springer.com/article/10.1007/s10462-025-11466-6 |
| P23 | Survey on privacy risks and protection in LLMs | Chen et al. | 2025 | Journal survey | non-CCF / needs verification | survey | Broad privacy risk map | Background only | paper-page-level only | https://link.springer.com/article/10.1007/s44443-025-00177-1 |

## Direct Competitor Recheck

| Paper | Initial Type | Final Type | Novelty Risk | Reason |
|---|---|---|---|---|
| PRISM | possible direct competitor | direct competitor | High | It already covers adaptive cloud-edge routing, entity sensitivity, LDP, semantic sketch, and edge-side SLM refinement |
| PrivacyRestore | possible direct competitor | direct competitor | High | It directly targets privacy-preserving online LLM inference and restoration after privacy span removal |
| Split-and-Denoise | possible direct competitor | direct competitor | High | It performs split local/cloud inference with local DP before server-side processing |
| Floe | possible direct competitor | possible direct competitor | High | It is cloud-edge LLM/SLM collaboration, but formal prompt privacy is less explicit |
| CipherGPT | possible direct competitor | direct competitor | High | It directly protects GPT inference with secure two-party computation |
| InferDPT | possible direct competitor | possible direct competitor | Medium | Strong black-box DP inference, but not cloud-edge collaboration |
| DP-Fusion | possible direct competitor | possible direct competitor | Medium | Strong token-level DP inference, but collaboration architecture differs |

## Top Core Papers Selected for Analysis

1. P01 PRISM: selected because it is the closest cloud-edge privacy-aware competitor; direct competitor; High novelty risk; needs PDF-level reading.
2. P02 PrivacyRestore: selected because it is a peer-reviewed ACL LLM inference privacy method; direct competitor; High novelty risk; needs PDF-level reading.
3. P03 Split-and-Denoise: selected because it combines split inference and LDP; direct competitor; High novelty risk; needs PDF-level reading.
4. P04 Floe: selected because it represents LLM-SLM cloud-edge specialization; possible direct competitor; High novelty risk; needs PDF-level reading.
5. P05 CipherGPT: selected because it is GPT-specific cryptographic private inference; direct competitor/baseline; High novelty risk; needs PDF-level reading.
6. P06 InferDPT: selected because it is practical DP closed-box LLM inference; possible competitor; Medium risk; needs PDF-level reading.
7. P07 DP-Fusion: selected because it gives token-level DP inference guarantee; possible competitor; Medium risk; needs PDF-level reading.
8. P08 Token-Level Privacy in LLMs: selected as privacy definition/method inspiration; Medium risk; needs PDF-level reading.
9. P09 Casper: selected as practical local prompt sanitization baseline; Medium risk; PDF-level recommended.
10. P10 TextObfuscator: selected for representation obfuscation; Medium risk; PDF-level recommended.
11. P11 CusText: selected for DP text sanitization baseline; Medium risk; PDF-level recommended.
12. P13 Iron: selected as NeurIPS private Transformer inference baseline; Medium risk; PDF-level recommended.
13. P14 BOLT: selected as S&P secure Transformer inference baseline; Medium risk; PDF-level recommended.
14. P15 BumbleBee: selected as NDSS large Transformer secure inference baseline; Medium risk; PDF-level recommended.
15. P19 Splitwise: selected as system/evaluation baseline for LLM serving; Low novelty risk; PDF-level recommended for metrics.

## Research Search State Update

- Current Round: Round 3
- Completed: deduplication, canonical table, direct competitor recheck, 15 core papers selected
- Next Round: Round 4 Core Paper Analysis
- Candidate Papers So Far: 23
- Core Papers Selected: 15
- Possible Direct Competitors Found: 7
- Verification Issues: CCF rank verification, several formal publication versions, evidence mostly paper-page-level not full PDF reading
- Waiting for User Confirmation: skipped by explicit user instruction to execute all rounds

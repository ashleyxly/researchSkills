# Round 2: Broad Search and Venue-Targeted Search

## 1. Search Queries Executed

| Query | Target Source | Purpose | Result Summary | Notes |
|---|---|---|---|---|
| privacy-preserving inference large language models cloud edge collaboration | web/arXiv | broad / competitor | Found PRISM, Floe, EdgeShard, InferDPT | strong match |
| cloud-edge LLM inference privacy-aware routing semantic sketch | arXiv | competitor | Found PRISM | direct novelty risk |
| LLM SLM cloud edge privacy preserving inference | arXiv | competitor | Found Floe | cloud-edge collaborative baseline |
| private LLM inference prompt sanitization local differential privacy | arXiv/ACL | competitor | Found PrivacyRestore, Casper, Token-Level Privacy, DP-GTR | strong privacy mechanism cluster |
| split inference large language model local differential privacy | ICML/arXiv | competitor | Found Split-and-Denoise | direct split/local DP method |
| privacy-preserving prompt large language models ACL EMNLP | ACL Anthology | NLP | Found PrivacyRestore, TextObfuscator, CusText, DP-GTR | peer-reviewed NLP sources |
| secure two-party GPT inference CipherGPT | IACR/web | crypto baseline | Found CipherGPT | possible direct crypto baseline |
| private transformer inference NeurIPS Iron | NeurIPS/OpenReview | crypto baseline | Found Iron | peer-reviewed NeurIPS |
| BOLT privacy-preserving transformer inference IEEE S&P | IACR/IEEE-related | crypto baseline | Found BOLT | S&P status from DOI/result; needs CCF verification |
| BumbleBee secure two-party inference large transformers NDSS | NDSS | crypto baseline | Found BumbleBee | peer-reviewed NDSS page |
| secure transformer inference non-interactive NDSS NEXUS | NDSS | crypto baseline | Found NEXUS | peer-reviewed NDSS page |
| Splitwise efficient generative LLM inference phase splitting | Microsoft/ISCA | system baseline | Found Splitwise | efficiency baseline, not privacy |
| EdgeShard efficient LLM inference collaborative edge computing | arXiv/IEEE | system baseline | Found EdgeShard | cloud-edge system |
| LLM privacy benchmark PII leakage PVLDB | web | evaluation | Found LLM-PBE | background/evaluation |
| cryptography-based privacy-preserving large language models survey | Springer | survey | Found 2026 survey | lifecycle survey |

## 2. Venue Coverage Report

| Field | Venue | Search Query Used | Found Relevant Papers | Notes |
|---|---|---|---|---|
| AI/ML | NeurIPS | private Transformer inference NeurIPS Iron | Iron | strong crypto baseline |
| AI/ML | ICML | split-and-denoise local DP LLM inference | Split-and-Denoise | strong method baseline |
| AI/ML | ICLR | DP-Fusion token-level DP inference | DP-Fusion | strong DP inference method |
| AI/ML | AAAI | PRISM cloud-edge privacy-aware routing | PRISM | outside original venue list but highly relevant |
| NLP | ACL | privacy-preserving LLM inference ACL | PrivacyRestore | direct method |
| NLP | ACL Findings | text obfuscation / text sanitization | TextObfuscator, CusText, THE-X | supporting methods |
| NLP | EMNLP Findings | prompt protection DP-GTR | DP-GTR | relevant but later than main ACL cluster |
| Security | IEEE S&P | BOLT transformer inference | BOLT | secure inference baseline |
| Security | NDSS | secure two-party transformer inference | BumbleBee, NEXUS | strong baselines |
| Security | CCS | LLM inference privacy cloud-edge | no strong exact match | searched but no strong match |
| Security | USENIX Security | LLM private inference cloud-edge | no strong exact match | searched but no strong match |
| Systems | OSDI/SOSP/NSDI/EuroSys | cloud edge LLM inference privacy | no strong exact match | searched but no strong match |
| Systems | ISCA | Splitwise LLM inference phase splitting | Splitwise | system baseline |
| Data | PVLDB | LLM privacy benchmark | LLM-PBE | evaluation reference |

## 3. Candidate Paper Pool

| ID | Paper | Authors | Year | Venue/Source | CCF Status | Peer-reviewed or Preprint | URL | Why Relevant | Evidence Level | Initial Type | Initial Novelty Risk |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | PRISM: Privacy-Aware Routing for Adaptive Cloud-Edge LLM Inference via Semantic Sketch Collaboration | Junfei Zhan et al. | 2025/2026 | arXiv; accepted AAAI 2026 | needs verification | preprint / accepted | https://arxiv.org/abs/2511.22788 | Directly combines cloud-edge LLM, sensitivity-aware routing, LDP, semantic sketch, SLM refinement | paper-page-level only | possible direct competitor | High |
| C02 | Floe: Federated Specialization for Real-Time LLM-SLM Inference | Chunlin Tian et al. | 2026 | arXiv; accepted IEEE TPDS | needs verification | accepted journal/preprint page | https://arxiv.org/abs/2602.14302 | Cloud LLM + edge SLM with personalization and privacy | paper-page-level only | possible direct competitor | High |
| C03 | PrivacyRestore: Privacy-Preserving Inference in Large Language Models via Privacy Removal and Restoration | Ziqian Zeng et al. | 2025 | ACL 2025 | needs verification | peer-reviewed | https://aclanthology.org/2025.acl-long.532/ | Client removes private spans and sends restoration vector | paper-page-level only | possible direct competitor | High |
| C04 | Split-and-Denoise: Protect large language model inference with local differential privacy | Peihua Mai et al. | 2024 | ICML 2024 | needs verification | peer-reviewed | https://icml.cc/virtual/2024/poster/33633 | Splits token embedding to client and applies LDP before server inference | paper-page-level only | possible direct competitor | High |
| C05 | InferDPT: Privacy-Preserving Inference for Closed-box Large Language Model | Meng Tong et al. | 2023/2026 | arXiv; revised 2026 | needs verification | preprint / possible journal version needs verification | https://arxiv.org/abs/2310.12214 | Closed-box LLM inference with DP text generation | paper-page-level only | possible direct competitor | Medium |
| C06 | DP-Fusion: Token-Level Differentially Private Inference for Large Language Models | Rushil Thareja et al. | 2025/2026 | arXiv; ICLR 2026 OpenReview | needs verification | peer-reviewed if OpenReview accepted | https://openreview.net/forum?id=WLK37mn0El | Formal token-level DP inference for LLM outputs | paper-page-level only | possible direct competitor | Medium |
| C07 | Token-Level Privacy in Large Language Models | Re'em Harel et al. | 2025 | arXiv | needs verification | preprint | https://arxiv.org/abs/2503.03652 | Contextual token-level privacy mechanism for remote LM services | paper-page-level only | method inspiration | Medium |
| C08 | Casper: Prompt Sanitization for Protecting User Privacy in Web-Based Large Language Models | Chun Jie Chong et al. | 2024/2025 | arXiv; related DOI CSCloud 2025 | needs verification | preprint / conference needs verification | https://arxiv.org/abs/2408.07004 | Browser-side prompt sanitization before cloud LLM | paper-page-level only | supporting work | Medium |
| C09 | TextObfuscator: Making Pre-trained Language Model a Privacy Protector via Obfuscating Word Representations | Xin Zhou et al. | 2023 | Findings ACL 2023 | needs verification | peer-reviewed | https://aclanthology.org/2023.findings-acl.337/ | Perturbs representations to protect cloud inference privacy | paper-page-level only | method inspiration | Medium |
| C10 | A Customized Text Sanitization Mechanism with Differential Privacy | Sai Chen et al. | 2023 | Findings ACL 2023 | needs verification | peer-reviewed | https://aclanthology.org/2023.findings-acl.355/ | CusText provides DP text sanitization mechanism | paper-page-level only | method inspiration | Medium |
| C11 | Preempting Text Sanitization Utility in Resource-Constrained Privacy-Preserving LLM Interactions | Robin Carpentier et al. | 2024/2025 | arXiv | needs verification | preprint | https://arxiv.org/abs/2411.11521 | Uses SLM middleware to predict utility before sending sanitized prompt to LLM | paper-page-level only | evaluation reference | Low |
| C12 | CipherGPT: Secure Two-Party GPT Inference | Xiaoyang Hou et al. | 2023 | IACR ePrint | needs verification | preprint/ePrint | https://eprint.iacr.org/2023/1147 | Secure two-party GPT inference with matrix multiplication/GELU/top-k protocols | PDF-level from ePrint snippet | possible direct competitor | High |
| C13 | Iron: Private Inference on Transformers | Meng Hao et al. | 2022 | NeurIPS 2022 | needs verification | peer-reviewed | https://proceedings.neurips.cc/paper_files/paper/2022/hash/64e2449d74f84e5b1a5c96ba7b3d308e-Abstract-Conference.html | Private inference for Transformer client-server setting | paper-page-level only | supporting work | Medium |
| C14 | BOLT: Privacy-Preserving, Accurate and Efficient Inference for Transformers | Qi Pang et al. | 2024 | IEEE S&P 2024 / IACR ePrint | needs verification | peer-reviewed status from search result; source page ePrint | https://eprint.iacr.org/2023/1893 | Efficient privacy-preserving Transformer inference | paper-page-level only | supporting work | Medium |
| C15 | BumbleBee: Secure Two-party Inference Framework for Large Transformers | Wen-jie Lu et al. | 2025 | NDSS 2025 | needs verification | peer-reviewed | https://www.ndss-symposium.org/ndss-paper/bumblebee-secure-two-party-inference-framework-for-large-transformers/ | Secure 2PC large Transformer inference, includes LLaMA-7B benchmark | paper-page-level only | supporting work | Medium |
| C16 | Secure Transformer Inference Made Non-interactive / NEXUS | Jiawen Zhang et al. | 2026 | NDSS 2026 | needs verification | peer-reviewed | https://www.ndss-symposium.org/ndss-paper/secure-transformer-inference-made-non-interactive/ | Non-interactive secure Transformer inference | paper-page-level only | supporting work | Medium |
| C17 | THE-X: Privacy-Preserving Transformer Inference with Homomorphic Encryption | Tianyu Chen et al. | 2022 | Findings ACL 2022 | needs verification | peer-reviewed | https://aclanthology.org/2022.findings-acl.277/ | HE-based Transformer inference | paper-page-level only | supporting work | Low |
| C18 | MPCFormer: fast, performant and private Transformer inference with MPC | Dacheng Li et al. | 2022 | arXiv | needs verification | preprint | https://arxiv.org/abs/2211.01452 | MPC + KD for private Transformer inference | paper-page-level only | supporting work | Medium |
| C19 | Splitwise: Efficient Generative LLM Inference Using Phase Splitting | Pratyush Patel et al. | 2024 | ISCA 2024 | needs verification | peer-reviewed | https://www.microsoft.com/en-us/research/publication/splitwise-efficient-generative-llm-inference-using-phase-splitting/ | LLM prefill/decode split; useful system baseline | paper-page-level only | evaluation reference | Low |
| C20 | EdgeShard: Efficient LLM Inference via Collaborative Edge Computing | Mingjin Zhang et al. | 2024/2025 | arXiv; IEEE IoT Journal version reported | needs verification | preprint / journal needs verification | https://arxiv.org/abs/2405.14371 | Edge/cloud partitioning for LLM inference | paper-page-level only | system paper | Medium |
| C21 | LLM-PBE: Assessing Data Privacy in Large Language Models | Qinbin Li et al. | 2024 | PVLDB | needs verification | peer-reviewed status needs verification | https://doi.org/10.14778/3681954.3681994 | Evaluation benchmark for LLM privacy leakage | title/abstract-level only | benchmark / dataset | Low |
| C22 | Cryptography-based privacy-preserving large language models: a lifecycle survey | Jinglong Luo et al. | 2026 | Artificial Intelligence Review | non-CCF / needs verification | survey | https://link.springer.com/article/10.1007/s10462-025-11466-6 | Survey of cryptographic privacy-preserving LLM lifecycle | paper-page-level only | survey | Background only |
| C23 | A survey on privacy risks and protection in large language models | Kang Chen et al. | 2025 | Journal of King Saud University Computer and Information Sciences | non-CCF / needs verification | survey | https://link.springer.com/article/10.1007/s44443-025-00177-1 | Broad LLM privacy risk/protection survey | paper-page-level only | survey | Background only |

## 4. Possible Direct Competitors Found

| Paper | Year | Venue/Status | Why It May Be a Competitor | Initial Difference From Our Topic | Initial Novelty Risk | Evidence Level |
|---|---|---|---|---|---|---|
| PRISM | 2025/2026 | arXiv; accepted AAAI 2026 | Already combines adaptive cloud-edge routing, entity sensitivity, LDP, semantic sketch, edge SLM refinement | Need distinguish if future idea also uses sensitivity-aware semantic sketches | High | paper-page-level only |
| PrivacyRestore | 2025 | ACL 2025 | Protects user input during online LLM inference through privacy removal/restoration | Not explicitly cloud-edge routing; restoration vector differs from cloud-edge split | High | paper-page-level only |
| Split-and-Denoise | 2024 | ICML 2024 | Performs client-side split at embedding layer with LDP before server inference | More embedding-service split than semantic cloud-edge routing | High | paper-page-level only |
| Floe | 2026 | arXiv/TPDS | Combines cloud LLM and edge SLM, keeps personal data/fine-tuning on-device | Privacy is broad/on-device rather than formal prompt privacy mechanism | High | paper-page-level only |
| CipherGPT | 2023 | IACR ePrint | Secure GPT inference protects prompt/model through cryptographic 2PC | Strong privacy but not practical cloud-edge semantic routing | High | PDF-level from source snippet |
| InferDPT | 2023/2026 | arXiv | DP closed-box LLM inference | Black-box DP text generation rather than explicit cloud-edge collaboration | Medium | paper-page-level only |
| DP-Fusion | 2025/2026 | ICLR 2026 | Token-level DP inference guarantee | Protects context/output leakage; not cloud-edge collaboration | Medium | paper-page-level only |

## 5. Background Sources

| Source | Type | Why Useful | URL |
|---|---|---|---|
| Microsoft Research Splitwise page | paper/project page | System-level LLM serving metrics and phase splitting | https://www.microsoft.com/en-us/research/publication/splitwise-efficient-generative-llm-inference-using-phase-splitting/ |
| NDSS paper pages | proceedings pages | Peer-reviewed security papers and abstracts | https://www.ndss-symposium.org/ |
| ACL Anthology | proceedings pages | Peer-reviewed NLP paper metadata | https://aclanthology.org/ |
| OpenReview | conference paper page | ICLR acceptance/status and revisions | https://openreview.net/ |

## 6. Candidate Pool Summary

- total candidates: 23
- peer-reviewed papers: at least 10, but exact status for some needs verification
- preprints: 8-10 depending on later journal/conference versions
- possible direct competitors: 7
- survey / benchmark papers: 3
- system papers: 4
- method papers: 12
- main fields covered: AI/ML, NLP, Security/Privacy, Systems
- main venues covered: ACL, Findings ACL, ICML, ICLR, NeurIPS, NDSS, IEEE S&P, ISCA, arXiv
- CCF verification issues: most venue ranks still marked `needs verification`; no CCF rank is asserted without a directly recorded CCF source

## Research Search State Update

- Current Round: Round 2
- Completed: broad search, venue-targeted search, candidate pool, initial competitor identification
- Next Round: Round 3 Deduplication, Canonicalization, and Ranking
- Candidate Papers So Far: 23
- Core Papers Selected: 0
- Possible Direct Competitors Found: 7
- Verification Issues: CCF ranks, some journal/conference versions, Google Scholar inaccessible as auditable source
- Waiting for User Confirmation: skipped by explicit user instruction to execute all rounds

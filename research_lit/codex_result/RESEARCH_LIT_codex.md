# RESEARCH_LIT.md

## 1. Search Configuration

- Topic: privacy-preserving inference for large language models under cloud-edge collaboration
- Sources: web, arXiv, Semantic Scholar/Google Scholar discovery, ACL Anthology, OpenReview, conference/proceedings pages, IACR ePrint, NDSS paper pages
- Year Range: 2021-2026
- Field Scope: AI, NLP, Security, Systems
- Venue Scope: NeurIPS, ICML, ICLR, ACL, EMNLP, CCS, USENIX Security, NDSS, IEEE S&P, OSDI, SOSP, NSDI, EuroSys; plus highly relevant AAAI, ISCA, TPDS, IoT Journal, PVLDB and survey venues
- CCF Scope: A, B requested; all unverified ranks are marked `needs verification`
- Include Preprints: true
- Candidate Limit: 40
- Core Paper Limit: 15
- Search Date: 2026-05-06
- Search Limitations: mostly paper-page-level evidence; no local PDF library, Zotero, or Google Scholar full export; no experimental number is reused without PDF-level verification

## 2. Search Queries Used

| Query | Target Source | Purpose | Result Summary | Notes |
|---|---|---|---|---|
| privacy-preserving inference large language models cloud edge collaboration | web/arXiv | broad competitor | PRISM, Floe, EdgeShard, InferDPT | strong match |
| cloud-edge LLM inference privacy-aware routing semantic sketch | arXiv | direct competitor | PRISM | highest novelty risk |
| LLM SLM cloud edge privacy preserving inference | arXiv | cloud-edge | Floe | high relevance |
| private LLM inference prompt sanitization local differential privacy | arXiv/ACL | prompt privacy | PrivacyRestore, Casper, Token-Level Privacy | strong |
| split inference large language model local differential privacy | ICML/arXiv | split + DP | Split-and-Denoise | direct |
| privacy-preserving prompt large language models ACL EMNLP | ACL Anthology | NLP privacy | PrivacyRestore, TextObfuscator, CusText | strong |
| secure two-party GPT inference CipherGPT | IACR | crypto baseline | CipherGPT | strong privacy baseline |
| private transformer inference NeurIPS Iron | NeurIPS | crypto baseline | Iron | relevant |
| BOLT privacy-preserving transformer inference IEEE S&P | IACR/IEEE | crypto baseline | BOLT | relevant |
| BumbleBee secure two-party inference large transformers NDSS | NDSS | crypto baseline | BumbleBee | relevant |
| Splitwise efficient generative LLM inference phase splitting | ISCA/web | system baseline | Splitwise | system only |

## 3. Venue Coverage Report

| Field | Venue | CCF Status | Search Result | Notes |
|---|---|---|---|---|
| AI/ML | NeurIPS | needs verification | Iron | private Transformer inference |
| AI/ML | ICML | needs verification | Split-and-Denoise | direct split+DP |
| AI/ML | ICLR | needs verification | DP-Fusion | token-level DP |
| AI/ML | AAAI | needs verification | PRISM | highly relevant outside original list |
| NLP | ACL | needs verification | PrivacyRestore | direct prompt privacy |
| NLP | Findings ACL | needs verification | TextObfuscator, CusText, THE-X | supporting methods |
| Security | IEEE S&P | needs verification | BOLT | crypto baseline |
| Security | NDSS | needs verification | BumbleBee, NEXUS | crypto baselines |
| Security | CCS | needs verification | searched but no strong exact match retained | deeper search recommended |
| Security | USENIX Security | needs verification | searched but no strong exact match retained | deeper search recommended |
| Systems | OSDI/SOSP/NSDI/EuroSys | needs verification | searched but no strong exact match retained | deeper search recommended |
| Systems | ISCA | needs verification | Splitwise | system baseline |
| Data | PVLDB | needs verification | LLM-PBE | privacy benchmark/background |

## 4. Canonical Literature Table

| Paper | Year | Venue/Status | CCF Status | Method | Key Result | Relevance to Us | Novelty Risk | Source |
|---|---|---|---|---|---|---|---|---|
| PRISM: Privacy-Aware Routing for Adaptive Cloud-Edge LLM Inference via Semantic Sketch Collaboration | 2025/2026 | arXiv; accepted AAAI 2026 | needs verification | semantic sketch + edge SLM + privacy-aware routing + LDP | specific numbers not used; needs PDF-level reading | closest cloud-edge privacy competitor | High | https://arxiv.org/abs/2511.22788 |
| PrivacyRestore: Privacy-Preserving Inference in Large Language Models via Privacy Removal and Restoration | 2025 | ACL 2025 | needs verification | privacy removal and restoration | numbers not used | direct prompt privacy competitor | High | https://aclanthology.org/2025.acl-long.532/ |
| Split-and-Denoise: Protect large language model inference with local differential privacy | 2024 | ICML 2024 | needs verification | split embedding + LDP + denoising | numbers not used | direct split inference competitor | High | https://icml.cc/virtual/2024/poster/33633 |
| Floe: Federated Specialization for Real-Time LLM-SLM Inference | 2026 | arXiv / IEEE TPDS accepted | needs verification | cloud LLM + edge SLM federated specialization | numbers not used | cloud-edge system competitor | High | https://arxiv.org/abs/2602.14302 |
| CipherGPT: Secure Two-Party GPT Inference | 2023 | IACR ePrint | needs verification | secure two-party GPT inference | numbers not used | strong crypto competitor | High | https://eprint.iacr.org/2023/1147 |
| InferDPT: Privacy-Preserving Inference for Closed-box Large Language Model | 2023/2026 | arXiv | needs verification | DP closed-box LLM inference | numbers not used | black-box privacy baseline | Medium | https://arxiv.org/abs/2310.12214 |
| DP-Fusion: Token-Level Differentially Private Inference for Large Language Models | 2025/2026 | ICLR 2026 OpenReview | needs verification | token-level DP inference | numbers not used | formal DP baseline | Medium | https://openreview.net/forum?id=WLK37mn0El |
| Token-Level Privacy in Large Language Models | 2025 | arXiv | needs verification | contextual token privacy | numbers not used | method inspiration | Medium | https://arxiv.org/abs/2503.03652 |
| Casper: Prompt Sanitization for Protecting User Privacy in Web-Based LLMs | 2024/2025 | arXiv / conference status needs verification | needs verification | browser/client prompt sanitization | numbers not used | practical prompt privacy baseline | Medium | https://arxiv.org/abs/2408.07004 |
| TextObfuscator | 2023 | Findings ACL | needs verification | obfuscated word representations | numbers not used | method inspiration | Medium | https://aclanthology.org/2023.findings-acl.337/ |
| CusText | 2023 | Findings ACL | needs verification | DP text sanitization | numbers not used | method inspiration | Medium | https://aclanthology.org/2023.findings-acl.355/ |
| Iron: Private Inference on Transformers | 2022 | NeurIPS | needs verification | private Transformer inference | numbers not used | crypto baseline | Medium | https://proceedings.neurips.cc/paper_files/paper/2022/hash/64e2449d74f84e5b1a5c96ba7b3d308e-Abstract-Conference.html |
| BOLT: Privacy-Preserving, Accurate and Efficient Inference for Transformers | 2024 | IEEE S&P / ePrint | needs verification | efficient private Transformer inference | numbers not used | crypto baseline | Medium | https://eprint.iacr.org/2023/1893 |
| BumbleBee: Secure Two-party Inference Framework for Large Transformers | 2025 | NDSS | needs verification | secure two-party large Transformer inference | numbers not used | crypto baseline | Medium | https://www.ndss-symposium.org/ndss-paper/bumblebee-secure-two-party-inference-framework-for-large-transformers/ |
| Splitwise: Efficient Generative LLM Inference Using Phase Splitting | 2024 | ISCA | needs verification | LLM inference phase splitting | numbers not used | system evaluation reference | Low | https://www.microsoft.com/en-us/research/publication/splitwise-efficient-generative-llm-inference-using-phase-splitting/ |
| EdgeShard: Efficient LLM Inference via Collaborative Edge Computing | 2024/2025 | arXiv / IEEE IoT Journal status needs verification | needs verification | collaborative edge computing for LLM inference | numbers not used | system paper | Medium | https://arxiv.org/abs/2405.14371 |
| LLM-PBE: Assessing Data Privacy in Large Language Models | 2024 | PVLDB | needs verification | privacy benchmark/evaluation | numbers not used | evaluation/background | Low | https://doi.org/10.14778/3681954.3681994 |

## 5. Core Paper Notes

### PRISM

- Problem: privacy-preserving cloud-edge LLM inference.
- Method: semantic sketch collaboration, privacy-aware routing, edge SLM, LDP.
- Results: no numeric claims used; paper-page-level only.
- Relevance: direct competitor.
- Difference: future work must avoid simply replicating sensitivity-aware semantic routing.
- Limitation: needs PDF-level reading for exact privacy metric, routing policy and experiments.
- Gap: stronger implicit privacy, black-box compatibility, richer cost/energy evaluation, or a different formal privacy model.
- Evidence Level: paper-page-level only.
- How to Cite or Use: direct competitor; mandatory deep read.

### PrivacyRestore

- Problem: user prompt privacy in online LLM inference.
- Method: privacy removal and restoration.
- Results: no numeric claims used.
- Relevance: direct competitor.
- Difference: not primarily cloud-edge routing or LLM-SLM collaboration.
- Limitation: private span detection and restoration reliability.
- Gap: combine removal/restoration with edge SLM and adaptive routing.
- Evidence Level: paper-page-level only.
- How to Cite or Use: direct competitor / baseline.

### Split-and-Denoise

- Problem: protect LLM inference with local DP.
- Method: client-side split at embedding and denoising.
- Results: no numeric claims used.
- Relevance: direct competitor.
- Difference: requires model split/internal access; may not fit black-box cloud API.
- Limitation: edge compute and utility loss.
- Gap: black-box adaptive cloud-edge privacy.
- Evidence Level: paper-page-level only.
- How to Cite or Use: direct competitor / baseline.

### Floe

- Problem: real-time LLM-SLM cloud-edge inference and personalization.
- Method: federated specialization.
- Results: no numeric claims used.
- Relevance: possible direct competitor.
- Difference: privacy guarantee may be weaker/implicit than DP/crypto papers.
- Limitation: needs PDF-level reading to separate privacy claims from local personalization claims.
- Gap: add formal privacy routing to LLM-SLM specialization.
- Evidence Level: paper-page-level only.
- How to Cite or Use: system competitor.

### CipherGPT

- Problem: secure two-party GPT inference.
- Method: cryptographic protocols for GPT operations.
- Results: no numeric claims used.
- Relevance: strong privacy competitor.
- Difference: not lightweight semantic cloud-edge collaboration.
- Limitation: likely high latency/communication; needs PDF-level reading.
- Gap: tiered privacy where crypto is used only for high-risk route.
- Evidence Level: ePrint/PDF-level source available but full reading still needed.
- How to Cite or Use: crypto baseline.

### InferDPT

- Problem: privacy-preserving closed-box LLM inference.
- Method: DP-based text transformation/generation.
- Results: no numeric claims used.
- Relevance: possible competitor.
- Difference: no explicit cloud-edge SLM collaboration.
- Limitation: utility loss and lack of edge adaptation.
- Gap: edge SLM assists DP strength selection and restoration.
- Evidence Level: paper-page-level only.
- How to Cite or Use: black-box privacy baseline.

### DP-Fusion

- Problem: token-level DP for LLM inference.
- Method: token-level privacy mechanism.
- Results: no numeric claims used.
- Relevance: privacy definition baseline.
- Difference: not a system/cloud-edge paper.
- Limitation: deployment cost and routing absent.
- Gap: apply token-level DP selectively under edge sensitivity.
- Evidence Level: paper-page-level only.
- How to Cite or Use: method inspiration.

### Casper

- Problem: privacy in web-based LLM prompts.
- Method: prompt sanitization.
- Results: no numeric claims used.
- Relevance: practical baseline.
- Difference: no full cloud-edge inference architecture.
- Limitation: explicit sanitization may miss implicit leakage.
- Gap: edge utility prediction and response repair.
- Evidence Level: paper-page-level only.
- How to Cite or Use: baseline / motivation.

## 6. Research Themes

### Adaptive cloud-edge collaboration

- representative papers: PRISM, Floe, EdgeShard, Splitwise.
- shared problem setting: edge is cheaper/private but weaker; cloud is capable but privacy-sensitive.
- method pattern: route, split, specialize or offload.
- solved issues: feasibility and some serving efficiency.
- remaining issues: formal privacy, implicit leakage, black-box API compatibility.
- relation to our topic: central.

### Prompt/text privacy

- representative papers: PrivacyRestore, Casper, TextObfuscator, CusText.
- shared problem setting: protect sensitive prompt before cloud inference.
- method pattern: remove, obfuscate, perturb, restore.
- solved issues: practical local privacy layer.
- remaining issues: semantic leakage and utility restoration.
- relation to our topic: core privacy mechanism layer.

### Formal DP inference

- representative papers: Split-and-Denoise, InferDPT, DP-Fusion, Token-Level Privacy.
- shared problem setting: guarantee privacy during LLM inference.
- method pattern: LDP, token DP, contextual privacy.
- solved issues: privacy definitions and mechanisms.
- remaining issues: deployment and cloud-edge routing.
- relation to our topic: necessary for rigorous contribution.

### Cryptographic secure inference

- representative papers: CipherGPT, Iron, BOLT, BumbleBee, NEXUS.
- shared problem setting: protect inference via cryptographic protocols.
- method pattern: HE/MPC/2PC protocol optimization.
- solved issues: strong privacy guarantees.
- remaining issues: overhead and cloud API practicality.
- relation to our topic: strong but costly baseline.

## 7. Consensus and Disagreements

### Consensus

- Raw cloud LLM prompts create privacy risk.
- Sanitization, DP and crypto each expose a privacy-utility-cost trade-off.
- Edge/local processing can reduce exposure but may reduce capability.
- Formal privacy claims need explicit threat models and metrics.
- Cloud-edge systems need latency, cost and possibly energy evaluation, not only answer quality.

### Disagreements

- Whether semantic sketches are private enough.
- Whether DP perturbation preserves enough utility for complex reasoning tasks.
- Whether cryptographic private inference can be practical for large LLMs.
- Whether local SLMs can reliably detect sensitivity and restore utility.
- Which privacy metric should dominate: PII leakage, token DP, semantic leakage, attribute inference, or cryptographic security.

## 8. Direct Competitors

### PRISM

- paper: PRISM: Privacy-Aware Routing for Adaptive Cloud-Edge LLM Inference via Semantic Sketch Collaboration.
- why it is a competitor: already proposes privacy-aware cloud-edge LLM inference via semantic sketch collaboration.
- novelty risk: High.
- difference from our topic: future work must define a distinct mechanism or stronger evaluation.
- how to distinguish our future work: focus on implicit privacy, black-box APIs, stronger formal guarantees, different route set, or multi-objective cost/privacy optimization.

### PrivacyRestore

- paper: PrivacyRestore.
- why it is a competitor: protects LLM inference through privacy removal/restoration.
- novelty risk: High.
- difference from our topic: less cloud-edge/SLM-centric.
- how to distinguish: adaptive edge/cloud collaboration and implicit/private semantic routing.

### Split-and-Denoise

- paper: Split-and-Denoise.
- why it is a competitor: split inference + LDP is close to cloud-edge privacy.
- novelty risk: High.
- difference from our topic: embedding split requires internals; future work can target black-box cloud APIs or route-level collaboration.
- how to distinguish: route-level, API-compatible, cost-aware privacy.

### CipherGPT

- paper: CipherGPT.
- why it is a competitor: strong secure GPT inference.
- novelty risk: High for broad private inference claims; Medium if future work is explicitly lightweight cloud-edge routing.
- difference from our topic: cryptographic protocol rather than semantic cloud-edge cooperation.
- how to distinguish: practical lightweight deployment and tiered privacy choices.

## 9. Open Gaps for Idea Generation

### Gap 1: Implicit Privacy-Aware Cloud Routing

- Description: current systems often detect explicit private spans but not implicit sensitive attributes.
- Why existing work does not solve it: PrivacyRestore/Casper focus on sanitization; PRISM must be deep read to determine implicit-privacy coverage.
- Related papers: PRISM, PrivacyRestore, Casper, LLM-PBE.
- Possible research direction: edge-side implicit privacy risk estimator that decides local answer/sanitized cloud/sketch/DP route.
- Needed experiment: private attribute leakage, task quality, routing accuracy, latency.
- Risk: High due to PRISM.
- Potential contribution: stronger threat model for cloud-edge LLM privacy.

### Gap 2: Black-Box Compatible Cloud-Edge Privacy Wrapper

- Description: many users only access remote LLM APIs and cannot split model layers.
- Why existing work does not solve it: Split-and-Denoise needs internal split; crypto may require protocol support; PRISM/Floe assumptions require verification.
- Related papers: InferDPT, Casper, PrivacyRestore.
- Possible research direction: local SLM rewrite/restoration/verifier around closed-box API.
- Needed experiment: closed-box LLM tasks with privacy/quality/latency comparison.
- Risk: Medium.
- Potential contribution: deployable privacy-preserving LLM inference system.

### Gap 3: Formal Privacy for Semantic Sketch Collaboration

- Description: semantic sketches may leak private facts despite omitting raw text.
- Why existing work does not solve it: semantic abstraction is not automatically a formal guarantee.
- Related papers: PRISM, Token-Level Privacy, DP-Fusion.
- Possible research direction: token/entity/attribute-level DP for semantic sketches.
- Needed experiment: leakage attacks against sketches and utility recovery.
- Risk: High.
- Potential contribution: rigorous privacy definition for cloud-edge collaboration.

### Gap 4: Multi-Route Privacy-Cost-Utility Optimization

- Description: no single mechanism is optimal for all prompts.
- Why existing work does not solve it: existing papers usually commit to one main mechanism.
- Related papers: PRISM, Split-and-Denoise, CipherGPT, DP-Fusion, Casper.
- Possible research direction: route policy among local SLM, sanitized cloud, DP cloud, crypto path.
- Needed experiment: Pareto frontier of privacy, quality, latency, energy.
- Risk: Medium-High.
- Potential contribution: practical decision framework for privacy-preserving cloud-edge LLM inference.

### Gap 5: Edge-Side Utility Prediction and Repair

- Description: sanitization can make prompts unusable, but users need to know before sending to cloud.
- Why existing work does not solve it: utility loss is often measured after inference, not predicted before cloud call.
- Related papers: Preempting Text Sanitization Utility, PrivacyRestore, Casper.
- Possible research direction: edge SLM predicts whether sanitized prompt retains task intent and repairs outputs.
- Needed experiment: utility prediction accuracy, answer quality, leakage.
- Risk: Low-Medium.
- Potential contribution: improves practical prompt privacy.

## 10. Recommended Deep Reads

| Paper | Why Deep Read | Priority | Needed Reading Level |
|---|---|---|---|
| PRISM | closest competitor; may already cover main idea | P0 | PDF-level |
| PrivacyRestore | direct prompt privacy competitor | P0 | PDF-level |
| Split-and-Denoise | split+LDP direct competitor | P0 | PDF-level |
| Floe | cloud-edge LLM-SLM system | P1 | PDF-level |
| CipherGPT | strong crypto GPT baseline | P1 | PDF-level |
| DP-Fusion | formal token-level DP | P1 | PDF-level |
| InferDPT | black-box DP inference baseline | P1 | PDF-level |
| Casper | practical prompt sanitizer | P2 | PDF-level |
| Splitwise | system evaluation baseline | P2 | PDF-level |

## 11. Citation TODO

Need BibTeX for all retained papers. Do not invent BibTeX. Priority:

- PRISM
- PrivacyRestore
- Split-and-Denoise
- Floe
- CipherGPT
- InferDPT
- DP-Fusion
- Token-Level Privacy in LLMs
- Casper
- TextObfuscator
- CusText
- Iron
- BOLT
- BumbleBee
- NEXUS
- Splitwise
- EdgeShard
- LLM-PBE

## 12. Limitations of This Search

- CCF status has not been fully verified from a definitive CCF source.
- Many analyses are paper-page-level only.
- Google Scholar was used only as discovery, not a final auditable source.
- Some 2025/2026 preprints may have updated publication status.
- CCS, USENIX Security, OSDI, SOSP, NSDI and EuroSys targeted searches did not retain strong exact matches, but deeper proceedings search may find more systems/security papers.
- No local PDFs were read.
- No experimental numbers were copied because PDF-level verification was not performed.
- PRISM, PrivacyRestore and Split-and-Denoise must be deep read before finalizing any new idea.

## Research Search State Update

- Current Round: Round 7 final revised RESEARCH_LIT.md
- Completed: full research-lit workflow, quality check and final revision
- Next Round: idea generation can start after P0 deep reads
- Candidate Papers So Far: 23
- Core Papers Selected: 15
- Possible Direct Competitors Found: 7
- Verification Issues: CCF verification, PDF-level reading, publication status for some arXiv papers
- Waiting for User Confirmation: no; workflow completed

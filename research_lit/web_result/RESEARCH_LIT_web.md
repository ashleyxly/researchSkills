# 01_RESEARCH_LIT.md

## 1. Search Configuration

- **Topic:** privacy-preserving inference for large language models under cloud-edge collaboration
- **Sources:** web, arXiv, Semantic Scholar, Google Scholar, conference proceedings, ACL Anthology, OpenReview, ACM DL, IEEE Computer Society / Xplore-style pages, USENIX, NDSS, VLDB / PVLDB pages
- **Year Range:** 2021–2026
- **Field Scope:** AI, NLP, Security / Privacy, Systems, Web / Data / IR
- **Venue Scope:** NeurIPS, ICML, ICLR, ACL, EMNLP, CCS, USENIX Security, NDSS, IEEE S&P, OSDI, SOSP, NSDI, EuroSys, plus highly relevant adjacent venues such as AAAI, NAACL, PVLDB, ASPLOS, ICWS, Findings of ACL / EMNLP, and arXiv preprints
- **CCF Scope:** prioritize CCF-A / CCF-B when verified; otherwise mark `needs verification`
- **Include Preprints:** true, but preprints are explicitly separated from peer-reviewed venues
- **Candidate Limit:** 40
- **Core Paper Limit:** 15
- **Search Date:** 2026-05-03
- **Search Limitations:**
  - Several papers were analyzed at `abstract-level only` or `paper-page-level only`; many still need PDF-level reading.
  - Any experimental number copied from an abstract or public paper page must be treated as `needs PDF-level confirmation` before use in a formal paper.
  - Some CCF statuses remain `needs verification`, especially ICLR, Findings tracks, IEEE TDSC, ICWS, ASPLOS, ACM Computing Surveys, and some journal venues.
  - Google Scholar / Semantic Scholar may show duplicate or stale metadata; canonical versions were preferred when a formal conference / journal version was found.
  - Very recent arXiv preprints may not yet have peer review.
  - This review is oriented toward idea generation, not a final publishable related-work section.

---

## 2. Search Queries Used

| Query | Target Source | Purpose | Result Summary | Notes |
|---|---|---|---|---|
| `"privacy-preserving inference" "large language models"` | Google Scholar / arXiv / OpenReview | Recent work / method | Found PrivacyRestore, Split-and-Denoise, InferDPT, SecFormer | Strongly relevant |
| `"private LLM inference" OR "privacy-preserving LLM inference"` | Google Scholar / arXiv | Recent work / system | Found Confidential Prompting, TruncFormer, No Free Lunch theorem, cryptographic routes | Useful for method taxonomy |
| `"cloud-edge" "large language model" inference privacy` | arXiv / Google Scholar | Direct competitor | Found PRISM, CE-CoLLM, CE-LSLM, privacy-aware split inference | High novelty-risk direction |
| `"edge-cloud" "LLM" "inference" "privacy"` | arXiv / Semantic Scholar | Direct competitor | Found PRISM and edge-cloud LLM collaboration papers | Competitor-oriented query executed |
| `"collaborative inference" "large language models" "privacy"` | arXiv / Semantic Scholar | Direct competitor | Found privacy-aware split inference and distributed inference attack work | Strong relevance |
| `"privacy-aware routing" "large language models"` | arXiv / AAAI / Semantic Scholar | Direct competitor | Found PRISM | Highest novelty-risk query |
| `"sanitized prompt" "cloud" "LLM"` | arXiv / ACL / NDSS | Direct competitor | Found PAPILLON, Prεεmpt, Casper, InferDPT | High relevance |
| `"semantic sketch" "LLM" "privacy"` | arXiv / AAAI | Direct competitor | Mainly found PRISM | Strong overlap with our topic |
| `"local differential privacy" "large language models" "inference"` | ICML / arXiv / ACL | Method | Found Split-and-Denoise, InferDPT, DP-Prompt, SanText | Method inspiration |
| `"prompt sanitization" "privacy-preserving" "LLM"` | ACL / NDSS / arXiv | Direct competitor | Found Prεεmpt, Casper, PAPILLON, prompt privacy survey | High relevance |
| `"split inference" "privacy" "transformer"` | arXiv / USENIX / CCS | Threat model / system | Found Privacy-Aware Split Inference, Depth Gives a False Sense of Privacy, Prompt Inference Attack | Important for attack evaluation |
| `"confidential computing" "large language model" inference` | arXiv / ASPLOS / USENIX | System / security | Found Confidential Prompting, PipeLLM, SecFormer, CipherGPT | Baseline category |
| `"LLM privacy benchmark" OR "privacy benchmark for large language models"` | NeurIPS / VLDB / ICLR | Benchmark | Found Beyond Memorization, SynthPAI, LLM-PBE | Evaluation references |
| `site:aclanthology.org "prompt privacy" "large language models"` | ACL Anthology | NLP venue search | Found PAPILLON, PrivacyRestore, DP-Prompt, SanText | NLP coverage |
| `site:usenix.org "large language model" "privacy" "inference"` | USENIX | Security venue search | Found internal state inversion / attack-oriented works | Threat model |
| `site:ndss-symposium.org "LLM" "privacy" "inference"` | NDSS | Security venue search | Found Prεεmpt and KV-cache leakage line | Strong security relevance |
| `site:dl.acm.org CCS "large language model" "privacy" "inference"` | ACM DL / CCS | Security venue search | Found Prompt Inference Attack on distributed LLM inference | Attack / evaluation reference |
| `OSDI/SOSP/NSDI/EuroSys "large language model" "inference" "privacy"` | Conference proceedings / web | Systems venue search | No strong OSDI/SOSP/NSDI/EuroSys direct competitor found; system-adjacent work found elsewhere | Search limitation |

---

## 3. Venue Coverage Report

| Field | Venue | CCF Status | Search Result | Notes |
|---|---|---|---|---|
| AI / ML | AAAI | CCF-A verified from previous CCF lookup | PRISM | Highly relevant direct competitor |
| AI / ML | NeurIPS | CCF-A verified from previous CCF lookup | SynthPAI, Private Attribute Inference from Images, DP prompt learning line | Benchmark / evaluation / method |
| AI / ML | ICML | CCF-A verified from previous CCF lookup | Split-and-Denoise | Direct competitor / method |
| AI / ML | ICLR | needs verification | Beyond Memorization, DP-ICL, DP-OPT | Important but CCF status unresolved |
| NLP | ACL | CCF-A verified from previous CCF lookup | PrivacyRestore | Direct competitor |
| NLP | NAACL | CCF-B verified from previous CCF lookup | PAPILLON | Direct competitor |
| NLP | EMNLP / Findings | CCF status for Findings needs verification | DP-Prompt, SanText | Method inspiration / background |
| Security / Privacy | NDSS | CCF-A verified from previous CCF lookup | Prεεmpt, KV-cache leakage work | Strong security relevance |
| Security / Privacy | ACM CCS | CCF-A verified from previous CCF lookup | Prompt Inference Attack | High-risk evaluation reference |
| Security / Privacy | USENIX Security | CCF-A verified from previous CCF lookup | Depth Gives a False Sense of Privacy | High-risk evaluation reference |
| Security / Privacy | IEEE S&P | CCF-A likely but not rechecked in this final pass | Searched but no stronger direct competitor found | Keep as future search target |
| Systems | OSDI / SOSP / NSDI / EuroSys | needs verification per venue | No strong direct match found | Search limitation |
| Systems | ASPLOS | needs verification | PipeLLM | Secure / confidential serving baseline |
| Systems / Services | ICWS | needs verification | CE-CoLLM | System-adjacent cloud-edge LLM work |
| Web / Data / IR | PVLDB / VLDB | CCF-A verified from previous lookup | LLM-PBE | Benchmark / toolkit |
| Other | arXiv | non-CCF preprint | CE-LSLM, Casper, Confidential Prompting, Privacy-Aware Split Inference | Useful but peer-review status varies |
| Other | ACM Computing Surveys | needs verification | Privacy Preserving Prompt Engineering Survey | Background / taxonomy |

---

## 4. Canonical Literature Table

| Paper | Year | Venue/Status | CCF Status | Method | Key Result | Relevance to Us | Novelty Risk | Source |
|---|---:|---|---|---|---|---|---|---|
| PRISM: Privacy-Aware Routing for Adaptive Cloud-Edge LLM Inference via Semantic Sketch Collaboration | 2026 | AAAI 2026 / arXiv | CCF-A | Sensitivity profiling, privacy-aware routing, adaptive two-layer LDP, cloud semantic sketch, edge SLM refinement | Abstract reports reduced energy/latency to 40–50% of Uniform/Selective LDP baselines while maintaining output quality | Strongest direct competitor | High | https://arxiv.org/abs/2511.22788 |
| PAPILLON: Privacy Preservation from Internet-based and Local Language Model Ensembles | 2025 | NAACL 2025 | CCF-B | Privacy-conscious delegation between local and API-based models | arXiv abstract reports 85.5% response-quality preservation and 7.5% privacy leakage | Direct competitor for local-cloud delegation | High | https://aclanthology.org/2025.naacl-long.173/ |
| PrivacyRestore: Privacy-Preserving Inference in LLMs via Privacy Removal and Restoration | 2025 | ACL 2025 | CCF-A | Remove privacy spans locally, send incomplete input + noisy meta restoration vector, restore via activation steering | Claims privacy protection with acceptable performance and overhead; no specific numbers recorded here | Direct competitor for removal/restoration | High | https://aclanthology.org/2025.acl-long.532/ |
| Split-and-Denoise | 2024 | ICML 2024 | CCF-A | Client executes embedding layer, adds LDP noise, server processes noisy embeddings, denoise downstream | Abstract reports over 10% average improvement over baselines under same privacy budget | Direct competitor for split + LDP private inference | High | https://arxiv.org/abs/2310.09130 |
| InferDPT | 2025 | IEEE TDSC / arXiv | needs verification | Perturbation module + extraction module for black-box LLMs; RANTEXT mechanism | Abstract reports RANTEXT >90% privacy protection rate at ε=6.0 against embedding revision attacks | Direct competitor for black-box perturb-and-extract | High | https://arxiv.org/abs/2310.12214 |
| Prεεmpt | 2026 | NDSS 2026 | CCF-A | Formal prompt sanitizer for sensitive prompts | Claims meaningful privacy guarantees while maintaining high utility; exact details need PDF-level reading | Direct competitor for prompt sanitization | High | https://www.ndss-symposium.org/ndss-paper/pr%CE%B5%CE%B5mpt-sanitizing-sensitive-prompts-for-llms/ |
| Casper | 2024 | arXiv preprint | non-CCF / needs verification | Browser-extension prompt sanitization with rules, NER, and local LLM topic identifier | Abstract reports 98.5% PII filtering accuracy and 89.9% topic detection accuracy on 4000 synthesized prompts | Possible direct competitor / baseline | Medium | https://arxiv.org/abs/2408.07004 |
| Privacy-Aware Split Inference with Speculative Decoding | 2026 | arXiv preprint | non-CCF | Trusted local GPU + untrusted cloud GPU; split transformer; lookahead decoding | Abstract reports 59% token recovery at 2-layer split and 35% at 8-layer split; throughput 8.7–9.3 tok/s for 7B under ~80ms WAN | Possible direct competitor for split-inference systems | High | https://arxiv.org/abs/2602.16760 |
| CE-CoLLM | 2025 | IEEE ICWS 2025 / arXiv | needs verification | Cloud-edge LLM collaboration with early exit, cloud context manager, quantization | Abstract reports up to 13.81% inference-time reduction and 84.55% cloud-cost reduction | System-adjacent possible competitor | Medium | https://arxiv.org/abs/2411.02829 |
| CE-LSLM | 2025 | arXiv preprint | non-CCF | Cloud LLM + edge SLM; semantic-level intermediate states; KV cache reuse and scheduling | Abstract claims better latency, stability, and concurrency, without specific numbers | System-adjacent possible competitor | Medium | https://arxiv.org/abs/2505.14085 |
| Prompt Inference Attack on Distributed LLM Inference Frameworks | 2025 | ACM CCS 2025 / arXiv | CCF-A | Reconstruct prompts from intermediate LLM outputs under distributed inference | Abstract reports >90% reconstruction accuracy for two attacks and >50% for the most constrained setting | Threat model / evaluation reference | High | https://arxiv.org/abs/2503.09291 |
| Depth Gives a False Sense of Privacy | 2025 | USENIX Security 2025 | CCF-A | Inversion attacks against LLM internal states | Abstract reports near-perfect inversion of a long medical prompt with 86.88 token-matching F1 from a Llama-3 middle layer | Threat model / evaluation reference | High | https://arxiv.org/abs/2507.16372 |
| Beyond Memorization | 2024 | ICLR 2024 | needs verification | Study LLM inference-time private attribute inference | Abstract reports up to 85% top-1 and 95% top-3 attribute inference accuracy | Motivation / evaluation reference | Medium | https://openreview.net/forum?id=kmn0BhQk7p |
| SynthPAI | 2024 | NeurIPS 2024 Datasets & Benchmarks | CCF-A | Synthetic Reddit-like comments labeled for personal attributes | Generates over 7,800 comments; useful for attribute-inference evaluation | Benchmark / dataset | Low | https://proceedings.neurips.cc/paper_files/paper/2024/hash/daa1816b84ca2d5051c87fb4d37dd540-Abstract-Datasets_and_Benchmarks_Track.html |
| LLM-PBE | 2024 | PVLDB / VLDB | CCF-A | Toolkit for evaluating LLM privacy risks across lifecycle, attacks, defenses, data types | Provides systematic privacy assessment toolkit | Benchmark / evaluation reference | Low | https://www.vldb.org/pvldb/vol17/p3201-li.pdf |
| Privacy Preserving Prompt Engineering: A Survey | 2025 | ACM Computing Surveys | needs verification | Survey of privacy protection methods for ICL and prompting | Provides taxonomy and limitations; not a new defense system | Survey / background | Background only | https://dl.acm.org/doi/10.1145/3729219 |
| DP-Prompt / Locally Differentially Private Document Generation | 2023 | Findings of EMNLP | Findings status needs verification | LDP document generation through zero-shot prompting | Useful for LDP text generation background | Method inspiration | Medium | https://aclanthology.org/2023.findings-emnlp.566/ |
| SanText | 2021 | Findings of ACL-IJCNLP | Findings status needs verification | Natural text sanitization with differential privacy | Foundational text sanitization work | Background / method inspiration | Low | https://arxiv.org/abs/2106.01221 |
| SecFormer | 2024 | Findings of ACL | Findings status needs verification | SMPC-based private Transformer inference | Cryptographic baseline | Method inspiration | Low | https://arxiv.org/abs/2401.00793 |
| Confidential Prompting | 2024 | arXiv preprint | non-CCF | Confidential computing for cloud LLM prompt protection | Alternative route to prompt privacy | System / method inspiration | Medium | https://arxiv.org/abs/2409.19134 |
| PipeLLM | 2025 | ASPLOS 2025 | needs verification | Speculative pipelined encryption for confidential LLM services | Secure serving baseline | System paper | Low | https://arxiv.org/abs/2411.03357 |

---

## 5. Core Paper Notes

### 5.1 PRISM: Privacy-Aware Routing for Adaptive Cloud-Edge LLM Inference via Semantic Sketch Collaboration

- **Problem:** Cloud LLM inference creates privacy and communication/energy risks, while edge-only inference is limited by local model capability and resources.
- **Method:** PRISM profiles entity-level sensitivity on the edge, uses soft gating to choose cloud/edge/collaboration, applies adaptive two-layer LDP on collaborative paths, asks the cloud LLM to generate a semantic sketch from the perturbed prompt, and lets the edge SLM refine the final answer using local context.
- **Results:** Abstract-level result: reports better privacy-utility trade-off and 40–50% energy/latency relative to Uniform/Selective LDP baselines. Needs PDF-level reading for exact experimental details.
- **Relevance:** Direct competitor.
- **Difference:** Very close to our topic. Potential differences must be in task definition, threat model, sketch leakage evaluation, cloud usefulness evaluation, and stronger local baselines.
- **Limitation:** May not fully prove that cloud semantic sketch is indispensable rather than template-like; sketch leakage needs closer evaluation.
- **Gap:** Define and evaluate cloud sketch usefulness and sketch-level privacy leakage.
- **Evidence Level:** abstract-level / paper-page-level only; needs PDF-level reading.
- **How to Cite or Use:** direct competitor; baseline; novelty-risk anchor.

### 5.2 PAPILLON

- **Problem:** Proprietary LLM providers create privacy concerns, while locally hosted open-source models are usually weaker.
- **Method:** Introduces Privacy-Conscious Delegation, chaining local and API-based models so the local model can protect privacy while using cloud model capabilities.
- **Results:** Abstract-level result: reports 85.5% quality preservation and 7.5% privacy leakage for the best pipeline. Needs PDF-level reading.
- **Relevance:** Direct competitor for local-cloud privacy delegation.
- **Difference:** Not necessarily framed as cloud-edge systems or semantic sketch, but local/cloud delegation is structurally close.
- **Limitation:** May not formalize cloud-edge cost, semantic sketch leakage, or strong local-template baselines.
- **Gap:** Quantify when local model should delegate to cloud, and how much cloud response actually contributes.
- **Evidence Level:** paper-page-level only.
- **How to Cite or Use:** direct competitor; baseline for local-cloud delegation.

### 5.3 PrivacyRestore

- **Problem:** Online LLM inference exposes private spans in user input; existing privacy methods can degrade utility or add high overhead.
- **Method:** Client removes privacy spans; server pretrains restoration vectors; client sends incomplete query and noisy meta restoration vector; server restores semantics through activation steering.
- **Results:** Claims effective privacy protection with acceptable performance and inference efficiency; no exact numbers recorded in this pass.
- **Relevance:** Direct competitor for privacy removal/restoration.
- **Difference:** Requires server-side restoration and activation steering, while our future work may target black-box cloud APIs or edge-cloud semantic collaboration.
- **Limitation:** Depends on span detection and server-side support; meta vectors may need leakage analysis.
- **Gap:** Black-box-compatible restoration or sketch-based collaboration without server activation injection.
- **Evidence Level:** paper-page-level only; needs PDF-level reading.
- **How to Cite or Use:** direct competitor; method inspiration.

### 5.4 Split-and-Denoise

- **Problem:** Directly transmitting text or embeddings to an inference server creates privacy leakage risk.
- **Method:** Client runs the token embedding layer, adds LDP noise to embeddings, sends noisy embeddings to the server, then denoises outputs for downstream tasks.
- **Results:** Abstract-level result: over 10% average improvement over baselines at the same privacy budget.
- **Relevance:** Direct competitor for client-side split + LDP private inference.
- **Difference:** Embedding-level interface, not semantic sketch; likely not black-box API compatible.
- **Limitation:** Noisy embeddings may still face inversion risk; generation quality evaluation may be limited.
- **Gap:** Compare embedding-level LDP with semantic-level sketch interfaces.
- **Evidence Level:** paper-page-level only.
- **How to Cite or Use:** baseline; method inspiration.

### 5.5 InferDPT

- **Problem:** Black-box LLMs create privacy risks, and existing private inference methods may have excessive computation/communication cost.
- **Method:** Uses a perturbation module to create differentially private perturbed prompts and an extraction module to recover coherent output from perturbed generations. Introduces RANTEXT for text perturbation.
- **Results:** Abstract-level result: comparable text generation quality to non-private GPT-4; RANTEXT over 90% protection rate at ε=6.0 against embedding revision attacks.
- **Relevance:** Direct competitor for black-box private LLM inference.
- **Difference:** Perturb-and-extract rather than cloud semantic sketch + edge final generation.
- **Limitation:** Cloud output may become generic under strong perturbation; context-level privacy remains uncertain.
- **Gap:** Test whether cloud should generate a structured sketch rather than a full perturbed answer.
- **Evidence Level:** paper-page-level only.
- **How to Cite or Use:** black-box baseline; direct competitor.

### 5.6 Prεεmpt

- **Problem:** Sensitive prompts sent to proprietary LLM APIs need formal protection without losing utility.
- **Method:** Defines a cryptographically inspired prompt sanitizer that transforms prompts to protect sensitive tokens.
- **Results:** Paper page claims practical privacy guarantees and high utility; exact numbers need PDF-level reading.
- **Relevance:** Direct competitor for prompt sanitization.
- **Difference:** Sanitizer-focused, not cloud-edge SLM/LLM collaboration.
- **Limitation:** May focus on token-level sensitive information more than contextual/attribute inference.
- **Gap:** Evaluate whether sanitized prompts or sketches still leak contextual attributes.
- **Evidence Level:** paper-page-level only; needs PDF-level reading.
- **How to Cite or Use:** prompt sanitizer baseline; formal privacy related work.

### 5.7 Casper

- **Problem:** Web-based LLM services and third-party plugins may store, process, or share sensitive prompt data.
- **Method:** Browser extension that runs locally and combines rule-based filtering, NER, and a local LLM topic identifier.
- **Results:** Abstract-level result: 98.5% PII filtering accuracy and 89.9% privacy-sensitive topic detection on 4000 synthesized prompts.
- **Relevance:** Possible direct competitor / baseline for local prompt sanitization.
- **Difference:** No cloud-edge sketch or local final generation; mainly pre-cloud sanitization.
- **Limitation:** Removing information can damage utility; contextual privacy remains hard.
- **Gap:** Use Casper-like sanitization as baseline against semantic abstraction.
- **Evidence Level:** abstract-level only.
- **How to Cite or Use:** baseline; related work.

### 5.8 Privacy-Aware Split Inference with Speculative Decoding

- **Problem:** Split LLM inference over WANs needs privacy-aware design without destroying throughput.
- **Method:** Keeps embedding/unembedding layers local, sends intermediate activations to untrusted cloud GPU, and uses lookahead/speculative decoding.
- **Results:** Abstract-level result: 2-layer split allows ~59% token recovery; 8-layer split ~35%; 7B throughput 8.7–9.3 tok/s under ~80ms WAN.
- **Relevance:** Possible direct competitor for split-inference system design.
- **Difference:** Activation interface rather than semantic sketch.
- **Limitation:** Still leaks activations; not a formal privacy guarantee.
- **Gap:** Compare semantic-level and activation-level interfaces under the same threat model.
- **Evidence Level:** abstract-level only.
- **How to Cite or Use:** system baseline; threat-model comparison.

### 5.9 CE-CoLLM

- **Problem:** Edge devices have limited resources, while cloud-only LLM inference has latency and cost issues.
- **Method:** Cloud-edge collaboration with edge standalone and cloud-edge collaborative modes; uses early exit, cloud context manager, and quantization.
- **Results:** Abstract-level result: up to 13.81% inference-time reduction and 84.55% cloud-cost reduction.
- **Relevance:** System-adjacent possible competitor.
- **Difference:** Efficiency-oriented more than privacy-oriented.
- **Limitation:** Does not provide strong privacy mechanism in the abstract-level evidence.
- **Gap:** Add privacy-aware routing and sketch leakage evaluation to edge-cloud efficiency systems.
- **Evidence Level:** abstract-level / paper-page-level only.
- **How to Cite or Use:** system related work; efficiency baseline.

### 5.10 CE-LSLM

- **Problem:** 6G intelligent services require low latency, reliability, and privacy preservation under edge constraints.
- **Method:** Cloud LLM + edge SLM collaborative architecture with semantic-level intermediate state sharing, KV-cache reuse, scheduling, layer alignment, and compression.
- **Results:** Abstract claims better adaptability and scalability but no concrete numbers in the abstract.
- **Relevance:** System-adjacent possible competitor.
- **Difference:** Privacy definition and threat model are unclear; more systems/communication oriented.
- **Limitation:** Semantic states may still leak privacy; needs attack evaluation.
- **Gap:** Privacy analysis of semantic-level intermediate states.
- **Evidence Level:** abstract-level only.
- **How to Cite or Use:** system related work.

### 5.11 Prompt Inference Attack on Distributed LLM Inference Frameworks

- **Problem:** Distributed LLM inference transmits intermediate outputs that may leak original prompts.
- **Method:** Designs three prompt inference attacks under different query and auxiliary-data constraints.
- **Results:** Abstract-level result: first two attacks exceed 90% reconstruction accuracy; third often exceeds 50%.
- **Relevance:** Evaluation reference / threat model.
- **Difference:** Attack paper, not a defense or cloud-edge collaboration framework.
- **Limitation:** Focuses on intermediate outputs; may not directly apply to semantic sketches without adaptation.
- **Gap:** Extend prompt inference attacks to sanitized prompts and semantic sketches.
- **Evidence Level:** abstract-level / paper-page-level only.
- **How to Cite or Use:** threat model; attack baseline.

### 5.12 Depth Gives a False Sense of Privacy

- **Problem:** Deep LLM internal states are often assumed hard to invert, but collaborative inference exposes such states.
- **Method:** Proposes optimization-based and generation-based inversion attacks against internal states.
- **Results:** Abstract-level result: a 4,112-token medical prompt can be nearly perfectly inverted with 86.88 token-matching F1 from a Llama-3 middle layer.
- **Relevance:** Threat model / evaluation reference.
- **Difference:** Attack paper, not an end-to-end privacy-preserving system.
- **Limitation:** Internal-state attacks may not directly apply to structured semantic sketches.
- **Gap:** Build sketch inversion and attribute inference attacks.
- **Evidence Level:** paper-page-level only.
- **How to Cite or Use:** motivation; attack baseline.

### 5.13 Beyond Memorization

- **Problem:** LLM privacy research focused too much on training data memorization while inference-time attribute inference remained underexplored.
- **Method:** Studies pretrained LLMs' ability to infer personal attributes from text at inference time.
- **Results:** Abstract-level result: up to 85% top-1 and 95% top-3 accuracy; anonymization and alignment are reported as ineffective mitigations.
- **Relevance:** Motivation and evaluation reference.
- **Difference:** Does not propose cloud-edge defense.
- **Limitation:** Needs adaptation to cloud-visible sketches and sanitized prompts.
- **Gap:** Use attribute inference as a metric for semantic-sketch leakage.
- **Evidence Level:** paper-page-level only.
- **How to Cite or Use:** motivation; privacy metric reference.

### 5.14 LLM-PBE

- **Problem:** LLM privacy risk evaluation lacks systematic tooling across attacks, defenses, data types, and model lifecycle stages.
- **Method:** Provides a toolkit for assessing LLM privacy risks over pretrained data, fine-tuned data, and custom prompts.
- **Results:** Toolkit paper; no single result should be treated as a method benchmark without PDF-level reading.
- **Relevance:** Evaluation reference.
- **Difference:** Not a cloud-edge system.
- **Limitation:** Does not specifically evaluate cloud-visible sketches.
- **Gap:** Extend benchmark to sanitized prompt / semantic sketch / edge-cloud artifacts.
- **Evidence Level:** paper-page-level only.
- **How to Cite or Use:** evaluation framework.

### 5.15 Privacy Preserving Prompt Engineering: A Survey

- **Problem:** Prompting and ICL introduce privacy risks; methods are scattered.
- **Method:** Surveys privacy protection methods for ICL and prompting.
- **Results:** Taxonomy and research-gap summary.
- **Relevance:** Survey / background.
- **Difference:** Not a direct method.
- **Limitation:** Too broad for cloud-edge semantic collaboration.
- **Gap:** Build a focused taxonomy for cloud-edge LLM inference privacy.
- **Evidence Level:** paper-page-level / abstract-level only.
- **How to Cite or Use:** related work structure and taxonomy.

---

## 6. Research Themes

### Theme 1: LLM inference-time privacy leakage and threat modeling

- **Representative papers:** Beyond Memorization, Prompt Inference Attack, Depth Gives a False Sense of Privacy, LLM-PBE, SynthPAI.
- **Shared problem setting:** User input, intermediate states, or cloud-visible artifacts can leak private information at inference time.
- **Method pattern:** Attribute inference, prompt reconstruction, internal-state inversion, benchmark construction.
- **Solved issues:** Establishes that inference-time privacy is broader than memorization.
- **Remaining issues:** No standard metric for semantic sketch leakage.
- **Relation to our topic:** Provides motivation and evaluation targets.

### Theme 2: Prompt sanitization and local obfuscation

- **Representative papers:** Prεεmpt, Casper, InferDPT, SanText, DP-Prompt.
- **Shared problem setting:** Users want to call cloud LLMs without exposing raw sensitive prompts.
- **Method pattern:** PII detection, sanitizer, LDP perturbation, prompt rewriting, local extraction.
- **Solved issues:** Practical and formal approaches exist for pre-cloud prompt protection.
- **Remaining issues:** Sanitized prompt may become too generic; attribute leakage remains possible.
- **Relation to our topic:** A key baseline category.

### Theme 3: LDP and perturbation-based private LLM inference

- **Representative papers:** Split-and-Denoise, InferDPT, DP-Prompt, SanText.
- **Shared problem setting:** Protect user input by perturbing text, tokens, examples, or embeddings.
- **Method pattern:** LDP mechanisms, exponential mechanism, noisy embeddings, denoising/extraction.
- **Solved issues:** Demonstrates feasible privacy-utility tradeoffs.
- **Remaining issues:** Strong perturbation may undermine cloud usefulness.
- **Relation to our topic:** Candidate privacy mechanism, but not sufficient to prove cloud-edge necessity.

### Theme 4: Local-cloud / edge-cloud LLM collaboration

- **Representative papers:** PRISM, PAPILLON, CE-CoLLM, CE-LSLM, Privacy-Aware Split Inference.
- **Shared problem setting:** Local models are private but weaker; cloud models are stronger but risky/costly.
- **Method pattern:** Delegation, routing, edge SLM + cloud LLM, semantic sketch, split inference.
- **Solved issues:** Shows feasibility of hybrid inference.
- **Remaining issues:** Cloud contribution and privacy leakage are often under-measured.
- **Relation to our topic:** Central research battlefield.

### Theme 5: Semantic sketch and intermediate-interface design

- **Representative papers:** PRISM, PrivacyRestore, InferDPT, CE-LSLM.
- **Shared problem setting:** The cloud should see something useful but less sensitive than raw prompt.
- **Method pattern:** Semantic sketch, sanitized prompt, restoration vector, semantic states.
- **Solved issues:** Multiple interface designs exist.
- **Remaining issues:** No systematic comparison of interface types.
- **Relation to our topic:** Promising direction for contribution.

### Theme 6: Confidential computing and cryptographic inference

- **Representative papers:** Confidential Prompting, PipeLLM, SecFormer, CipherGPT.
- **Shared problem setting:** Protect prompt/model computation cryptographically or inside confidential hardware.
- **Method pattern:** TEE, confidential VM, SMPC, encryption, 2PC.
- **Solved issues:** Avoids utility loss from prompt sanitization in some settings.
- **Remaining issues:** Heavy deployment and performance constraints; black-box API compatibility is limited.
- **Relation to our topic:** Baseline and contrastive related work.

---

## 7. Consensus and Disagreements

### Consensus

1. **Inference-time privacy is not just memorization.** LLMs can infer private attributes from user-provided text.
2. **Cloud LLMs create privacy exposure.** Sending raw prompts to proprietary/cloud services is risky.
3. **Local processing is useful but often insufficient.** Local models protect data locality but may lack capability.
4. **Intermediate representations are not automatically safe.** Activations, hidden states, KV caches, and sketches may leak.
5. **Privacy-utility trade-off is unavoidable.** Stronger privacy generally risks lower answer quality or higher cost.
6. **Black-box compatibility matters.** Many real deployments cannot modify cloud-side LLM internals.

### Disagreements

1. **Privacy metric:** PII removal, LDP, attribute inference resistance, prompt reconstruction resistance, and semantic leakage capture different risks.
2. **Utility metric:** Accuracy, LLM-judge score, human score, semantic similarity, task success, and cloud contribution are not interchangeable.
3. **Threat model:** Honest-but-curious cloud, malicious cloud, intermediate-state observer, third-party plugin, and multi-turn attacker are different.
4. **Cloud necessity:** Existing works do not always prove that cloud assistance is indispensable after strong sanitization.
5. **Semantic abstraction:** It may reduce raw leakage but still reveal attributes or become too generic.
6. **Edge cost:** Some methods understate local model, routing, sanitization, and extraction overhead.

---

## 8. Direct Competitors

### 8.1 PRISM

- **Paper:** PRISM: Privacy-Aware Routing for Adaptive Cloud-Edge LLM Inference via Semantic Sketch Collaboration.
- **Why it is a competitor:** It directly combines privacy-aware routing, cloud-edge LLM inference, adaptive LDP, semantic sketch, and edge refinement.
- **Novelty Risk:** High.
- **Difference from our topic:** The future work must differ by task, threat model, sketch leakage evaluation, cloud-usefulness metric, or stronger baselines.
- **How to distinguish our future work:** Prove that cloud sketch is not a local template; evaluate sketch-level privacy leakage; use stronger local-only and template baselines.

### 8.2 PAPILLON

- **Paper:** PAPILLON.
- **Why it is a competitor:** It chains local and API/cloud models to preserve privacy while using stronger proprietary models.
- **Novelty Risk:** High.
- **Difference from our topic:** It is more delegation-oriented and less explicitly cloud-edge systems oriented.
- **How to distinguish:** Focus on privacy-constrained semantic planning, cloud contribution decomposition, and cost/latency/privacy tradeoffs.

### 8.3 PrivacyRestore

- **Paper:** PrivacyRestore.
- **Why it is a competitor:** It removes privacy spans locally and restores semantics during inference.
- **Novelty Risk:** High.
- **Difference from our topic:** Requires server-side restoration and activation steering; not necessarily black-box or edge-SLM collaboration.
- **How to distinguish:** Use black-box-compatible semantic interfaces and evaluate cloud-visible artifacts.

### 8.4 Split-and-Denoise

- **Paper:** Split-and-Denoise.
- **Why it is a competitor:** It is a strong client-side split + LDP private inference method.
- **Novelty Risk:** High.
- **Difference from our topic:** Embedding-level interface rather than semantic-sketch interface.
- **How to distinguish:** Compare semantic-level sketching against noisy embeddings and show cloud-specific value.

### 8.5 InferDPT

- **Paper:** InferDPT.
- **Why it is a competitor:** It protects black-box LLM inference with perturbation and extraction.
- **Novelty Risk:** High.
- **Difference from our topic:** Perturb-and-extract rather than cloud planning + local final generation.
- **How to distinguish:** Emphasize structured sketch, local context fusion, and cloud usefulness under privacy constraints.

### 8.6 Prεεmpt

- **Paper:** Prεεmpt.
- **Why it is a competitor:** It formalizes prompt sanitization for sensitive prompts sent to LLMs.
- **Novelty Risk:** High.
- **Difference from our topic:** Prompt sanitizer rather than cloud-edge collaboration framework.
- **How to distinguish:** Treat it as sanitizer baseline and move toward sketch-level privacy and cloud contribution analysis.

---

## 9. Open Gaps for Idea Generation

### Gap 1: Cloud Sketch Usefulness Is Under-Defined

- **Description:** Existing cloud-edge sketch work does not always prove that cloud-generated sketches are more useful than local templates.
- **Why existing work does not solve it:** PRISM shows semantic sketch collaboration, but cloud contribution is not necessarily decomposed from local refinement.
- **Related papers:** PRISM, PAPILLON, InferDPT.
- **Possible research direction:** Define a cloud-sketch usefulness metric and local-template contrastive evaluation.
- **Needed experiment:** Compare cloud sketch vs local template vs local SLM-only vs retrieval-based local plan.
- **Risk:** High; cloud sketch may not outperform strong local baselines.
- **Potential contribution:** A rigorous benchmark proving or falsifying cloud assistance necessity.

### Gap 2: Semantic Sketch Privacy Leakage Is Under-Evaluated

- **Description:** Sketches may remove names but still reveal health, finance, location, profession, or intent.
- **Why existing work does not solve it:** Most works evaluate PII, DP, or prompt reconstruction, not sketch-level attribute leakage.
- **Related papers:** Beyond Memorization, PRISM, Prompt Inference Attack, Depth Gives a False Sense of Privacy.
- **Possible research direction:** Build sketch-to-attribute and sketch-to-prompt reconstruction attacks.
- **Needed experiment:** Attack raw prompts, sanitized prompts, semantic sketches, and noisy embeddings under the same tasks.
- **Risk:** Medium.
- **Potential contribution:** New privacy metric and attack benchmark for semantic interfaces.

### Gap 3: Edge-Cloud Interface Types Are Not Systematically Compared

- **Description:** Existing methods use raw text, sanitized text, perturbed text, embeddings, activations, sketches, or restoration vectors, but rarely compare them.
- **Why existing work does not solve it:** Most papers propose one interface and compare only within that design.
- **Related papers:** Split-and-Denoise, PrivacyRestore, InferDPT, PRISM, CE-LSLM, Privacy-Aware Split Inference.
- **Possible research direction:** Taxonomy and empirical comparison of cloud-visible interfaces.
- **Needed experiment:** Same task/model setting, compare privacy leakage, answer quality, latency, communication, edge compute.
- **Risk:** Medium.
- **Potential contribution:** Methodological framework and experimental map.

### Gap 4: Privacy-Aware Routing Does Not Account for Cloud Usefulness

- **Description:** Routing should not only ask “is this sensitive?” but also “will the cloud actually help?”
- **Why existing work does not solve it:** Existing routing is often sensitivity- or latency-aware, not cloud-gain-aware.
- **Related papers:** PRISM, CE-CoLLM, PAPILLON.
- **Possible research direction:** Routing score combining sensitivity risk, local solvability, and expected cloud gain.
- **Needed experiment:** Measure unnecessary cloud calls, false upload risk, quality gain, and cost reduction.
- **Risk:** Medium.
- **Potential contribution:** Privacy-and-usefulness-aware routing.

### Gap 5: Strong Local-Only Baselines Are Missing

- **Description:** Cloud-edge systems can overstate cloud value if they compare only against weak local baselines.
- **Why existing work does not solve it:** Local templates, local retrieval, and local SLM planning are often not strong baselines.
- **Related papers:** PRISM, PAPILLON, CE-CoLLM.
- **Possible research direction:** Build local-template and local-planning baselines for privacy-constrained tasks.
- **Needed experiment:** Compare final quality and privacy under cloud-free baselines.
- **Risk:** High.
- **Potential contribution:** More credible evaluation protocol; possibly a critique of existing cloud-edge claims.

### Gap 6: Contextual Privacy Beyond PII

- **Description:** PII removal is insufficient because attributes can be inferred from context.
- **Why existing work does not solve it:** Sanitizers often focus on explicit sensitive tokens.
- **Related papers:** Beyond Memorization, SynthPAI, Prεεmpt, Casper.
- **Possible research direction:** Attribute-aware abstraction or contextual-integrity-driven prompt transformation.
- **Needed experiment:** Attribute inference attacks before and after sanitization/sketching.
- **Risk:** Medium.
- **Potential contribution:** Stronger privacy definition for LLM inference.

### Gap 7: Black-Box-Compatible Semantic Collaboration

- **Description:** Real cloud LLMs are often black-box APIs; server-side activation steering or embedding input may not be available.
- **Why existing work does not solve it:** Some strong methods require server modification or non-standard inputs.
- **Related papers:** InferDPT, PAPILLON, Casper, Prεεmpt, PrivacyRestore.
- **Possible research direction:** Local structured schema generation → cloud sketch → local final answer with original context.
- **Needed experiment:** Use API-style cloud models and local SLMs; compare with perturb-and-extract.
- **Risk:** Medium.
- **Potential contribution:** Practical deployable privacy-preserving cloud-edge inference pipeline.

### Gap 8: Multi-Turn Privacy Accumulation

- **Description:** A single sanitized sketch may look safe, but multiple sketches over time can reveal a user profile.
- **Why existing work does not solve it:** Many papers focus on single-turn prompts.
- **Related papers:** Beyond Memorization, PAPILLON, Prompt Inference Attack, I Know What You Asked.
- **Possible research direction:** Multi-turn sketch leakage benchmark and privacy budget accounting.
- **Needed experiment:** Attack cumulative cloud-visible artifacts across a conversation.
- **Risk:** Medium-High.
- **Potential contribution:** Extension from single-turn prompt privacy to agentic / multi-turn cloud-edge privacy.

---

## 10. Recommended Deep Reads

| Paper | Why Deep Read | Priority | Needed Reading Level |
|---|---|---|---|
| PRISM | Highest direct overlap with privacy-aware cloud-edge semantic sketch collaboration | Very High | Full PDF-level reading |
| PAPILLON | Strong local-cloud privacy delegation baseline | Very High | Full PDF-level reading |
| PrivacyRestore | Key privacy removal/restoration mechanism | Very High | Full PDF-level reading |
| Split-and-Denoise | Strong LDP + split-inference baseline | Very High | Full PDF-level reading |
| InferDPT | Black-box perturbation + extraction competitor | Very High | Full PDF-level reading |
| Prεεmpt | Formal prompt sanitizer competitor | Very High | Full PDF-level reading |
| Prompt Inference Attack | Essential attack baseline for split/distributed inference | High | Full PDF-level reading |
| Depth Gives a False Sense of Privacy | Essential inversion-risk reference for intermediate states | High | Full PDF-level reading |
| Beyond Memorization | Core motivation for inferential privacy beyond PII | High | Full PDF-level reading |
| Privacy Preserving Prompt Engineering Survey | Taxonomy and related-work expansion | Medium | Targeted PDF-level reading |

---

## 11. Do-Not-Claim List Before Idea Generation

The following claims should **not** be made without substantial additional evidence, because they are already covered or strongly challenged by existing work:

1. **Do not claim** to be the first work on privacy-aware cloud-edge LLM inference. PRISM is already highly overlapping.
2. **Do not claim** to be the first work on semantic sketch collaboration for privacy-preserving LLM inference. PRISM explicitly uses semantic sketch collaboration.
3. **Do not claim** to be the first work on local-cloud privacy-preserving LLM delegation. PAPILLON is a strong related work.
4. **Do not claim** to be the first work on black-box privacy-preserving LLM inference. InferDPT is highly relevant.
5. **Do not claim** to be the first work on prompt sanitization for LLM privacy. Prεεmpt and Casper are relevant.
6. **Do not claim** that intermediate representations are naturally private. Prompt Inference Attack and Depth Gives a False Sense of Privacy directly challenge this assumption.
7. **Do not claim** that removing explicit PII is sufficient for privacy. Beyond Memorization and attribute-inference work show inferential privacy risk.
8. **Do not claim** cloud assistance is necessary unless strong local-only, local-template, local-retrieval, and local-SLM baselines are included.

## 12. Citation TODO

Do **not** fabricate BibTeX. The following need later BibTeX / official citation collection:

1. PRISM: Privacy-Aware Routing for Adaptive Cloud-Edge LLM Inference via Semantic Sketch Collaboration
2. PAPILLON: Privacy Preservation from Internet-based and Local Language Model Ensembles
3. PrivacyRestore: Privacy-Preserving Inference in Large Language Models via Privacy Removal and Restoration
4. Split-and-Denoise: Protect Large Language Model Inference with Local Differential Privacy
5. InferDPT: Privacy-Preserving Inference for Black-box Large Language Models
6. Prεεmpt: Sanitizing Sensitive Prompts for LLMs
7. Casper: Prompt Sanitization for Protecting User Privacy in Web-Based Large Language Models
8. Privacy-Aware Split Inference with Speculative Decoding for LLMs over WANs
9. CE-CoLLM: Efficient and Adaptive Large Language Models Through Cloud-Edge Collaboration
10. CE-LSLM: Efficient Large-Small Language Model Inference and Communication via Cloud-Edge Collaboration
11. Prompt Inference Attack on Distributed LLM Inference Frameworks
12. Depth Gives a False Sense of Privacy: LLM Internal States Inversion
13. Beyond Memorization: Violating Privacy via Inference with Large Language Models
14. SynthPAI: A Synthetic Dataset for Personal Attribute Inference
15. LLM-PBE: Assessing Data Privacy in Large Language Models
16. Privacy Preserving Prompt Engineering: A Survey
17. DP-Prompt / Locally Differentially Private Document Generation Using Zero Shot Prompting
18. SanText: Differential Privacy for Text Analytics via Natural Text Sanitization
19. SecFormer
20. Confidential Prompting
21. PipeLLM

---

## 13. Limitations of This Search

1. **CCF status is not fully verified.** AAAI, NeurIPS, ACL, ICML, NAACL, NDSS, CCS, USENIX Security, VLDB were treated as verified from previous CCF lookup, but ICLR, Findings tracks, IEEE TDSC, ICWS, ASPLOS, ACM Computing Surveys, and some journals remain `needs verification`.
2. **Several analyses are abstract-level only.** The most important papers still require PDF-level reading before quoting detailed claims.
3. **Google Scholar access is incomplete.** Some citation counts, alternate versions, and formal proceedings links may be missing.
4. **Some new preprints may later receive formal venue versions.** CE-LSLM, Casper, Privacy-Aware Split Inference, and Confidential Prompting should be rechecked later.
5. **Systems venues may be undercovered.** OSDI, SOSP, NSDI, EuroSys did not yield strong direct matches in this pass, but LLM systems papers may be indexed under different keywords.
6. **No full PDF figure/table extraction was performed.** This file is suitable for idea generation, not final related-work writing.
7. **Direct competitor risk is high.** PRISM especially overlaps strongly with cloud-edge privacy-aware semantic sketch collaboration.
8. **Evaluation remains the biggest open issue.** The next stage should not merely propose a new pipeline; it should prove cloud assistance necessity, measure sketch leakage, and compare strong local baselines.

---

## 14. Final Quality-Check Status

- **Decision:** Needs minor fixes before idea generation.
- **Reason:** The literature review is sufficiently complete for idea generation, but formal use still requires PDF-level reading of the strongest direct competitors and final CCF verification for unresolved venues.
- **Highest novelty-risk paper:** PRISM.
- **Highest-priority PDF reads:** PRISM, PAPILLON, PrivacyRestore, Split-and-Denoise, InferDPT, Prεεmpt.
- **Most promising idea-generation directions:**
  1. Cloud sketch usefulness evaluation;
  2. Sketch-level privacy leakage evaluation;
  3. Strong local-only / local-template baselines;
  4. Edge-cloud interface taxonomy;
  5. Cloud-usefulness-aware privacy routing.

## Research Search State Update

- **Current Round:** Final revised version after Round 7 quality check
- **Completed:** Generated `01_RESEARCH_LIT.md` with search configuration, queries, venue coverage, canonical literature table, core paper notes, research themes, consensus/disagreements, direct competitors, open gaps, recommended deep reads, citation TODO, and search limitations.
- **Next Round:** None — literature review workflow completed
- **Candidate Papers So Far:** 35 canonical entries from Round 3
- **Core Papers Selected:** 15
- **Possible Direct Competitors Found:**
  - Direct competitors: PRISM, PAPILLON, PrivacyRestore, Split-and-Denoise, InferDPT, Prεεmpt
  - Possible competitors: Casper, Privacy-Aware Split Inference, CE-CoLLM, CE-LSLM
  - High-risk evaluation / attack works: Prompt Inference Attack, Depth Gives a False Sense of Privacy
- **Verification Issues:**
  - PRISM requires full PDF-level reading and should be treated as highest novelty-risk.
  - CCF status remains unresolved for ICLR, Findings tracks, IEEE TDSC, ICWS, ASPLOS, ACM Computing Surveys, and several journals.
  - Many concrete numbers are abstract-level only and should not be quoted in a paper without PDF-level confirmation.
  - Sketch-level privacy leakage and cloud-assistance necessity are still open evaluation issues.
- **Waiting for User Confirmation:** No

当前 Round 已完成。  
请确认是否进入 Round 7。

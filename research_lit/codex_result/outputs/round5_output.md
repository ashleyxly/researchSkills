# Round 5: Research Landscape Synthesis

## 1. Main Research Themes

### Theme A: Adaptive Cloud-Edge LLM Collaboration

- representative papers: PRISM, Floe, EdgeShard, Splitwise.
- common problem setting: edge devices cannot run full cloud-scale LLMs, but users may not want to send all private input to the cloud.
- common method pattern: route requests, split inference phases, use edge SLM/local modules, or offload selective computation.
- what has been solved: feasibility of cloud-edge LLM/SLM collaboration and serving optimization.
- what remains unsolved: formal privacy guarantees, sensitivity-aware routing robustness, implicit private information, user-level cost/latency trade-off.
- relation to our research topic: central.

### Theme B: Prompt and Text Sanitization Before Cloud LLM Calls

- representative papers: PrivacyRestore, Casper, TextObfuscator, CusText, Preempting Text Sanitization Utility.
- common problem setting: user prompt contains PII or sensitive content before being sent to cloud LLM.
- common method pattern: remove private spans, obfuscate words/representations, apply DP perturbation, restore utility.
- what has been solved: practical prompt-level protection strategies.
- what remains unsolved: implicit privacy, restoration reliability, formal route selection, cloud-edge system integration.
- relation to our research topic: provides local privacy layer and baselines.

### Theme C: Formal DP for LLM Inference

- representative papers: Split-and-Denoise, InferDPT, DP-Fusion, Token-Level Privacy.
- common problem setting: provide formal privacy guarantees for tokens, prompts, embeddings, or generated outputs.
- common method pattern: local DP, token-level DP, contextual DP, perturb-and-denoise.
- what has been solved: a vocabulary of privacy definitions and mechanisms for LLM inference.
- what remains unsolved: deployment in practical cloud-edge systems and privacy-cost-quality co-optimization.
- relation to our research topic: key for defensible privacy claims.

### Theme D: Cryptographic Private Transformer/GPT Inference

- representative papers: CipherGPT, Iron, BOLT, BumbleBee, NEXUS, THE-X, MPCFormer.
- common problem setting: protect inference through HE/MPC/2PC rather than sanitization.
- common method pattern: replace nonlinear/attention operations with secure protocols or approximations.
- what has been solved: strong security under cryptographic assumptions for Transformer inference.
- what remains unsolved: scalability, latency, communication, black-box cloud API compatibility, edge feasibility.
- relation to our research topic: strong baseline but often different deployment model.

### Theme E: Privacy Benchmarks and Surveys

- representative papers: LLM-PBE, privacy risk surveys, cryptography-based LLM privacy lifecycle survey.
- common problem setting: evaluate privacy leakage, attacks and protection mechanisms.
- common method pattern: benchmark datasets, privacy tasks, lifecycle taxonomy.
- what has been solved: threat and evaluation vocabulary.
- what remains unsolved: standardized cloud-edge LLM privacy benchmark.
- relation to our research topic: supports evaluation protocol and threat model.

## 2. Timeline

- 2021-2022: private Transformer inference via MPC/HE and early secure inference systems, e.g. Iron, THE-X, MPCFormer.
- 2023: text sanitization and obfuscation methods mature in NLP; CipherGPT pushes GPT-specific secure inference.
- 2024: LLM-serving systems and split inference become prominent; Split-and-Denoise and Splitwise appear.
- 2025: prompt privacy and token-level privacy become more LLM-specific; PrivacyRestore, DP-Fusion, Casper, token-level privacy papers.
- 2026: cloud-edge LLM/SLM specialization and privacy-aware routing become a current frontier; Floe and PRISM are especially relevant.

## 3. Venue Distribution

- AI / ML: NeurIPS, ICML, ICLR, AAAI.
- NLP: ACL, Findings ACL, possibly EMNLP/Findings EMNLP.
- Security / Privacy: IEEE S&P, NDSS, IACR ePrint; CCS/USENIX searched but no strong exact match retained.
- Systems: ISCA, IEEE TPDS, IEEE IoT Journal; OSDI/SOSP/NSDI/EuroSys searched but no strong exact match retained.
- Web / Data / IR: PVLDB for privacy benchmark.
- Other: Springer/Journal surveys.

## 4. CCF Distribution

Because no CCF source was written into the candidate table as definitive evidence, most CCF fields remain `needs verification`.

- CCF-A papers: unknown / needs verification.
- CCF-B papers: unknown / needs verification.
- CCF-C papers: unknown / needs verification.
- non-CCF / preprints: arXiv, IACR ePrint, Springer surveys.
- unknown / needs verification: most conference venue ranks.

## 5. Consensus

- Sending raw prompts to cloud LLMs can leak sensitive information.
- Sanitization and obfuscation trade privacy for semantic utility.
- Formal DP mechanisms give clearer guarantees but often reduce utility.
- Cryptographic secure inference gives stronger security but has substantial latency/communication cost.
- Edge or local models can help keep sensitive information local, but their capability and routing reliability matter.
- Practical evaluation must include quality, privacy leakage, latency, compute and sometimes bandwidth/energy.

## 6. Disagreements

- Whether DP text perturbation is sufficient for semantic privacy.
- Whether private spans can be reliably detected before cloud inference.
- Whether cloud assistance is necessary for sensitive tasks or edge SLM can answer locally.
- Whether cryptographic private inference is practical enough compared with sanitization/edge routing.
- Which privacy metric should be used: entity leakage, token DP, semantic privacy, membership/attribute leakage, or formal cryptographic security.
- Whether semantic sketches preserve enough task information without leaking sensitive content.

## 7. Direct Competitor Analysis

### PRISM

- covers: privacy-aware adaptive cloud-edge LLM inference with semantic sketch collaboration.
- does not cover: needs PDF-level confirmation; possible gaps include implicit privacy, robust adversarial threat model, full cost/energy evaluation.
- novelty threat: very high.
- how to distinguish: future work must define a clearly different privacy mechanism, stronger threat model, richer evaluation, or different collaboration primitive.

### PrivacyRestore

- covers: prompt privacy removal/restoration for LLM inference.
- does not cover: cloud-edge routing/SLM collaboration as central mechanism.
- novelty threat: high for input privacy.
- how to distinguish: focus on edge/cloud adaptive collaboration and implicit/private semantic routing.

### Split-and-Denoise

- covers: split inference with local DP at embedding layer.
- does not cover: closed-box API and semantic edge/cloud routing.
- novelty threat: high for split+DP idea.
- how to distinguish: black-box compatibility, edge SLM, adaptive route selection, cost-aware deployment.

### CipherGPT

- covers: secure two-party GPT inference.
- does not cover: lightweight cloud-edge semantic collaboration.
- novelty threat: high if claiming private LLM inference broadly.
- how to distinguish: practical deployment, latency, and weaker-but-usable privacy trade-off.

## 8. Methodological Gaps

1. **Implicit-sensitive-information detection**: existing sanitizers often focus on explicit private spans; implicit sensitive attributes need stronger modeling.
2. **Adaptive privacy mechanism selection**: existing works typically choose one mechanism; a cloud-edge system could choose among local answer, semantic sketch, DP perturbation, or cryptographic path.
3. **Black-box compatible cloud-edge privacy**: split embedding approaches may need model internals; API-only settings remain important.
4. **Privacy guarantee for semantic sketches**: semantic abstractions may leak latent private facts; formalizing this is nontrivial.
5. **Edge SLM repair and verification**: edge model can restore or verify cloud output, but hallucination and leakage risks need measurement.

## 9. Evaluation Gaps

1. Need privacy-utility-latency tri-objective evaluation, not only privacy and task accuracy.
2. Need strong baselines spanning sanitization, DP, cryptographic inference and cloud-edge serving.
3. Need cost/latency/energy metrics for edge devices.
4. Need realistic threat models for malicious or honest-but-curious cloud APIs.
5. Need benchmark tasks with explicit and implicit private information.
6. Need ablations on sensitivity detector, route policy, edge SLM size and cloud LLM capability.

## 10. Opportunity Space

### Opportunity 1: Sensitivity-Aware Multi-Route LLM Inference

- motivation: one privacy mechanism is rarely optimal.
- related papers: PRISM, PrivacyRestore, Split-and-Denoise, Casper.
- what remains unsolved: adaptive policy with explicit privacy/latency/utility objective.
- possible technical direction: route among local SLM, sanitized cloud prompt, semantic sketch, DP perturbation.
- required experiments: leakage, answer quality, latency, edge cost.
- risk level: High because PRISM is close.
- expected contribution: practical adaptive cloud-edge privacy framework.

### Opportunity 2: Implicit Privacy Detection for Cloud LLM Prompts

- motivation: explicit PII masking is insufficient.
- related papers: PrivacyRestore, Casper, LLM-PBE.
- what remains unsolved: hidden/private attribute inference.
- possible technical direction: edge-side private attribute risk estimator.
- required experiments: attribute leakage and false positive/negative trade-off.
- risk level: Medium.
- expected contribution: stronger threat model and evaluation.

### Opportunity 3: Black-Box Privacy-Preserving Cloud LLM API Wrapper

- motivation: many real deployments cannot split model layers.
- related papers: InferDPT, Casper, PrivacyRestore.
- what remains unsolved: utility-preserving privacy without server modification.
- possible technical direction: local SLM rewrite + restoration + verifier.
- required experiments: closed-box APIs, utility/privacy/latency.
- risk level: Medium.
- expected contribution: deployable system.

### Opportunity 4: Formal Privacy for Semantic Sketches

- motivation: semantic sketches may leak private facts.
- related papers: PRISM, Token-Level Privacy, DP-Fusion.
- what remains unsolved: formal leakage definition for summaries/sketches.
- possible technical direction: token/entity/attribute-level DP for sketches.
- required experiments: leakage attacks and utility.
- risk level: High.
- expected contribution: defensible privacy guarantee.

### Opportunity 5: Hybrid Lightweight-Crypto Cloud-Edge Inference

- motivation: crypto is strong but expensive; sanitization is cheap but weaker.
- related papers: CipherGPT, Iron, BOLT, BumbleBee.
- what remains unsolved: when to trigger expensive secure path.
- possible technical direction: sensitivity-aware escalation to crypto protocol for high-risk spans.
- required experiments: runtime, bandwidth, privacy.
- risk level: Medium.
- expected contribution: tiered privacy system.

### Opportunity 6: Edge-Side Utility Prediction for Sanitized Prompts

- motivation: sanitized prompts may fail before cloud call.
- related papers: Preempting Text Sanitization Utility, Casper, PrivacyRestore.
- what remains unsolved: predicting when sanitized input will preserve task intent.
- possible technical direction: SLM predicts answerability and selects restoration strategy.
- required experiments: task success, privacy leakage, latency.
- risk level: Low-Medium.
- expected contribution: better practical prompt privacy.

## Research Search State Update

- Current Round: Round 5
- Completed: landscape synthesis, timeline, direct competitor analysis, gaps and opportunity space
- Next Round: Round 6 RESEARCH_LIT.md generation
- Candidate Papers So Far: 23
- Core Papers Selected: 15
- Possible Direct Competitors Found: 7
- Verification Issues: CCF status, PDF-level reading for numeric claims and exact threat models
- Waiting for User Confirmation: skipped by explicit user instruction to execute all rounds

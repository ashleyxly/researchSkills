# Round 4: Core Paper Analysis

## Paper ID: P01 PRISM

### Citation

Junfei Zhan et al., 2025 arXiv / accepted AAAI 2026, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

PRISM addresses privacy-preserving cloud-edge LLM inference where sensitive user information should not be fully sent to the cloud. It targets adaptive routing and collaboration between an edge small language model and a cloud LLM.

### Method

The paper uses semantic sketch collaboration: user input is transformed into a privacy-preserving sketch, while an edge SLM handles privacy-sensitive parts and a cloud LLM is used selectively. It reports privacy-aware routing based on entity sensitivity and local differential privacy.

### Key Results

The arXiv page states that PRISM improves privacy protection while preserving inference quality, but detailed experimental numbers are not used here without PDF-level verification.

### Relevance to Our Topic

direct competitor.

### Novelty Risk

High. It already combines the same critical ingredients: cloud-edge LLM inference, sensitivity-aware routing, semantic sketching, edge-side SLM and privacy protection.

### Difference

- task: very close to our target.
- threat model: appears focused on protecting sensitive entities/prompts from cloud exposure; details need PDF-level reading.
- privacy definition: includes LDP according to paper page; exact formal guarantee needs verification.
- model location: cloud LLM + edge SLM.
- cloud/edge split: explicit adaptive routing/sketch collaboration.
- input/output: user prompt/input; output refinement likely.
- evaluation metric: quality/privacy/latency details need PDF-level reading.
- system assumption: assumes edge SLM availability.

### Limitations

Potential limitations may include dependency on entity sensitivity detection, quality loss from semantic sketches, and unclear robustness to adversarial or implicit private information. These are needs PDF-level reading.

### Potential Gap

A future idea must distinguish itself by adding stronger threat models, measurable privacy leakage reduction, robust implicit-sensitive-information detection, or system-level cost/energy evidence beyond PRISM's setting.

### How to Cite or Use

direct competitor; must deep read before idea generation.

## Paper ID: P02 PrivacyRestore

### Citation

Ziqian Zeng et al., 2025, ACL 2025, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

PrivacyRestore studies privacy-preserving online LLM inference where user input contains private spans that should not be exposed to the LLM service.

### Method

It removes private information before inference and uses a restoration mechanism/vector to recover useful output. The method is designed for online inference and balances privacy with response quality.

### Key Results

The ACL paper page confirms the task and venue. Specific numeric gains are not reported here without PDF-level reading.

### Relevance to Our Topic

direct competitor.

### Novelty Risk

High. It directly solves a privacy-preserving LLM inference problem at the prompt/input level.

### Difference

- task: prompt privacy for LLM inference; close.
- threat model: cloud LLM should not see private spans.
- privacy definition: removal/restoration rather than full cloud-edge privacy routing.
- model location: likely client-side preprocessor + cloud LLM; not necessarily edge SLM/cloud-edge collaboration.
- cloud/edge split: not the central contribution.
- input/output: removes private input and restores output.
- evaluation metric: utility/privacy; exact metrics need PDF reading.
- system assumption: requires reliable private-span identification/restoration.

### Limitations

May be vulnerable to incomplete private-span detection and may not cover semantic/private inference from non-explicit identifiers.

### Potential Gap

Combine span-level privacy restoration with adaptive edge/cloud routing and cost-aware deployment, or handle implicit/private semantics rather than only removable spans.

### How to Cite or Use

direct competitor / related work / possible baseline.

## Paper ID: P03 Split-and-Denoise

### Citation

Peihua Mai et al., 2024, ICML 2024, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

The paper protects LLM inference by keeping part of the computation local and perturbing intermediate representations before sending them to the server.

### Method

It splits the inference pipeline at token embedding and applies a local differential privacy mechanism. The server then denoises or processes the perturbed representation to recover utility.

### Key Results

The ICML page verifies the existence and topic. Specific utility/privacy numbers are not cited without PDF-level verification.

### Relevance to Our Topic

direct competitor.

### Novelty Risk

High. It directly combines split inference and LDP, which is one of the most plausible cloud-edge privacy mechanisms.

### Difference

- task: LLM inference privacy.
- threat model: server should not infer original tokens/embeddings.
- privacy definition: local differential privacy.
- model location: client handles embedding/split point; server handles later layers.
- cloud/edge split: yes, but more model-layer split than semantic routing.
- input/output: token embeddings and generated output.
- evaluation metric: privacy-utility trade-off; numbers need PDF reading.
- system assumption: access to embedding/front-end or model internals.

### Limitations

May not apply to closed-box API-only cloud LLMs. It may also introduce utility loss and compute requirements on edge devices.

### Potential Gap

Design a black-box-compatible edge privacy layer or adaptive hybrid approach that chooses between sanitization, semantic sketching, local SLM response, and split embedding privacy.

### How to Cite or Use

direct competitor / baseline.

## Paper ID: P04 Floe

### Citation

Chunlin Tian et al., 2026, arXiv / accepted IEEE TPDS, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

Floe addresses real-time LLM-SLM inference by specializing edge SLMs with help from cloud LLMs while keeping personalization local.

### Method

It frames cloud-edge inference as federated specialization: a cloud LLM supports edge-side small models, and local specialization handles user-specific behavior.

### Key Results

The arXiv page states the setting and claimed effectiveness. Detailed metrics are not cited here without PDF-level reading.

### Relevance to Our Topic

possible direct competitor.

### Novelty Risk

High for cloud-edge architecture; Medium for formal privacy if the paper does not provide strong privacy guarantees beyond local data retention.

### Difference

- task: cloud-edge LLM-SLM inference.
- threat model: appears privacy/personalization oriented; exact adversary model needs verification.
- privacy definition: likely not formal DP/MPC; needs reading.
- model location: cloud LLM + edge SLM.
- cloud/edge split: central.
- input/output: user requests and SLM/LLM responses.
- evaluation metric: real-time inference; exact metrics need PDF reading.
- system assumption: federated/local specialization infrastructure.

### Limitations

May not protect individual prompts sent to cloud unless routing/privacy mechanism is explicit.

### Potential Gap

Add formal prompt-level privacy and sensitivity-aware routing to LLM-SLM specialization.

### How to Cite or Use

cloud-edge system baseline / possible competitor.

## Paper ID: P05 CipherGPT

### Citation

Xiaoyang Hou et al., 2023, IACR ePrint, CCF status: needs verification.

### Evidence Level

PDF-level from ePrint snippet/page; still needs full PDF-level reading for exact protocols.

### Problem

CipherGPT targets secure two-party GPT inference where client input and/or model information should be protected under cryptographic protocols.

### Method

It designs secure protocols for GPT components such as matrix multiplication, GELU and top-k operations, enabling GPT inference under two-party computation.

### Key Results

Specific speedup or overhead numbers are not used here without full PDF-level verification.

### Relevance to Our Topic

direct competitor as a strong privacy baseline, but architectural assumptions differ.

### Novelty Risk

High. If a future idea claims generic private LLM inference, CipherGPT is a major prior work.

### Difference

- task: secure GPT inference.
- threat model: cryptographic two-party setting.
- privacy definition: simulation/cryptographic security, likely stronger than DP; needs verification.
- model location: two-party protocol rather than semantic cloud-edge split.
- cloud/edge split: not framed as edge SLM/cloud LLM collaboration.
- input/output: encrypted/secret-shared inference data.
- evaluation metric: cryptographic runtime/communication.
- system assumption: both sides run secure protocols.

### Limitations

Likely much higher latency/communication than practical cloud API inference; may be hard for edge devices and large contemporary LLMs.

### Potential Gap

Compare lightweight semantic/DP cloud-edge protection against cryptographic baselines in privacy strength, utility and latency.

### How to Cite or Use

direct competitor / strong security baseline.

## Paper ID: P06 InferDPT

### Citation

Meng Tong et al., 2023 arXiv, revised 2026, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

InferDPT addresses privacy-preserving inference for closed-box LLM services where users cannot inspect or modify the remote model.

### Method

The method applies differential privacy oriented text transformation/generation before interacting with a closed-box LLM.

### Key Results

Claims require PDF-level confirmation; no numeric results are reused here.

### Relevance to Our Topic

possible direct competitor.

### Novelty Risk

Medium. It is close for closed-box private inference, but not explicitly cloud-edge collaborative.

### Difference

- task: closed-box LLM privacy.
- threat model: remote black-box provider.
- privacy definition: DP-style guarantee; exact form needs reading.
- model location: local mechanism + remote LLM.
- cloud/edge split: limited; no full edge/cloud system.
- input/output: transformed prompt and LLM output.
- evaluation metric: privacy/utility; needs reading.
- system assumption: no server modification.

### Limitations

May suffer utility loss and may not exploit edge models for adaptive collaboration.

### Potential Gap

Use edge SLM to adapt DP strength, detect sensitive segments, or recover utility after DP perturbation.

### How to Cite or Use

related work / possible baseline.

## Paper ID: P07 DP-Fusion

### Citation

Rushil Thareja et al., 2025/2026, ICLR 2026 OpenReview, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

DP-Fusion focuses on token-level differential privacy during LLM inference.

### Method

The paper frames privacy at token level and combines generation/selection mechanisms to satisfy DP constraints while preserving utility.

### Key Results

OpenReview verifies title and setting. Numeric claims are not cited without PDF-level reading.

### Relevance to Our Topic

possible direct competitor / method inspiration.

### Novelty Risk

Medium. It may cover a formal privacy mechanism that future cloud-edge work would need to compare against.

### Difference

- task: token-level private generation/inference.
- threat model: token disclosure/leakage.
- privacy definition: token-level DP.
- model location: not primarily cloud-edge.
- cloud/edge split: not central.
- input/output: token sequences.
- evaluation metric: privacy-utility trade-off.
- system assumption: mechanism integration with inference.

### Limitations

May not address latency, edge compute, semantic routing or realistic cloud API deployment.

### Potential Gap

Apply token-level DP selectively under edge-side sensitivity estimation and route only low-risk information to cloud.

### How to Cite or Use

method inspiration / privacy definition baseline.

## Paper ID: P08 Token-Level Privacy in LLMs

### Citation

Re'em Harel et al., 2025, arXiv, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

This work studies contextual privacy at token level for remote language model services.

### Method

It appears to define privacy around token substitutions or contextual sensitivity, making token-level privacy more semantically meaningful than raw LDP text perturbation.

### Key Results

No numeric claims are used without PDF-level verification.

### Relevance to Our Topic

method inspiration.

### Novelty Risk

Medium. The privacy definition may overlap with future semantic privacy claims.

### Difference

- task: token privacy.
- threat model: token-level inference/leakage.
- privacy definition: contextual token privacy.
- model location: remote service assumed.
- cloud/edge split: absent.
- input/output: tokens/text.
- evaluation metric: privacy/utility.
- system assumption: text-level transformations.

### Limitations

Does not by itself solve cloud-edge collaboration or system deployment.

### Potential Gap

Combine token-level semantic privacy with cloud-edge route selection and SLM-based reconstruction.

### How to Cite or Use

method inspiration / related work.

## Paper ID: P09 Casper

### Citation

Chun Jie Chong et al., 2024/2025, arXiv / conference status needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

Casper protects user privacy in web-based LLM services by sanitizing prompts before submission.

### Method

It detects and modifies sensitive spans locally, likely through a browser-side or client-side layer.

### Key Results

No numeric claims are reused without PDF-level reading.

### Relevance to Our Topic

supporting work / practical baseline.

### Novelty Risk

Medium. It is practical and close to prompt sanitization, but not full cloud-edge LLM inference.

### Difference

- task: browser prompt privacy.
- threat model: web/cloud LLM sees sanitized prompt.
- privacy definition: sanitization-based; formal privacy unclear.
- model location: browser/client + cloud LLM.
- cloud/edge split: lightweight local preprocessing only.
- input/output: prompt.
- evaluation metric: privacy/utility; needs reading.
- system assumption: browser extension or client middleware.

### Limitations

Sanitization may remove utility, miss implicit private information, and lacks adaptive cloud-edge model collaboration.

### Potential Gap

Evaluate how edge SLMs can predict sanitization utility and perform response repair.

### How to Cite or Use

baseline / motivation.

## Paper ID: P10 TextObfuscator

### Citation

Xin Zhou et al., 2023, Findings ACL 2023, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

TextObfuscator protects privacy when using cloud-based pretrained language models.

### Method

It obfuscates word representations before sending them to a cloud PLM, aiming to preserve task utility while reducing private leakage.

### Key Results

ACL page verifies the contribution. Numeric results are not reused without PDF-level reading.

### Relevance to Our Topic

method inspiration.

### Novelty Risk

Medium. It overlaps with representation-level privacy but is not LLM cloud-edge collaboration.

### Difference

- task: cloud PLM inference privacy.
- threat model: cloud sees obfuscated representations.
- privacy definition: obfuscation/leakage; exact metric needs reading.
- model location: local obfuscator + cloud model.
- cloud/edge split: partial preprocessing.
- input/output: representations.
- evaluation metric: task utility/privacy leakage.
- system assumption: access to representation pipeline.

### Limitations

May not fit closed-box LLM APIs or generative tasks.

### Potential Gap

Extend representation obfuscation to generative LLMs with edge-side semantic repair and cost constraints.

### How to Cite or Use

method inspiration / related work.

## Paper ID: P11 CusText

### Citation

Sai Chen et al., 2023, Findings ACL 2023, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

CusText studies text sanitization under differential privacy.

### Method

It customizes sanitization based on semantic or task-relevant text properties while satisfying DP-style privacy.

### Key Results

No exact results are reused without PDF-level reading.

### Relevance to Our Topic

method inspiration.

### Novelty Risk

Medium. It is important for privacy mechanism design, but not LLM cloud-edge inference by itself.

### Difference

- task: text sanitization.
- threat model: private text disclosure.
- privacy definition: differential privacy.
- model location: local sanitizer.
- cloud/edge split: not central.
- input/output: sanitized text.
- evaluation metric: utility/privacy.
- system assumption: text transformation before downstream use.

### Limitations

Does not directly address LLM generation, routing or edge/cloud latency.

### Potential Gap

Use DP text sanitization as one route among multiple cloud-edge inference strategies.

### How to Cite or Use

baseline / method inspiration.

## Paper ID: P13 Iron

### Citation

Meng Hao et al., 2022, NeurIPS 2022, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

Iron enables private inference on Transformer models in client-server settings.

### Method

It proposes efficient privacy-preserving Transformer inference mechanisms, likely replacing costly components with approximations/protocol optimizations.

### Key Results

No numeric results are cited without PDF-level reading.

### Relevance to Our Topic

supporting work / strong baseline.

### Novelty Risk

Medium. Strong for private Transformer inference, but less aligned with edge/cloud semantic collaboration.

### Difference

- task: private Transformer inference.
- threat model: server/client privacy in protocol.
- privacy definition: crypto/private inference; exact model needs reading.
- model location: protocol-based.
- cloud/edge split: not semantic routing.
- input/output: model inference data.
- evaluation metric: runtime/accuracy.
- system assumption: protocol support.

### Limitations

Likely high overhead and may not target very large black-box cloud LLM APIs.

### Potential Gap

Use Iron-like methods only for high-sensitivity route while using cheaper semantic/DP routes for lower sensitivity.

### How to Cite or Use

security baseline / related work.

## Paper ID: P14 BOLT

### Citation

Qi Pang et al., 2024, IEEE S&P 2024 / IACR ePrint, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

BOLT targets accurate and efficient privacy-preserving inference for Transformers.

### Method

It proposes protocol/system optimizations for private Transformer inference with attention to accuracy and efficiency.

### Key Results

Specific overhead and accuracy claims are not cited without PDF-level reading.

### Relevance to Our Topic

supporting work / crypto baseline.

### Novelty Risk

Medium. It is strong for secure Transformer inference, but does not appear to be cloud-edge semantic collaboration.

### Difference

- task: private Transformer inference.
- threat model: cryptographic/private inference.
- privacy definition: needs reading.
- model location: secure protocol participants.
- cloud/edge split: not the target abstraction.
- input/output: private inference values.
- evaluation metric: runtime/accuracy.
- system assumption: protocol-compatible deployment.

### Limitations

Potentially too heavy for edge/mobile real-time LLM collaboration.

### Potential Gap

Position future work as lighter-weight cloud-edge privacy for practical LLM APIs, while benchmarking against crypto where feasible.

### How to Cite or Use

baseline / related work.

## Paper ID: P15 BumbleBee

### Citation

Wen-jie Lu et al., 2025, NDSS 2025, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

BumbleBee provides secure two-party inference for large Transformer models.

### Method

It uses secure two-party computation and optimized protocols for Transformer operations, scaling to large models.

### Key Results

The NDSS page states the contribution and setting. Exact performance numbers need PDF-level reading.

### Relevance to Our Topic

supporting work / strong security baseline.

### Novelty Risk

Medium. It is highly relevant as a privacy baseline but not explicitly cloud-edge LLM-SLM collaboration.

### Difference

- task: secure large Transformer inference.
- threat model: 2PC adversary model.
- privacy definition: cryptographic.
- model location: two parties.
- cloud/edge split: protocol split, not semantic/SLM split.
- input/output: private inference protocol.
- evaluation metric: runtime/communication.
- system assumption: both parties can run 2PC.

### Limitations

May have high computation/communication overhead and limited compatibility with commercial closed-box LLMs.

### Potential Gap

Use BumbleBee as high-privacy upper baseline and study when lighter cloud-edge mechanisms are preferable.

### How to Cite or Use

security baseline / related work.

## Paper ID: P19 Splitwise

### Citation

Pratyush Patel et al., 2024, ISCA 2024, CCF status: needs verification.

### Evidence Level

paper-page-level only; needs PDF-level reading.

### Problem

Splitwise optimizes generative LLM serving by splitting phases of inference across hardware resources.

### Method

It exploits the difference between prefill and decode phases to improve utilization and serving efficiency.

### Key Results

Microsoft Research page verifies publication and topic. Exact performance numbers need PDF-level reading.

### Relevance to Our Topic

evaluation reference / system baseline.

### Novelty Risk

Low. It is not privacy-focused, but it is important for system evaluation.

### Difference

- task: serving efficiency.
- threat model: none/privacy not central.
- privacy definition: none.
- model location: distributed serving resources.
- cloud/edge split: phase split, not privacy split.
- input/output: LLM serving requests.
- evaluation metric: throughput/latency/resource utilization.
- system assumption: controllable serving infrastructure.

### Limitations

Does not solve privacy-preserving inference.

### Potential Gap

Future work should report latency/throughput using Splitwise-style system metrics, not only privacy/quality.

### How to Cite or Use

system baseline / evaluation reference.

## Cross-Paper Notes

- Most direct competitors: PRISM, PrivacyRestore, Split-and-Denoise, CipherGPT.
- Strong possible competitors: Floe, InferDPT, DP-Fusion.
- Best motivation papers: PrivacyRestore, Casper, LLM-PBE, survey papers.
- Best baselines: Split-and-Denoise, InferDPT, DP-Fusion, CipherGPT, Iron, BOLT, BumbleBee.
- Best method inspirations: Token-Level Privacy, TextObfuscator, CusText, PRISM.
- Major gaps: practical black-box cloud API deployment, implicit privacy detection, adaptive route selection, formal privacy for cloud-edge collaboration, cost/latency/energy-aware evaluation.

## Research Search State Update

- Current Round: Round 4
- Completed: 15 core paper analyses
- Next Round: Round 5 Research Landscape Synthesis
- Candidate Papers So Far: 23
- Core Papers Selected: 15
- Possible Direct Competitors Found: 7
- Verification Issues: CCF ranks, formal publication versions, and all paper-page-only analyses require PDF-level verification before citation details or numeric claims
- Waiting for User Confirmation: skipped by explicit user instruction to execute all rounds

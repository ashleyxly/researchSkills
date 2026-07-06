---
name: mlops-suite
description: "Complete suite for MLOps: training, inference, evaluation, deployment, and more."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [mlops, training, inference, evaluation, deployment, llms, ai]
    related_skills: [hermes-agent, research-paper-writing]
---

# MLOps Suite

Complete suite for MLOps: training, inference, evaluation, deployment, and more.

## Skills Overview

| Skill | Purpose |
|-------|---------|
| audiocraft-audio-generation | AudioCraft: MusicGen text-to-music, AudioGen text-to-sound |
| dspy | DSPy: declarative LM programs, auto-optimize prompts, RAG |
| dual-gpu-idle-monitor-scheduler | Use when running deep learning tasks that require two completely idle NVIDIA GPUs |
| evaluating-llms-harness | lm-eval-harness: benchmark LLMs (MMLU, GSM8K, etc.) |
| huggingface-hub | HuggingFace hf CLI: search/download/upload models, datasets |
| llama-cpp | llama.cpp local GGUF inference + HF Hub model discovery |
| obliteratus | OBLITERATUS: abliterate LLM refusals (diff-in-means) |
| segment-anything-model | SAM: zero-shot image segmentation via points, boxes, masks |
| serving-llms-vllm | vLLM: high-throughput LLM serving, OpenAI API, quantization |
| weights-and-biases | W&B: log ML experiments, sweeps, model registry, dashboards |

## Audio Generation (audiocraft-audio-generation)

### When to Use

- Text-to-music (MusicGen)
- Text-to-sound (AudioGen)

### Tools

- AudioCraft library
- MusicGen model
- AudioGen model

## Declarative LM Programs (dspy)

### When to Use

- Declarative LM programs
- Auto-optimize prompts
- RAG (Retrieval-Augmented Generation)

### Key Concepts

- Signatures: define input/output types
- Modules: reusable components
- Optimizers: auto-optimize prompts

## Dual-GPU Idle Monitor (dual-gpu-idle-monitor-scheduler)

### When to Use

- Running deep learning tasks that require two completely idle NVIDIA GPUs

### Core Features

- Strictly checks GPU process occupancy
- Automatically configures dual-GPU environment
- Monitors execution
- Reports key metrics

## LLM Evaluation (evaluating-llms-harness)

### When to Use

- Benchmark LLMs
- Test on datasets like MMLU, GSM8K, etc.

### Tool

- lm-eval-harness

## HuggingFace Hub (huggingface-hub)

### When to Use

- Search models/datasets
- Download models/datasets
- Upload models/datasets

### Tool

- HuggingFace hf CLI

## Llama.cpp Inference (llama-cpp)

### When to Use

- Local GGUF inference
- HF Hub model discovery

### Key Features

- Runs on CPU/GPU
- Supports GGUF models
- Fast inference

## Ablierate LLM Refusals (obliteratus)

### When to Use

- Ablierate LLM refusals (diff-in-means)

### Approach

- Uses difference in means to find refusal directions
- Removes refusal directions from model activations

## SAM (segment-anything-model)

### When to Use

- Zero-shot image segmentation
- Via points, boxes, masks

### Model

- Segment Anything Model (SAM)

## vLLM Serving (serving-llms-vllm)

### When to Use

- High-throughput LLM serving
- OpenAI API compatible
- Quantization support

### Key Features

- PagedAttention
- Continuous batching
- High throughput

## Weights & Biases (weights-and-biases)

### When to Use

- Log ML experiments
- Sweeps (hyperparameter tuning)
- Model registry
- Dashboards

## Key Notes

- Use individual skills for deep dives into specific tasks
- Follow best practices for each tool
- Always test before deploying
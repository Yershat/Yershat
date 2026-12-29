## Yershat Kuanysh

I build **recommender systems**: sequential recommenders, retrieval models, and transformer recommenders that train faster on less GPU memory. Background in economics and statistics (Simon Fraser University).

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Yershat%20Kuanysh-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/yershat-kuanysh-147043173/)
[![Email](https://img.shields.io/badge/Email-yershat.kuanysh%40gmail.com-EA4335?logo=gmail&logoColor=white)](mailto:yershat.kuanysh@gmail.com)

**Focus:** sequential recommendation (SASRec, HSTU), two-tower retrieval, efficient attention (jagged tensors, variable-length Flash Attention), PyTorch performance on GPUs, offline evaluation.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![Triton](https://img.shields.io/badge/Triton-4B32C3)
![CUDA](https://img.shields.io/badge/CUDA-76B900?logo=nvidia&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![RePlay](https://img.shields.io/badge/RePlay-recsys-555555)
![Recommenders](https://img.shields.io/badge/Microsoft%20Recommenders-recsys-555555)

### Featured work

**[jagged_sasrec](https://github.com/Yershat/jagged_sasrec)**: memory-efficient SASRec on jagged tensors with variable-length Flash Attention. Padding is never computed: on an H200, training is 1.5–2.9x faster than RePlay's SASRec with 2–18x less training memory and the same quality.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/jagged_sasrec_benchmark_dark.svg">
  <img alt="Training step time and peak memory vs sequence length on an H200: at length 3200 jagged_sasrec takes 20.6 ms and 639 MB per step, RePlay SASRec 575 ms and 38.6 GB, RePlay with bucketing 270 ms and 15 GB." src="assets/jagged_sasrec_benchmark_light.svg" width="100%">
</picture>

**[Two-Tower retrieval model in Microsoft Recommenders](https://github.com/recommenders-team/recommenders/pull/2484)** (merged): a dual-encoder retrieval model in pure PyTorch with in-batch sampled softmax and logQ sampling-bias correction, plus data loading, top-k retrieval, a MovieLens quick-start notebook and tests.

**[Padding-free SASRec encoder for RePlay](https://github.com/sb-ai-lab/RePlay/compare/main...Yershat:RePlay:feature/jagged_sasrec_encoder)** (proposed upstream): an opt-in drop-in `JaggedSasRecTransformerLayer` for RePlay's SASRec, with the same weights and interface, and a fix for `LengthBucketedQueryEncoder` under mixed precision.

### Open-source contributions

<!-- CONTRIBUTIONS:START -->
| status | repository | pull request | date |
|---|---|---|---|
| 🟡 open | [sb-ai-lab/RePlay](https://github.com/sb-ai-lab/RePlay) | [Feature/jagged sasrec encoder](https://github.com/sb-ai-lab/RePlay/pull/107) | 2026-12-28 |
| ✅ merged | [recommenders-team/recommenders](https://github.com/recommenders-team/recommenders) | [Add Yershat Kuanysh to AUTHORS.md](https://github.com/recommenders-team/recommenders/pull/2511) | 2026-12-22 |
| ✅ merged | [recommenders-team/recommenders](https://github.com/recommenders-team/recommenders) | [Add Two-Tower (dual-encoder) retrieval model](https://github.com/recommenders-team/recommenders/pull/2484) | 2026-12-21 |
<!-- CONTRIBUTIONS:END -->

<sub>Updated daily by a GitHub Action from my pull requests to other repositories.</sub>

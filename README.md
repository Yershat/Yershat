## Yershat Kuanysh

I build **recommender systems**: sequential recommenders, retrieval models, and transformer recommenders that train faster on less GPU memory. Background in economics and statistics (Simon Fraser University).

**Focus:** sequential recommendation (SASRec, HSTU), two-tower retrieval, efficient attention (jagged tensors, variable-length Flash Attention), PyTorch performance on GPUs, offline evaluation.

**Stack:** Python, PyTorch, Triton, pandas / NumPy, RePlay, Microsoft Recommenders.

### Featured work

- **[jagged_sasrec](https://github.com/Yershat/jagged_sasrec)**: memory-efficient SASRec on jagged tensors with variable-length Flash Attention. Padding is never computed, so on an H200 training is 1.5–2.9x faster than RePlay's SASRec with 2–18x less training memory and the same quality, and a training step at length 3200 takes 21 ms and 0.6 GB where the padded model needs 575 ms and 39 GB.
- **[Two-Tower retrieval model in Microsoft Recommenders](https://github.com/recommenders-team/recommenders/pull/2484)** (merged): a dual-encoder retrieval model in pure PyTorch with in-batch sampled softmax and logQ sampling-bias correction, plus data loading, top-k retrieval, a MovieLens quick-start notebook and tests.
- **[Padding-free SASRec encoder for RePlay](https://github.com/sb-ai-lab/RePlay/compare/main...Yershat:RePlay:feature/jagged_sasrec_encoder)** (proposed upstream): an opt-in drop-in `JaggedSasRecTransformerLayer` for RePlay's SASRec, with the same weights and interface, and a fix for `LengthBucketedQueryEncoder` under mixed precision.

### Contact

[LinkedIn](https://www.linkedin.com/in/yershat-kuanysh-147043173/) · yershat.kuanysh@gmail.com

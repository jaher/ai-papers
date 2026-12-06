# Llm Memory Systems

Papers on llm memory systems.

| Paper | Importance | arXiv | Authors | Published | Added | Summary |
|---|---|---|---|---|---|---|
| MemoryTax: The Bitter Lesson of Agent Memory | ★★★☆☆ | [2610.29823](https://arxiv.org/abs/2610.29823) | Zedong Peng | 2026-10-21 | 2026-12-06 | A cost-accuracy study of agent memory: designed memory (Mem0, Zep) only beats raw full context for weak models, and a stronger reader cannot recover what a weaker writer left out; with Claude Opus 5.5, the Pi coding agent tops the frontier at 99% for less than half the cost of full context. |
| RedMem-Store: Characterizing and Optimizing Storage Engine for LLM User Memory at Production Scale | ★★★☆☆ | [2611.35522]https://arxiv.org/abs/2611.35522) | Bing Tian et al. | 2026-11-26 | 2026-11-30 | Production storage engine for per-user LLM memory at RedNote (400M users): virtual collections over shared storage, P99 ~1 ms, P50 up to 25.8x lower than Qdrant, >90% hardware-cost reduction. |
| MLP Cache: A Post-Hoc Memory-Compute Trade-off for Transformer Inference | ★★★☆☆ | [2612.02874]https://arxiv.org/abs/2612.02874) | Huzheng Yang et al. | 2026-12-01 | 2026-12-03 | Post-hoc cache of compact local predictors for frozen MLP layers; 1.20-1.38x batch-1 decode speedup on Apple M5 Pro by skipping layer weight reads on hits. |
| Layer-first Prefix KV Cache Loading for Low-latency Inference on Huawei CloudMatrix | ★★★☆☆ | [2612.05370]https://arxiv.org/abs/2612.05370) | Ruozhuo Gan et al. | 2026-12-03 | 2026-12-04 | Layer-first KV layout plus fine-grained AIV load/store on Huawei CloudMatrix cuts P50 warm-start TTFT 11.4% vs bulk SDMA for Qwen3-32B with a 6,912-token prefix. |

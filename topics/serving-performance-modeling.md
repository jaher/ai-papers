# Serving Performance Modeling

Papers on serving performance modeling.

| Paper | Importance | arXiv | Authors | Published | Added | Summary |
|---|---|---|---|---|---|---|
| SnowballCost: A Systematic Measurement of the Impact of Ultra-Long Responses on Large Language Model Inference Services | ★★★☆☆ | [2611.37527]https://arxiv.org/abs/2611.37527) | Xijia Feng et al. | 2026-11-27 | 2026-11-30 | Measures ultra-long-response cost across vLLM/SGLang up to 1M tokens: super-linear inference-time growth even on optimized engines, with a cost model and the lengths where linear estimates fail. |
| ServeCast: Predicting LLM Serving Throughput and Latency Across Models from Microbenchmarks | ★★★☆☆ | [2611.37708]https://arxiv.org/abs/2611.37708) | Emilio Incerto et al. | 2026-11-27 | 2026-11-30 | Serving throughput/latency model calibrated by 3 microbenchmark coefficients; MAPE 6.4% throughput / 11.9% TTFT / 7.5% TPOT vs Vidur 8.9% / 25.0% / 8.6%, transfers across models without re-profiling. |
| AdaptShift: Reducing GPU Energy in LLM Serving under Changing Loads and Variable Clock Transition Delays | ★★★☆☆ | [2611.41045]https://arxiv.org/abs/2611.41045) | Yunfan Cui et al. | 2026-11-30 | 2026-12-01 | Iteration-level GPU frequency controller in SGLang that picks energy-efficient operating points under latency SLOs, accounting for clock-transition delay; up to 40.2% GPU energy saved and 1.67x tokens per joule vs NVIDIA default frequency management. |

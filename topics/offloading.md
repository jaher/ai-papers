# Offloading

Papers on offloading.

| Paper | Importance | arXiv | Authors | Published | Added | Summary |
|---|---|---|---|---|---|---|
| Activation-Aware Balancing of Fused CPU and GPU Expert Execution for Offline MoE Inference | ★★★☆☆ | [2611.40668]https://arxiv.org/abs/2611.40668) | Borui Xu et al. | 2026-11-30 | 2026-12-01 | HeteroMoE schedules each MoE call's CPU-GPU expert partition from its live activation pattern with a roofline cost model; 1.45-4.40x end-to-end throughput over the strongest baseline on DeepSeek-R1 and 1.51-3.70x on Kimi-K2 (H100), 1.16-3.86x on an A6000 box. |
| PACER: Accelerating Mixture-of-Experts LLM Inference on High Bandwidth Flash Memory via Resource-Aware Expert Prefetching and Caching | ★★★☆☆ | [2612.02987]https://arxiv.org/abs/2612.02987) | Geraldo F. Oliveira et al. | 2026-12-02 | 2026-12-03 | Resource-aware expert prefetching and caching for MoE inference on high-bandwidth flash, using only idle HBM bandwidth and KV-free HBM capacity. |
| Is High-Bandwidth Flash Cost-Effective? A Cross-Layer Analysis of When and Where It Pays Off in LLM Serving | ★★★☆☆ | [2612.03685]https://arxiv.org/abs/2612.03685) | Taixin Li et al. | 2026-12-02 | 2026-12-03 | HBFCostSim cross-layer cost model (native vLLM scheduling, behavioral flash model, ~2% error vs GPU measurements) for when high-bandwidth flash actually pays off in serving. |
| XPool: A Zero-Redundancy, Near-Zero-Overhead Multi-Tier KV Pool for Sparse-Attention LLM Serving | ★★★☆☆ | [2612.05921]https://arxiv.org/abs/2612.05921) | Donghua Jiang et al. | 2026-12-03 | 2026-12-04 | Zero-redundancy multi-tier KV pool (GPU-as-Capacity) for PD-disaggregated sparse-attention serving; up to 3.44x decode batch size and 62.6% higher throughput on an 8-GPU node. |
| MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving | ★★★☆☆ | [2612.09588]https://arxiv.org/abs/2612.09588) | Weiqi Xu et al. | 2026-12-06 | 2026-12-08 | Model-storage co-design offloading KV to SSDs for MiniMax-M4 sparse attention; HBM-level throughput, 1.5-1.8x Janus output throughput. |

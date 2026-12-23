<!-- slice:header -->
# Model Compression — part 7 of 7

[← Index](../model-compression.md) · [← Part 006](part-006.md)

<!-- /slice:header -->
<!-- slice:table-header -->
| Paper | Importance | arXiv | Authors | Published | Added | Summary |
|---|---|---|---|---|---|---|
| Folding Language Models into Themselves | ★★☆☆☆ | [2611.18113](https://arxiv.org/abs/2611.18113) | Ziyang Zhang et al. | 2026-11-13 | 2026-11-16 | Concertina folds every group of N adjacent teacher layers into one shared block executed N times, with a per-token-gated low-rank correction per loop step and a balanced distillation recipe; a 2.27B student from Qwen3-4B (22B distillation tokens) retains ~90% of the teacher on commonsense/math reasoning and 84% average across eight benchmarks. |
| Reasoning Again with a Quarter of the Experts: Retry First, Then Train | ★★☆☆☆ | [2611.20419](https://arxiv.org/abs/2611.20419) | Anik Jha | 2026-11-16 | 2026-11-17 | Pruning 75% of routed experts from a 122B reasoning MoE fits it in 12 GiB but causes verbatim reasoning loops on 44/120 LiveCodeBench dev problems; stop-and-redraw plus rank-8 per-layer adapter corrections recover much of the loss without touching kept experts' bytes. |
| GEAR^2: Pruned Experts Live On through Gated Reuse of Activated Experts and a Missing-Mass Residual | ★★☆☆☆ | [2611.20616](https://arxiv.org/abs/2611.20616) | Linliang Chen et al. | 2026-11-16 | 2026-11-17 | Training-free MoE expert-pruning recovery: pruned experts' function reconstructed from scaled outputs of activated experts plus an ultra-lightweight residual; up to +4pp over training-free baselines at 25-50% pruning on five MoE LLMs (16B-106B). |
| KVUse: Reusable-KV User Memory for Efficient LLM Recommenders | ★★☆☆☆ | [2611.21920](https://arxiv.org/abs/2611.21920) | Xin Guo et al. | 2026-11-16 | 2026-12-01 | Memory-augmented recommenders built on large language models (LLMs) maintain a natural-language profile of each user. Cited from the A Survey on Long-Term Memory Security (2604.16548) reference crawl. |
| PCC: Pivotal Channel Compensation for Layer Pruning of Large Language Models | ★★☆☆☆ | [2611.30183]https://arxiv.org/abs/2611.30183) | Xiangqian Wang et al. | 2026-11-23 | 2026-11-28 | Post-pruning compensation for layer-pruned LLMs via learnable linear transforms on a few pivotal channels; consistent gains across LLMs with a new channel-wise efficiency metric. |
| Remove, Compensate, Fold or Factorize? Benchmarking FFN Neuron Pruning in LLMs | ★★☆☆☆ | [2612.05711]https://arxiv.org/abs/2612.05711) | Jose I. Mestre et al. | 2026-12-03 | 2026-12-04 | Benchmarks 28 FFN neuron-pruning methods on six models; least-squares refit of kept neurons halves mean zero-shot spread, and width pruning cuts batch-1 latency only with CUDA graphs. |
| KANRoute: Learned Adaptive Expert Routing for Energy-Efficient Mixture-of-Experts Language Models | ★★☆☆☆ | [2612.06719]https://arxiv.org/abs/2612.06719) | Walaa Amer et al. | 2026-12-04 | 2026-12-07 | A small KAN layer retrofitted onto a frozen MoE router learns top-p early stopping per token; 6.15 of 8 experts/token on Qwen3-30B-A3B at +5% perplexity, up to 32% decoding energy saved on A100 and 12-23% on Jetson AGX Orin. |
| R-OPSD: Realizable On-Policy Self-Distillation for Diffusion Models | ★★☆☆☆ | [2612.09044](https://arxiv.org/abs/2612.09044) | Cheng Wan et al. | 2026-12-05 | 2026-12-15 | Reward fine-tuning of text-to-image models is judged by the reward it optimizes, yet a rising trained reward cannot tell a better image from one that the reward model overrates. Cited from the Code as Pixels (2612.17346) reference crawl. |
| Prefill Does Not Need the Full FFN | ★★☆☆☆ | [2612.10178]https://arxiv.org/abs/2612.10178) | Zhiyuan Wang et al. | 2026-12-07 | 2026-12-08 | Prefill needs only 50-62.5% of FFN capacity (full FFN kept in decode); how the retained capacity is allocated across layers matters. |
| Watch Your Norms: On Test-Time Expert Reduction in Multilingual MoEs | ★★☆☆☆ | [2612.13386]https://arxiv.org/abs/2612.13386) | Benedikt Ebing et al. | 2026-12-08 | 2026-12-09 | Test-time top-k expert reduction collapses low-resource languages via renormalization norm overshoot; training-free rescaling corrections substantially improve retention across 100 languages. |
| Dynamic Memory Compression: Retrofitting LLMs for Accelerated Inference | ★★☆☆☆ | [2403.09636](https://arxiv.org/abs/2403.09636) | Piotr Nawrot et al. | 2024-03-14 | 2026-10-21 | Transformers have emerged as the backbone of large language models (LLMs). However, generation remains inefficient due to the need to store in memory a cache of key-value representations for past tokens, whose size scales linearly with the input sequence |

<!-- slice:footer -->

[← Index](../model-compression.md) · [← Part 006](part-006.md)
<!-- /slice:footer -->

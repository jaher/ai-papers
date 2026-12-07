# Agent Serving

Papers on agent serving.

| Paper | Importance | arXiv | Authors | Published | Added | Summary |
|---|---|---|---|---|---|---|
| AgentBaton: Efficient Model Collaboration in Agentic Tasks | ★★★☆☆ | [2610.35959](https://arxiv.org/abs/2610.35959) | Junlong Li et al. | 2026-10-25 | 2026-12-06 | Capable-to-efficient model handoffs inside a single long-horizon agentic task: a lightweight detector learns when to hand off from capable to efficient models, cutting API costs by 65.9% on average while largely preserving accuracy. |
| JS²: Joint Scheduling and Speculative Decoding for Efficient Agentic LLM Inference | ★★★☆☆ | [2611.38629]https://arxiv.org/abs/2611.38629) | Zijian Wen et al. | 2026-11-28 | 2026-12-01 | Bottleneck-aware agent serving on vLLM/SGLang that jointly optimizes remaining-step-aware scheduling with load-adaptive speculative decoding (iteration-level SD on/off via separate CUDA graphs); up to 2.10x faster average job completion time over the best baselines. |
| Three Types of Cost-Aware LLM Routing | ★★★☆☆ | [2612.07500]https://arxiv.org/abs/2612.07500) | Guannan Lai et al. | 2026-12-04 | 2026-12-07 | Taxonomy + unified evaluation framework for cost-aware model routing: marginal-cost, individual-cost and aggregate-cost routing, with equivalence conditions and error analysis across eight methods on financial cost and energy. |
| Presage: Server-Aware Configuration and Predictive Scheduling for LLM Agent Serving | ★★☆☆☆ | [2611.36851]https://arxiv.org/abs/2611.36851) | Botao Zhu et al. | 2026-11-27 | 2026-11-30 | Graph-based quality predictor + server-aware latency estimator for agent-workflow config selection and stage scheduling; 10.4-97.1% lower end-to-end latency with quality gains (wide ranges). |
| When, Which, and What to Fork: The Launch-Policy Design Space for LLM Agents | ★★☆☆☆ | [2611.35172]https://arxiv.org/abs/2611.35172) | Zirui Wang et al. | 2026-11-25 | 2026-12-02 | Client-side launch policy for agent fleets: leaders first, milestones published as checkpoints, followers fork from them; -20%/-37% batch completion and 1.36x/1.7x solves per lane-hour on SWE-bench Verified, unmodified engine. |

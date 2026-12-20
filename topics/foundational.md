# Foundational & Frequently-Cited Works

Foundational papers the inference literature builds on: transformer architecture, the efficient-attention lineage, and surveys. Pre-training and post-training papers live in their own topics.

This topic is sliced into 90 parts so GitHub can render it (69,333 papers total). Parts are in reading order; add new rows to the part holding the target section, then run `python3 tools/slice_topics.py` to re-balance.

## Contents

| The End of a Myth: Distributed Transaction Can Scale | ★★☆☆☆ | [1607.00655](https://arxiv.org/abs/1607.00655) | Erfan Zamanian et al. | 2016-07-03 | 2026-12-20 | The common wisdom is that distributed transactions do not scale. But what if distributed transactions could be made scalable using the next generation of networks and a redesign of distributed databases? Cited from the Effectively Prefetching Remote Memory with Leap (1911.09829) reference crawl. |
| BigDL: A Distributed Deep Learning Framework for Big Data | ★★☆☆☆ | [1804.05839](https://arxiv.org/abs/1804.05839) | J. Dai et al. | 2018-04-16 | 2026-12-20 | ThispaperpresentsBigDL (adistributeddeeplearning framework for Apache Spark), which has been used by a variety of users in the industry for building deep learning applications on production big data platforms. It allows deep learning applications to run on the Apache Hadoop/Spark cluster so as to directly process the production data, and as a part of the end-to-end data analysis pipeline for deployment and management Cited from the Exoshuffle: An Extensible Shuffle Architecture (2203.05072) reference crawl. |
| Ludwig: a type-based declarative deep learning toolbox | ★★☆☆☆ | [1909.07930](https://arxiv.org/abs/1909.07930) | Piero Molino et al. | 2019-09-17 | 2026-12-20 | In this work we present Ludwig, a flexible, extensible and easy to use toolbox which allows users to train deep learning models and use them for obtaining predictions without writing code. Ludwig implements a novel approach to deep learning model building based on two main abstractions: data types and declarative configuration files. Cited from the Exoshuffle: An Extensible Shuffle Architecture (2203.05072) reference crawl. |
| Random Reshuffling: Simple Analysis with Vast Improvements | ★★☆☆☆ | [2006.05988](https://arxiv.org/abs/2006.05988) | Konstantin Mishchenko et al. | 2020-06-10 | 2026-12-20 | Random Reshuffling (RR) is an algorithm for minimizing finite-sum functions that utilizes iterative gradient descent steps in conjunction with data reshuffling. Often contrasted with its sibling Stochastic Gradient Descent (SGD), RR is usually faster in practice and enjoys significant popularity in convex and non-convex optimization. Cited from the Exoshuffle: An Extensible Shuffle Architecture (2203.05072) reference crawl. |
| Exoshuffle: An Extensible Shuffle Architecture | ★★☆☆☆ | [2203.05072](https://arxiv.org/abs/2203.05072) | Frank Sifei Luan et al. | 2022-03-09 | 2026-12-20 | Shuffle is one of the most expensive communication primitives in distributed data processing and is difficult to scale. Prior work addresses the scalability challenges of shuffle by building monolithic shuffle systems. Cited from the The Dawn of Disaggregation and the Coherence Conundrum: A Call for Federated Coherence (2504.16324) reference crawl. |
| Exoshuffle-CloudSort | ★★☆☆☆ | [2301.03734](https://arxiv.org/abs/2301.03734) | Frank Sifei Luan et al. | 2023-01-10 | 2026-12-20 | We present Exoshuffle-CloudSort, a sorting application running on top of Ray using the Exoshuffle architecture. Exoshuffle-CloudSort runs on Amazon EC2, with input and output data stored on Amazon S3. Cited from the Exoshuffle: An Extensible Shuffle Architecture (2203.05072) reference crawl. |
| Part | Papers | Contents |
|---|---:|---|
| [Part 001](foundational/part-001.md) | 791 | from “On Computable Numbers, with an Application to the Entscheidungsproblem…” |
| [Part 002](foundational/part-002.md) | 756 | from “A Generative Approach for Wikipedia-Scale Visual Entity Recognition…” |
| [Part 003](foundational/part-003.md) | 756 | from “A Dataset for Movie Description…” |
| [Part 004](foundational/part-004.md) | 738 | from “Classification Driven Dynamic Image Enhancement…” |
| [Part 005](foundational/part-005.md) | 751 | from “LanczosNet: Multi-Scale Deep Graph Convolutional Networks…” |
| [Part 006](foundational/part-006.md) | 754 | from “Learning Neural Causal Models from Unknown Interventions…” |
| [Part 007](foundational/part-007.md) | 750 | from “MMA Regularization: Decorrelating Weights of Neural Networks by Maximizing the M…” |
| [Part 008](foundational/part-008.md) | 767 | from “Open Problems in Cooperative AI…” |
| [Part 009](foundational/part-009.md) | 764 | from “Understanding and Evaluating Racial Biases in Image Captioning…” |
| [Part 010](foundational/part-010.md) | 757 | from “CommonsenseQA 2.0: Exposing the Limits of AI through Gamification…” |
| [Part 011](foundational/part-011.md) | 758 | from “Detecting and Recovering Sequential DeepFake Manipulation…” |
| [Part 012](foundational/part-012.md) | 744 | from “The OpenCDA Open-source Ecosystem for Cooperative Driving Automation Research…” |
| [Part 013](foundational/part-013.md) | 718 | from “Do Not Train It: A Linear Neural Architecture Search of Graph Neural Networks…” |
| [Part 014](foundational/part-014.md) | 682 | from “Tuning Multi-mode Token-level Prompt Alignment across Modalities…” |
| [Part 015](foundational/part-015.md) | 703 | from “Appearance-Based Refinement for Object-Centric Motion Segmentation…” |
| [Part 016](foundational/part-016.md) | 687 | from “Yell At Your Robot: Improving On-the-Fly from Language Corrections…” |
| [Part 017](foundational/part-017.md) | 696 | from “A Probabilistic Framework for LLM Hallucination Detection via Belief Tree Propag…” |
| [Part 018](foundational/part-018.md) | 690 | from “Fine-Tuning Image-Conditional Diffusion Models is Easier than You Think…” |
| [Part 019](foundational/part-019.md) | 709 | from “TinyThinker: Distilling Reasoning through Coarse-to-Fine Knowledge Internalizati…” |
| [Part 020](foundational/part-020.md) | 697 | from “Does Your Vision-Language Model Get Lost in the Long Video Sampling Dilemma?…” |
| [Part 021](foundational/part-021.md) | 694 | from “PuzzleWorld: A Benchmark for Multimodal, Open-Ended Reasoning in Puzzlehunts…” |
| [Part 022](foundational/part-022.md) | 714 | from “NExT-OMNI: Towards Any-to-Any Omnimodal Foundation Models with Discrete Flow Mat…” |
| [Part 023](foundational/part-023.md) | 748 | from “RefAlign: Representation Alignment for Reference-to-Video Generation…” |
| [Part 024](foundational/part-024.md) | 798 | from “Expressiveness and Closure Properties for Quantitative Languages…” |
| [Part 025](foundational/part-025.md) | 786 | from “Answering n^2+o(1) Counting Queries with Differential Privacy is Hard…” |
| [Part 026](foundational/part-026.md) | 806 | from “Differential Privacy: An Economic Method for Choosing Epsilon…” |
| [Part 027](foundational/part-027.md) | 795 | from “Efficient piecewise training of deep structured models for semantic segmentation…” |
| [Part 028](foundational/part-028.md) | 806 | from “Integral Concurrent Learning: Adaptive Control with Parameter Convergence withou…” |
| [Part 029](foundational/part-029.md) | 806 | from “Question Relevance in VQA: Identifying Non-Visual And False-Premise Questions…” |
| [Part 030](foundational/part-030.md) | 807 | from “Modeling Relationships in Referential Expressions with Compositional Modular Net…” |
| [Part 031](foundational/part-031.md) | 810 | from “Deep Multimodal Representation Learning from Temporal Data…” |
| [Part 032](foundational/part-032.md) | 796 | from “Accelerating Approximate Bayesian Computation with Quantile Regression: Applicat…” |
| [Part 033](foundational/part-033.md) | 808 | from “A New Proof Rule for Almost-Sure Termination…” |
| [Part 034](foundational/part-034.md) | 798 | from “Crepe: A Convolutional Representation for Pitch Estimation…” |
| [Part 035](foundational/part-035.md) | 796 | from “Learning to Sketch with Shortcut Cycle Consistency…” |
| [Part 036](foundational/part-036.md) | 797 | from “Relu Deep Neural Networks and Linear Finite Elements…” |
| [Part 037](foundational/part-037.md) | 805 | from “CODIT: Code Editing with Tree-Based Neural Models…” |
| [Part 038](foundational/part-038.md) | 798 | from “BiHMP-GAN: Bidirectional 3D Human Motion Prediction GAN…” |
| [Part 039](foundational/part-039.md) | 802 | from “Generative Adversarial Nets for Robust Scatter Estimation: A Proper Scoring Rule…” |
| [Part 040](foundational/part-040.md) | 807 | from “3D BAT: A Semi-Automatic, Web-based 3D Annotation Toolbox for Full-Surround, Mul…” |
| [Part 041](foundational/part-041.md) | 805 | from “Deep Set Prediction Networks…” |
| [Part 042](foundational/part-042.md) | 797 | from “Machine learning algorithms to infer trait-matching and predict species interact…” |
| [Part 043](foundational/part-043.md) | 799 | from “Twelve Years of Galaxy Zoo…” |
| [Part 044](foundational/part-044.md) | 793 | from “PEGASUS: Pre-training with Extracted Gap-sentences for Abstractive Summarization…” |
| [Part 045](foundational/part-045.md) | 797 | from “Boosting the Performance of Plug-and-Play Priors via Denoiser Scaling…” |
| [Part 046](foundational/part-046.md) | 795 | from “Understanding the Difficulty of Training Transformers…” |
| [Part 047](foundational/part-047.md) | 789 | from “FP-Stereo: Hardware-Efficient Stereo Vision for Embedded Applications…” |
| [Part 048](foundational/part-048.md) | 799 | from “Explicit Regularisation in Gaussian Noise Injections…” |
| [Part 049](foundational/part-049.md) | 793 | from “Neural Rough Differential Equations for Long Time Series…” |
| [Part 050](foundational/part-050.md) | 793 | from “A Helmholtz equation solver using unsupervised learning: Application to transcra…” |
| [Part 051](foundational/part-051.md) | 789 | from “CascadeBERT: Accelerating Inference of Pre-trained Language Models via Calibrate…” |
| [Part 052](foundational/part-052.md) | 794 | from “Self-Tuning for Data-Efficient Deep Learning…” |
| [Part 053](foundational/part-053.md) | 791 | from “RaidaR: A Rich Annotated Image Dataset of Rainy Street Scenes…” |
| [Part 054](foundational/part-054.md) | 795 | from “Maintaining Common Ground in Dynamic Environments…” |
| [Part 055](foundational/part-055.md) | 795 | from “Plot2Spectra: an Automatic Spectra Extraction Tool…” |
| [Part 056](foundational/part-056.md) | 791 | from “EmoWOZ: A Large-Scale Corpus and Labelling Scheme for Emotion Recognition in Tas…” |
| [Part 057](foundational/part-057.md) | 793 | from “Learning to Jump from Pixels…” |
| [Part 058](foundational/part-058.md) | 791 | from “Nonlocal Kernel Network (NKN): a Stable and Resolution-Independent Deep Neural N…” |
| [Part 059](foundational/part-059.md) | 788 | from “Zoom In and Out: A Mixed-scale Triplet Network for Camouflaged Object Detection…” |
| [Part 060](foundational/part-060.md) | 790 | from “A9-Dataset: Multi-Sensor Infrastructure-Based Dataset for Mobility Research…” |
| [Part 061](foundational/part-061.md) | 791 | from “Structured Neural-PI Control for Networked Systems: Stability and Steady-State O…” |
| [Part 062](foundational/part-062.md) | 792 | from “Few-shot Object Counting and Detection…” |
| [Part 063](foundational/part-063.md) | 794 | from “MultiScale MeshGraphNets…” |
| [Part 064](foundational/part-064.md) | 803 | from “Denoising diffusion models for out-of-distribution detection…” |
| [Part 065](foundational/part-065.md) | 796 | from “Learning to Memorize Entailment and Discourse Relations for Persona-Consistent D…” |
| [Part 066](foundational/part-066.md) | 793 | from “Hierarchical Graph Neural Networks for Particle Track Reconstruction…” |
| [Part 067](foundational/part-067.md) | 791 | from “Replicability and stability in learning…” |
| [Part 068](foundational/part-068.md) | 786 | from “Equivariant Multi-Modality Image Fusion…” |
| [Part 069](foundational/part-069.md) | 782 | from “Genomic Interpreter: A Hierarchical Genomic Deep Neural Network with 1D Shifted …” |
| [Part 070](foundational/part-070.md) | 788 | from “SuperInpaint: Learning Detail-Enhanced Attentional Implicit Representation for S…” |
| [Part 071](foundational/part-071.md) | 783 | from “Towards Artificial General Intelligence (AGI) in the Internet of Things (IoT): O…” |
| [Part 072](foundational/part-072.md) | 784 | from “Learning Comprehensive Representations with Richer Self for Text-to-Image Person…” |
| [Part 073](foundational/part-073.md) | 789 | from “VSCode: General Visual Salient and Camouflaged Object Detection with 2D Prompt L…” |
| [Part 074](foundational/part-074.md) | 776 | from “Q-Refine: A Perceptual Quality Refiner for AI-Generated Image…” |
| [Part 075](foundational/part-075.md) | 782 | from “Random features and polynomial rules…” |
| [Part 076](foundational/part-076.md) | 783 | from “VFusion3D: Learning Scalable 3D Generative Models from Video Diffusion Models…” |
| [Part 077](foundational/part-077.md) | 770 | from “GeoDiffuser: Geometry-Based Image Editing with Diffusion Models…” |
| [Part 078](foundational/part-078.md) | 783 | from “Scaling White-Box Transformers for Vision…” |
| [Part 079](foundational/part-079.md) | 780 | from “RoarGraph: A Projected Bipartite Graph for Efficient Cross-Modal Approximate Nea…” |
| [Part 080](foundational/part-080.md) | 775 | from “Frequency-aware Feature Fusion for Dense Image Prediction…” |
| [Part 081](foundational/part-081.md) | 779 | from “Stereotype or Personalization? User Identity Biases Chatbot Recommendations…” |
| [Part 082](foundational/part-082.md) | 782 | from “Limitations of Automatic Relevance Assessments with Large Language Models for Fa…” |
| [Part 083](foundational/part-083.md) | 765 | from “ReFocus: Visual Editing as a Chain of Thought for Structured Image Understanding…” |
| [Part 084](foundational/part-084.md) | 768 | from “Language Models Predict Empathy Gaps Between Social In-groups and Out-groups…” |
| [Part 085](foundational/part-085.md) | 761 | from “Benchmarking LLM-based Relevance Judgment Methods…” |
| [Part 086](foundational/part-086.md) | 767 | from “InterActHuman: Multi-Concept Human Animation with Layout-Aligned Audio Condition…” |
| [Part 087](foundational/part-087.md) | 766 | from “Good Vibrations? A Qualitative Study of Co-Creation, Communication, Flow, and Tr…” |
| [Part 088](foundational/part-088.md) | 764 | from “Emergent Outlier View Rejection in Visual Geometry Grounded Transformers…” |
| [Part 089](foundational/part-089.md) | 760 | from “Characterizing Delusional Spirals through Human-LLM Chat Logs…” |
| [Part 090](foundational/part-090.md) | 378 | from “SUPER ODOMETRY 2.0: Resilient Odometry via Hierarchical Adaptation…” |

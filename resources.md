# Resources Catalog

### Summary
This catalog contains papers, datasets, and code repositories gathered for researching the volume of standard knowledge in LLMs.

### Papers
| Title | Authors | Year | File | Key Info |
|-------|---------|------|------|----------|
| Physics of Language Models: Part 3.3 | Allen-Zhu & Li | 2024 | [2404.05405](papers/2404.05405_Physics_of_LM_Part3.3.pdf) | ~2 bits/param capacity |
| Scaling Laws for Fact Memorization | Lu et al. | 2024 | [2406.15720](papers/2406.15720_Scaling_Laws_Fact_Memorization.pdf) | Linear scaling with size |
| Towards Reliable Latent Knowledge Estimation | Wu et al. | 2024 | [2404.12957](papers/2404.12957_Latent_Knowledge_Estimation.pdf) | ZP-LKE estimator |
| Enabling LLM Knowledge Analysis | Hu et al. | 2024 | [2411.04920](papers/2411.04920_LLM_Knowledge_Analysis.pdf) | GPTKB materialization |

### Datasets
| Name | Source | Size | Task | Location | Notes |
|------|--------|------|------|----------|-------|
| ConceptNet | HF (conceptnet5) | 1000 samples (EN) | Common sense | [datasets/conceptnet/](datasets/conceptnet/en_samples_1000.json) | "Peanuts are legumes" |
| CounterFact | HF (NeelNanda) | 10 samples | Localization | [datasets/counterfact/](datasets/counterfact/samples.json) | Fact editing data |

### Code Repositories
| Name | URL | Purpose | Location | Notes |
|------|-----|---------|----------|-------|
| ZeroPrompt_LKE | [GitHub](https://github.com/QinyuanWu0710/ZeroPrompt_LKE) | Knowledge estimation | [code/ZeroPrompt_LKE](code/ZeroPrompt_LKE) | From paper 2404.12957 |
| hybrid-knowledge-editing | [GitHub](https://github.com/YuxuanMa1/hybrid-knowledge-editing) | ROME/MEMIT impl | [code/hybrid-knowledge-editing](code/hybrid-knowledge-editing) | For localization |

### Recommendations for Experiment Design
1. **Primary Dataset**: Use ConceptNet for common knowledge triples.
2. **Baseline**: Use the 2 bits/param estimate from Allen-Zhu & Li.
3. **Tools**: Use the ZeroPrompt_LKE codebase to evaluate existing models (Llama-3, etc.) on the gathered knowledge triples.

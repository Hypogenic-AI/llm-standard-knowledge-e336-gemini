# Research Plan: Volume of Standard Knowledge in LLMs

## Motivation & Novelty Assessment

### Why This Research Matters
Large Language Models (LLMs) store a vast amount of factual and categorical knowledge. Understanding how much model capacity is dedicated to this "standard" knowledge (e.g., "Peanuts are legumes") is crucial for designing more efficient architectures. It clarifies whether model parameters are primarily consumed by memorization or by reasoning capabilities.

### Gap in Existing Work
Prior works like Allen-Zhu & Li (2024) establish theoretical scaling laws (~2 bits of knowledge per parameter) using synthetic datasets, and Lu et al. (2024) evaluate fact memorization scaling. However, there is less empirical investigation specifically estimating what proportion of an existing model's parameters is actively dedicated to storing real-world, standard categorical and conditional knowledge.

### Our Novel Contribution
We aim to empirically estimate the proportion of parameters used for standard categorical knowledge by taking existing models and measuring their knowledge capacity for datasets like ConceptNet (which embodies standard knowledge), then translating this into a parameter volume estimate based on the bits-per-parameter framework.

### Experiment Justification
- **Experiment 1 (Knowledge Extraction/Probing):** We will use ZeroPrompt_LKE to probe LLMs on standard knowledge datasets (ConceptNet). This is needed to establish that the model does indeed encode this knowledge.
- **Experiment 2 (Capacity Estimation):** By calculating the information content of the probed standard knowledge dataset (ConceptNet) and mapping it to the known capacity bounds (~2 bits/param), we can estimate the lower bound on the volume of parameters dedicated to this standard knowledge subset. We will also compare this to the total model volume.

## Research Question
What proportion of an LLM's parameters is dedicated to encoding standard categorical and conditional knowledge?

## Background and Motivation
There is uncertainty about whether the neuronal basis in LLMs is privileged for factual storage. It is hypothesized that encoding standard categorical facts ("Peanuts are legumes") occupies a very small part of the model's total parameters. By estimating this volume, we can better understand the distribution of capacity in LLMs between standard knowledge and other capabilities.

## Hypothesis Decomposition
- Standard categorical and conditional knowledge (represented by common sense graphs like ConceptNet) can be quantified in terms of information bits.
- Models reliably store this knowledge.
- The total bits of this standard knowledge translates to a parameter count that is extremely small compared to the total parameters of models like Llama-3 (e.g., 8B parameters).

## Proposed Methodology

### Approach
We will leverage the ConceptNet dataset as a representative sample of standard categorical knowledge. We will first evaluate the information-theoretic bit size of such knowledge. Then, we will probe an existing LLM (e.g., a small open-source model accessible via HuggingFace) to verify its retention of this knowledge. Finally, we will use the capacity scaling law (~2 bits/parameter) from Allen-Zhu & Li (2024) to estimate the theoretical parameter volume required for this standard knowledge, and compare it against the model's total parameter count.

### Experimental Steps
1. **Data Profiling:** Calculate the total information content (bits) of standard categorical knowledge bases (e.g., ConceptNet English assertions). Rationale: Establishes the numerator for our capacity ratio.
2. **Model Probing:** Use ZeroPrompt_LKE (or direct prompt-based evaluation) to verify that a target LLM (e.g., Llama-2-7b or similar) correctly recalls a high percentage of ConceptNet samples. Rationale: Confirms that the knowledge is actually stored.
3. **Capacity Estimation:** Using the bits/parameter ratio (e.g., 2 bits/param), calculate the estimated number of parameters needed to store the entire ConceptNet knowledge base. Rationale: Provides the final parameter volume estimate.
4. **Comparison:** Compare this estimate to the total parameter count of the model to determine the proportion.

### Baselines
Our baseline capacity limit is derived from Allen-Zhu & Li (2024), which is ~2 bits per parameter for 7B models.

### Evaluation Metrics
- **Dataset Size in Bits (Total Bits):** Information content of standard knowledge.
- **Estimated Parameter Volume:** `Total Bits / 2`
- **Volume Proportion:** `Estimated Parameter Volume / Total Model Parameters`
- **Recall Accuracy:** Percentage of standard facts correctly predicted by the model.

### Statistical Analysis Plan
Descriptive statistics of the dataset bits and point estimates for the parameter volume.

## Expected Outcomes
We expect the estimated parameter volume for standard knowledge to be on the order of millions of parameters or fewer, which is a fraction of a percent of a modern 7B or 8B parameter model.

## Timeline and Milestones
- Phase 1 (Planning): Completed.
- Phase 2 (Setup): 15 mins.
- Phase 3 (Implementation): 45 mins.
- Phase 4 (Experimentation): 45 mins.
- Phase 5 & 6 (Analysis and Documentation): 45 mins.

## Potential Challenges
- Accurately estimating the information theoretic "bits" of English knowledge. We will use character/token level entropy as a proxy.
- Running models locally might be constrained by RAM/GPU. We will use HuggingFace API if possible, or run a small model locally if a GPU is available.

## Success Criteria
- Successfully quantifying the bit size of ConceptNet.
- Generating a concrete estimate for the parameter volume dedicated to this standard knowledge.
- Documenting the findings in REPORT.md.

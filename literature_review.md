# Literature Review: Volume of Standard Knowledge in LLMs

## Research Area Overview
The research focuses on quantifying the capacity of Large Language Models (LLMs) to store factual knowledge (standard knowledge) within their parameters. Key questions include how many bits of information are stored per parameter and how this scales with model size and training duration.

## Key Papers

### 1. Physics of Language Models: Part 3.3, Knowledge Capacity Scaling Laws
- **Authors**: Zeyuan Allen-Zhu, Yuanzhi Li
- **Year**: 2024
- **Source**: arXiv: 2404.05405
- **Key Contribution**: Establishes that LLMs can store ~2 bits of factual knowledge per parameter.
- **Methodology**: Uses synthetic (name, attribute, value) tuples and "bit complexity" analysis.
- **Results**: A 7B model can store 14B bits, surpassing the total factual content of English Wikipedia and textbooks.
- **Relevance**: Directly addresses the research hypothesis, suggesting that standard knowledge is a small component of total capacity in large models.

### 2. Scaling Laws for Fact Memorization of Large Language Models
- **Authors**: Xingyu Lu, et al.
- **Year**: 2024
- **Source**: arXiv: 2406.15720
- **Key Contribution**: Finds a linear relationship between model size and fact capacity.
- **Methodology**: Evaluates memorization on Wikidata triples.
- **Results**: Estimates that 1000B parameters are needed to memorize all 15B Wikidata triples (under 100 epochs). This is more pessimistic than Allen-Zhu & Li, likely due to lower training intensity.
- **Relevance**: Provides a scaling law perspective and highlights the importance of training epochs.

### 3. Towards Reliable Latent Knowledge Estimation in LLMs
- **Authors**: Qinyuan Wu, et al.
- **Year**: 2024
- **Source**: arXiv: 2404.12957
- **Key Contribution**: Proposes "Zero-Prompt Latent Knowledge Estimator" (ZP-LKE) for more reliable probing.
- **Methodology**: Uses many-shot in-context learning to extract latent knowledge without prompt engineering.
- **Relevance**: Provides a tool for empirical verification of what knowledge is actually stored.

### 4. Locating and Editing Factual Associations in GPT (ROME)
- **Authors**: Kevin Meng, et al.
- **Year**: 2022
- **Source**: arXiv: 2202.05262
- **Key Contribution**: Identifies that factual knowledge is often localized in specific MLP layers.
- **Methodology**: Causal intervention (activation patching) and rank-one model editing.
- **Relevance**: Shows that "standard knowledge" is not just spread everywhere but may be concentrated in specific components.

## Common Methodologies
- **Synthetic Datasets**: Generating (subject, relation, object) triples to control knowledge density.
- **Probing/Extraction**: Using prompts or specialized estimators (like ZP-LKE) to see if a model "knows" a fact.
- **Scaling Analysis**: Training models of different sizes (20M to 70B) on controlled knowledge sets.

## Evaluation Metrics
- **Knowledge Capacity Ratio**: Bits of knowledge per parameter.
- **Memorization Rate (MR)**: Percentage of facts correctly recalled.
- **Knowledge Bits**: Information theoretic measure of the knowledge set.

## Datasets in the Literature
- **LAMA**: Benchmark for probing factual knowledge.
- **Wikidata**: Large-scale source of real-world triples.
- **ConceptNet**: Common sense knowledge (e.g., "Peanuts are legumes").
- **CounterFact**: Used for knowledge localization and editing.

## Recommendations for Our Experiment
- **Dataset**: Use a combination of ConceptNet (for "standard" common sense) and a subset of Wikidata.
- **Method**: Estimate bits per parameter by training small models on subsets of these datasets or probing existing models using ZP-LKE.
- **Comparison**: Compare capacity against the 2 bits/param baseline from Allen-Zhu & Li.

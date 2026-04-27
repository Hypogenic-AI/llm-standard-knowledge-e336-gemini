# Volume of Standard Knowledge in LLMs

## Project Overview
This repository contains research investigating how much volume (parameters) Large Language Models dedicate to storing standard categorical and conditional knowledge. We evaluated the information-theoretic capacity of standard knowledge bases (e.g., ConceptNet) and mapped it to the theoretical scaling limits of modern LLMs. 

## Key Findings
- **Tokens per Fact:** On average, a standard common-sense fact (e.g., "Peanuts are legumes") requires ~6.47 tokens (or ~107.5 bits of maximum information content).
- **Total Capacity Required:** Extrapolating to 10,000,000 standard facts, the total bits are roughly 1.07 Billion.
- **Estimated Parameter Volume:** Using the 2 bits/parameter scaling law (Allen-Zhu & Li, 2024), we estimate that storing this knowledge requires approximately **537 Million parameters**.
- **Model Proportion:** This amounts to only **~6.7% of an 8 Billion parameter model's total capacity**, confirming the hypothesis that standard factual knowledge requires a relatively small component of the model.

## Repository Structure
- `REPORT.md`: Comprehensive research report detailing the methodology, results, and discussion.
- `planning.md`: The initial research methodology and plan.
- `src/`: Python scripts used for empirical probing and capacity estimation.
  - `experiment.py`: Main script for token counting, bit calculation, and model probing.
- `datasets/`: Pre-downloaded datasets used in the experiment (ConceptNet).
- `results/`: Output JSON files containing evaluation statistics.

## How to Reproduce
1. Create a Python virtual environment and install requirements:
   ```bash
   uv pip install transformers torch numpy pandas tiktoken openai tqdm
   ```
2. Export your OpenAI API Key for empirical model probing:
   ```bash
   export OPENAI_API_KEY="your-api-key"
   ```
3. Run the estimation and probing script:
   ```bash
   python src/experiment.py
   ```
   This will output the dataset statistics, the theoretical parameter volume estimations, and run a zero-shot probe on the LLM to verify latent knowledge.
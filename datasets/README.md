# Downloaded Datasets

This directory contains datasets for researching LLM knowledge capacity.

## Dataset 1: ConceptNet
- **Source**: `conceptnet5/conceptnet5` (HuggingFace)
- **Sample**: `en_samples_1000.json`
- **Use**: Common sense triples (e.g., "Peanuts are legumes").

## Dataset 2: CounterFact
- **Source**: `NeelNanda/counterfact-tracing` (HuggingFace)
- **Sample**: `samples.json`
- **Use**: Probing and localization of factual associations.

### Download Instructions (Python)
```python
from datasets import load_dataset
# ConceptNet
dataset = load_dataset('conceptnet5/conceptnet5')
# CounterFact
dataset = load_dataset('NeelNanda/counterfact-tracing')
```

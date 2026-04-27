import json
import os
import random
import numpy as np
import tiktoken
from openai import OpenAI
from tqdm import tqdm
from datetime import datetime

def set_seed(seed=42):
    random.seed(seed)
    np.random.seed(seed)

set_seed(42)

# Config
DATA_PATH = "datasets/conceptnet/en_samples_1000.json"
SAMPLE_SIZE = 100 # Evaluate accuracy on a subset to save time/cost
TOTAL_FACTS_ESTIMATE = 10_000_000 # E.g., ConceptNet + subset of Wikidata
BITS_PER_PARAM = 2.0 # From Allen-Zhu & Li 2024
MODEL_PARAMS = 8_000_000_000 # 8B model baseline

def clean_conceptnet_term(term):
    """Clean terms like /c/en/12_hour_clock/n to 12 hour clock"""
    parts = term.split('/')
    if len(parts) >= 3 and parts[1] == 'c' and parts[2] == 'en':
        clean = parts[3].replace('_', ' ')
        return clean
    return term.replace('/', ' ')

def clean_conceptnet_rel(rel):
    """Clean /r/Antonym to Antonym"""
    parts = rel.split('/')
    if len(parts) >= 3 and parts[1] == 'r':
        return parts[2]
    return rel

def main():
    print("Loading data...")
    with open(DATA_PATH, 'r') as f:
        data = json.load(f)
    
    facts = []
    for item in data:
        subj = clean_conceptnet_term(item.get('arg1', ''))
        rel = clean_conceptnet_rel(item.get('rel', ''))
        obj = clean_conceptnet_term(item.get('arg2', ''))
        if subj and rel and obj:
            facts.append({"subject": subj, "relation": rel, "object": obj})
            
    print(f"Loaded {len(facts)} valid facts.")
    
    # 1. Information Content Analysis
    enc = tiktoken.get_encoding("cl100k_base")
    tokens_per_fact = []
    
    for f in facts:
        fact_str = f"{f['subject']} {f['relation']} {f['object']}"
        tokens = enc.encode(fact_str)
        tokens_per_fact.append(len(tokens))
        
    avg_tokens = np.mean(tokens_per_fact)
    vocab_size = 100277
    bits_per_token = np.log2(vocab_size) # Theoretical max bits per token
    avg_bits_per_fact = avg_tokens * bits_per_token
    
    print(f"Average tokens per fact: {avg_tokens:.2f}")
    print(f"Theoretical max bits per fact: {avg_bits_per_fact:.2f}")
    
    # Extrapolate to standard knowledge volume
    total_bits = TOTAL_FACTS_ESTIMATE * avg_bits_per_fact
    estimated_params = total_bits / BITS_PER_PARAM
    proportion = estimated_params / MODEL_PARAMS
    
    print("-" * 30)
    print(f"Estimated Standard Knowledge Volume:")
    print(f"Total Facts: {TOTAL_FACTS_ESTIMATE:,}")
    print(f"Total Bits: {total_bits:,.2f}")
    print(f"Estimated Parameters Required: {estimated_params:,.2f}")
    print(f"Proportion of an 8B Model: {proportion * 100:.4f}%")
    print("-" * 30)
    
    # 2. Empirical Probing (Zero-Shot)
    print("\nProbing LLM to verify knowledge retention...")
    
    # Ensure API key is set
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY not found, skipping API probing.")
        api_results = {"accuracy": "N/A (No API Key)"}
    else:
        client = OpenAI(api_key=api_key)
        
        # Sample for API calls
        eval_facts = random.sample(facts, min(SAMPLE_SIZE, len(facts)))
        correct = 0
        
        for f in tqdm(eval_facts, desc="Probing LLM"):
            prompt = f"Given the subject '{f['subject']}' and the relation '{f['relation']}', what is the target object? Answer with ONLY the target object, nothing else."
            
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=10,
                    temperature=0.0
                )
                pred = response.choices[0].message.content.strip().lower()
                target = f['object'].lower()
                
                # Loose matching
                if target in pred or pred in target:
                    correct += 1
            except Exception as e:
                print(f"API Error: {e}")
                
        accuracy = correct / len(eval_facts)
        print(f"Probing Accuracy on {len(eval_facts)} samples: {accuracy * 100:.2f}%")
        api_results = {"accuracy": accuracy}
        
    # Save results
    os.makedirs("results", exist_ok=True)
    results = {
        "timestamp": datetime.now().isoformat(),
        "data_stats": {
            "sample_facts": len(facts),
            "avg_tokens_per_fact": avg_tokens,
            "bits_per_token": bits_per_token,
            "avg_bits_per_fact": avg_bits_per_fact
        },
        "volume_estimation": {
            "total_facts_estimate": TOTAL_FACTS_ESTIMATE,
            "total_bits_estimate": total_bits,
            "estimated_params": estimated_params,
            "baseline_model_params": MODEL_PARAMS,
            "proportion_of_baseline": proportion
        },
        "probing_results": api_results
    }
    
    with open("results/estimation_results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\nResults saved to results/estimation_results.json")

if __name__ == "__main__":
    main()
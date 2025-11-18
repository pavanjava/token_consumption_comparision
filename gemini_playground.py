from textwrap import dedent
import random
from time import sleep

from google import genai
from google.genai import types
from dotenv import load_dotenv, find_dotenv
from google.genai.types import GenerateContentResponse
from toon_util import (
    get_commerce_validation_data,
    get_movie_validation_data,
    get_mini_movie_validation_data,
    get_mini_commerce_validation_data
)
from validation_prompt import questions

load_dotenv(find_dotenv())

client = genai.Client()

# Define all data retrieval methods
data_methods = [
    get_commerce_validation_data,
    get_movie_validation_data,
    get_mini_movie_validation_data,
    get_mini_commerce_validation_data
]

# Define appropriate prompts for each method type
def get_prompt_for_method(method_name: str) -> str:
    question = random.choice(questions[method_name])
    return question

# Run 30 iterations
results = []

for i in range(30):
    sleep(10)
    # Randomly select a method
    selected_method = random.choice(data_methods)
    method_name = selected_method.__name__

    try:
        # Get both data and toon_data from selected method
        data, toon_data = selected_method()

        # Get appropriate prompt
        prompt = get_prompt_for_method(method_name)
        print(prompt)

        # First LLM call with 'data'
        response_data: GenerateContentResponse = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=dedent(
                f"""
                {data}
                {prompt}
                """
            ),
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(thinking_budget=0)
            ),
        )

        tokens_data = response_data.usage_metadata.total_token_count

        # Second LLM call with 'toon_data'
        response_toon: GenerateContentResponse = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=dedent(
                f"""
                {toon_data}
                {prompt}
                """
            ),
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(thinking_budget=0)
            ),
        )

        tokens_toon = response_toon.usage_metadata.total_token_count

        # Calculate difference
        token_difference = tokens_data - tokens_toon
        percentage_diff = ((tokens_data - tokens_toon) / tokens_data * 100) if tokens_data > 0 else 0

        # Store results
        result = {
            "run": i + 1,
            "method": method_name,
            "data_response": response_data.text,
            "data_tokens": tokens_data,
            "toon_response": response_toon.text,
            "toon_tokens": tokens_toon,
            "difference": token_difference,
            "percentage_diff": percentage_diff
        }
        results.append(result)

        print(f"\n{'='*60}")
        print(f"Run {i + 1} - Method: {method_name}")
        print(f"{'='*60}")
        print(f"DATA Response: {response_data.text}")
        print(f"DATA Tokens: {tokens_data}")
        print(f"\nTOON Response: {response_toon.text}")
        print(f"TOON Tokens: {tokens_toon}")
        print(f"\nDifference: {token_difference} tokens ({percentage_diff:+.2f}%)")
        print(f"Winner: {'TOON (uses less)' if tokens_toon < tokens_data else 'DATA (uses less)' if tokens_data < tokens_toon else 'TIE'}")

    except Exception as e:
        print(f"\n{'='*60}")
        print(f"Run {i + 1} FAILED - Method: {method_name}")
        print(f"{'='*60}")
        print(f"Error: {e}")
        results.append({
            "run": i + 1,
            "method": method_name,
            "error": str(e)
        })

# Summary Statistics
print("\n" + "="*60)
print("FINAL SUMMARY")
print("="*60)

successful_runs = [r for r in results if "error" not in r]

if successful_runs:
    total_data_tokens = sum(r["data_tokens"] for r in successful_runs)
    total_toon_tokens = sum(r["toon_tokens"] for r in successful_runs)

    print(f"\nTotal successful runs: {len(successful_runs)}")
    print(f"Total DATA tokens: {total_data_tokens}")
    print(f"Total TOON tokens: {total_toon_tokens}")
    print(f"Average DATA tokens per run: {total_data_tokens / len(successful_runs):.2f}")
    print(f"Average TOON tokens per run: {total_toon_tokens / len(successful_runs):.2f}")
    print(f"\nOverall difference: {total_data_tokens - total_toon_tokens} tokens")
    print(f"Overall savings with TOON: {((total_data_tokens - total_toon_tokens) / total_data_tokens * 100):.2f}%")

    # Count wins
    toon_wins = sum(1 for r in successful_runs if r["toon_tokens"] < r["data_tokens"])
    data_wins = sum(1 for r in successful_runs if r["data_tokens"] < r["toon_tokens"])
    ties = sum(1 for r in successful_runs if r["data_tokens"] == r["toon_tokens"])

    print(f"\nTOON wins (uses less tokens): {toon_wins}")
    print(f"DATA wins (uses less tokens): {data_wins}")
    print(f"Ties: {ties}")

    # Method distribution
    method_counts = {}
    for result in successful_runs:
        method = result["method"]
        method_counts[method] = method_counts.get(method, 0) + 1

    print("\nMethod distribution:")
    for method, count in method_counts.items():
        print(f"  {method}: {count} times")

    # Per-method analysis
    print("\nPer-method token comparison:")
    for method in set(r["method"] for r in successful_runs):
        method_results = [r for r in successful_runs if r["method"] == method]
        avg_data = sum(r["data_tokens"] for r in method_results) / len(method_results)
        avg_toon = sum(r["toon_tokens"] for r in method_results) / len(method_results)
        print(f"  {method}:")
        print(f"    Avg DATA tokens: {avg_data:.2f}")
        print(f"    Avg TOON tokens: {avg_toon:.2f}")
        print(f"    Difference: {avg_data - avg_toon:.2f} ({((avg_data - avg_toon) / avg_data * 100):+.2f}%)")

print(f"\nTotal failed runs: {len(results) - len(successful_runs)}")
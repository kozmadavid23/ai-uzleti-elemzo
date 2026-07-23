"""
prompt_lab.py
-------------
Ez a szkript a "prompt fejlesztés" feladatkört mutatja be: ugyanarra
az üzleti kérdésre 3 különböző promptváltozatot próbálunk ki, és
egymás mellett elmentjük az eredményeket, hogy látható legyen, hogyan
befolyásolja a prompt megfogalmazása a válasz minőségét.

This script demonstrates the "prompt engineering" task: we try 3
different prompt variants for the same business question, and save
the results side by side, to show how prompt wording affects answer
quality.

Futtatás / Usage:
    python prompt_lab.py
"""

import os
from datetime import datetime

from analysis import load_sales_data, build_summary, summary_to_text
from ai_client import ask_gemini

QUESTION = "Which product or region should the agency focus its marketing budget on next quarter, and why?"

PROMPT_VARIANTS = {
    "v1_naive": lambda data_text: f"""Here is some sales data:

{data_text}

{QUESTION}""",
    "v2_role_and_format": lambda data_text: f"""You are a business consultant. \
Based on the sales data below, answer the question in exactly 3 bullet points, \
each with one supporting number.

Data:
{data_text}

Question: {QUESTION}""",
    "v3_structured_reasoning": lambda data_text: f"""You are a senior business \
consultant advising a small AI automation agency. Think step by step, but only \
output your final answer.

Steps to follow internally:
1. Identify the top 2 products/regions by revenue.
2. Identify any fast-growing month-over-month trend.
3. Combine both signals into one recommendation.

Data:
{data_text}

Question: {QUESTION}

Output format: one short paragraph (max 80 words) with a single, clear \
recommendation and the two numbers that justify it.""",
}


def main():
    df = load_sales_data("data/sample_sales.csv")
    summary = build_summary(df)
    data_text = summary_to_text(summary)

    os.makedirs("reports", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = f"reports/prompt_comparison_{timestamp}.md"

    results = []
    for name, build_fn in PROMPT_VARIANTS.items():
        print(f"Futtatás: {name}...")
        prompt = build_fn(data_text)
        answer = ask_gemini(prompt)
        results.append((name, prompt, answer))

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("# Prompt Comparison Report\n\n")
        f.write(f"Question: {QUESTION}\n\n")
        for name, prompt, answer in results:
            f.write(f"## {name}\n\n")
            f.write("**Prompt:**\n\n```\n" + prompt + "\n```\n\n")
            f.write("**Answer:**\n\n" + answer + "\n\n---\n\n")

    print(f"\nKész! Az összehasonlítás elmentve ide: {out_path}")


if __name__ == "__main__":
    main()

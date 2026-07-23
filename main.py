"""
main.py
-------
AI Üzleti Elemző Asszisztens (AI Business Insights Assistant)

Ez a szkript egy egyszerű, de teljes AI-automatizációs workflow-t mutat be:

  1. Beolvas egy értékesítési CSV fájlt (pandas)
  2. Kiszámolja a kulcsmutatókat (bevétel, top termék, top régió stb.)
  3. Egy gondosan megtervezett prompt segítségével elküldi ezt a Gemini
     nyelvi modellnek, ami emberi nyelvű, üzleti szintű összefoglalót ír
  4. A választ elmenti egy Markdown riportba

This script demonstrates a simple but complete AI-automation workflow:

  1. Reads a sales CSV file (pandas)
  2. Computes key business metrics (revenue, top product, top region, etc.)
  3. Sends this to the Gemini language model using a carefully engineered
     prompt, which writes a human-readable, business-level summary
  4. Saves the response as a Markdown report

Futtatás / Usage:
    python main.py
    python main.py --csv data/sample_sales.csv --out reports/report.md
"""

import argparse
import os
from datetime import datetime

from analysis import load_sales_data, build_summary, summary_to_text
from ai_client import ask_gemini

SYSTEM_PROMPT = """You are a senior business analyst working for an AI automation \
agency. You write short, clear, executive-ready reports for non-technical \
clients. Always structure your answer with these exact markdown sections:

## Executive Summary
## Key Findings
## Risks & Watch-outs
## Recommended Next Steps

Keep it concise (max ~250 words total), use plain business language, and \
back up every claim with a concrete number from the data provided."""


def build_prompt(data_text: str) -> str:
    return f"""{SYSTEM_PROMPT}

Here is the sales data summary for the period:

{data_text}

Write the report now, following the structure above exactly.
"""


def main():
    parser = argparse.ArgumentParser(description="AI Üzleti Elemző Asszisztens")
    parser.add_argument("--csv", default="data/sample_sales.csv", help="Bemeneti CSV fájl útvonala")
    parser.add_argument("--out", default=None, help="Kimeneti Markdown riport útvonala")
    args = parser.parse_args()

    print(f"[1/4] Adatok betöltése: {args.csv}")
    df = load_sales_data(args.csv)

    print("[2/4] Kulcsmutatók kiszámítása pandas-szal...")
    summary = build_summary(df)
    data_text = summary_to_text(summary)
    print(data_text)

    print("\n[3/4] Prompt elküldése a Gemini modellnek...")
    prompt = build_prompt(data_text)
    ai_report = ask_gemini(prompt)

    out_path = args.out
    if out_path is None:
        os.makedirs("reports", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = f"reports/report_{timestamp}.md"

    print(f"[4/4] Riport mentése: {out_path}")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"# AI Üzleti Riport\n\n_Generálva: {datetime.now().isoformat(timespec='seconds')}_\n\n")
        f.write(ai_report)

    print("\n--- AI RIPORT ---\n")
    print(ai_report)


if __name__ == "__main__":
    main()

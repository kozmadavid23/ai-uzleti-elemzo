"""
analysis.py
------------
Egyszerű adatelemzési segédfüggvények pandas segítségével.
Ez a modul NEM hív AI API-t - csak a nyers számokat készíti elő,
amiket aztán a main.py küld el a nyelvi modellnek értelmezésre.

Simple data-analysis helper functions using pandas.
This module does NOT call any AI API - it only prepares the raw
numbers that main.py later sends to the language model for
interpretation.
"""

import pandas as pd


def load_sales_data(csv_path: str) -> pd.DataFrame:
    """Betölti a CSV fájlt egy pandas DataFrame-be."""
    df = pd.read_csv(csv_path, parse_dates=["date"])
    return df


def build_summary(df: pd.DataFrame) -> dict:
    """
    Kiszámolja a legfontosabb üzleti mutatókat, amiket aztán
    szöveges formában odaadunk az AI modellnek.

    Computes the key business metrics that we later hand over
    to the AI model as plain text.
    """
    total_revenue = df["revenue"].sum()
    total_units = df["units_sold"].sum()

    revenue_by_product = (
        df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    )
    revenue_by_region = (
        df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    )
    revenue_by_month = (
        df.groupby(df["date"].dt.to_period("M"))["revenue"].sum()
    )

    top_product = revenue_by_product.index[0]
    top_region = revenue_by_region.index[0]

    summary = {
        "total_revenue": int(total_revenue),
        "total_units": int(total_units),
        "top_product": top_product,
        "top_region": top_region,
        "revenue_by_product": revenue_by_product.to_dict(),
        "revenue_by_region": revenue_by_region.to_dict(),
        "revenue_by_month": {str(k): int(v) for k, v in revenue_by_month.items()},
    }
    return summary


def summary_to_text(summary: dict) -> str:
    """
    Az összegzést emberi (és AI-olvasható) szöveggé alakítja,
    ez lesz a prompt bemenete.

    Turns the summary dict into human- (and AI-) readable text,
    which becomes the input for our prompt.
    """
    lines = [
        f"Total revenue: {summary['total_revenue']:,} HUF",
        f"Total units sold: {summary['total_units']}",
        f"Best-selling product: {summary['top_product']}",
        f"Best-performing region: {summary['top_region']}",
        "",
        "Revenue by product:",
    ]
    for product, revenue in summary["revenue_by_product"].items():
        lines.append(f"  - {product}: {revenue:,} HUF")

    lines.append("")
    lines.append("Revenue by region:")
    for region, revenue in summary["revenue_by_region"].items():
        lines.append(f"  - {region}: {revenue:,} HUF")

    lines.append("")
    lines.append("Revenue by month:")
    for month, revenue in summary["revenue_by_month"].items():
        lines.append(f"  - {month}: {revenue:,} HUF")

    return "\n".join(lines)

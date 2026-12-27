"""Portfolio reproduction of country rankings from the Power BI presentation.

AI-assisted implementation of ranking logic, using aggregate summary data.
"""
import csv
import math
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Market:
    country: str
    purchase_rate_pct_2024: float
    change_pp_2022_2024: float


def load_markets(source: Path) -> list[Market]:
    """Read the aggregate country data and validate the ranking inputs."""
    markets = []
    countries = set()
    with source.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            country = row["country"].strip()
            rate = float(row["purchase_rate_pct_2024"])
            growth = float(row["change_pp_2022_2024"])
            if not country or country in countries:
                raise ValueError(f"Missing or duplicate country: {country!r}")
            if not math.isfinite(rate) or not 0 <= rate <= 100:
                raise ValueError(f"Invalid purchase rate for {country}")
            if not math.isfinite(growth) or not -100 <= growth <= 100:
                raise ValueError(f"Invalid percentage-point change for {country}")
            countries.add(country)
            markets.append(Market(country, rate, growth))
    if not markets:
        raise ValueError("The country summary contains no observations.")
    return markets


def rank_by_rate(markets: list[Market]) -> list[Market]:
    return sorted(markets, key=lambda market: (-market.purchase_rate_pct_2024, market.country))


def rank_by_growth(markets: list[Market]) -> list[Market]:
    return sorted(markets, key=lambda market: (-market.change_pp_2022_2024, market.country))


def main():
    source = Path(__file__).with_name("summary_2024.csv")
    markets = load_markets(source)
    rates = rank_by_rate(markets)
    trends = rank_by_growth(markets)

    print("2024 online sports goods purchase rates")
    for position, market in enumerate(rates, start=1):
        print(f"{position:2}. {market.country:14} {market.purchase_rate_pct_2024:6.2f}%")

    print("\nLargest change (2022–2024)")
    leader = trends[0]
    print(f"{leader.country}: {leader.change_pp_2022_2024:+.2f} pp")

    finland = next((market for market in markets if market.country == "Finland"), None)
    if finland:
        gap = rates[0].purchase_rate_pct_2024 - finland.purchase_rate_pct_2024
        print(f"\nTop market vs. Finland: {gap:+.2f} pp")

    print("\nPurchase rates indicate adoption, not spending or market size.")


if __name__ == "__main__":
    main()

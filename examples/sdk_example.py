"""1688 scraper API: DataGuru Python SDK example.

Runs DataGuru's 1688 APIs and prints the JSON they return:
  - 1688 Product Details: $0.0022 per successful request ($2.20 per 1,000)
  - 1688 Product Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py 1688-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def ali1688_product_details(dg):
    """1688 Product Details: Get maximum detailed wholesale product data from a 1688.com offer URL including tiered wholesale price ladders, MOQ, full specifications, SKU variation matrix, supplier profile, and high-res media gallery."""
    return dg.call(
        "1688-product-details",
        product_url="https://detail.1688.com/offer/940552377308.html",
    )


def ali1688_product_search(dg):
    """1688 Product Search: Search 1688.com wholesale offers by keyword and get products with wholesale prices, MOQ, transaction volumes, repeat purchase rates, seller locations, and trust badges."""
    return dg.call(
        "1688-product-search",
        query="手机壳",
    )


EXAMPLES = {
    "1688-product-details": ali1688_product_details,
    "1688-product-search": ali1688_product_search,
}
DEFAULT = ['1688-product-details', '1688-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")

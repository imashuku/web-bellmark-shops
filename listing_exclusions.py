"""月次更新とHTML単体生成で共通の掲載終了処理。"""

import json
from pathlib import Path


def apply_listing_exclusions(shops_by_category: dict) -> dict:
    """掲載終了店と、除外後に空になったカテゴリを集計対象から外す。"""
    path = Path(__file__).with_name("listing_exclusions.json")
    config = json.loads(path.read_text(encoding="utf-8"))
    excluded_ids = {str(item["company_id"]) for item in config["exclude"]}

    result = {}
    for category, shops in shops_by_category.items():
        remaining = [shop for shop in shops if str(shop["id"]) not in excluded_ids]
        if remaining:
            result[category] = remaining
    return result

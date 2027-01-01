"""汎用 DIP の公開マスターを検査する。"""
import argparse
import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVERVIEW = os.path.join(BASE_DIR, "overview", "various_dip_series_ic_overview.json")
PLAN_RARITIES = {
    "plan_normal_or_lower": {"Commons", "Normal", "Normal+"},
    "plan_rare": {"Rare"},
    "plan_maniac": {"SuperRare", "Abolition(R+)", "Maniac(SR+)"},
    "wishlist_very_nerd": {"ManiacRare(SSR)", "VeryNerd(UR)"},
    "wishlist_legendary_nerd": {"LegendaryNerd(LU)", "Archived(XU)"},
}
RARITIES = set().union(*PLAN_RARITIES.values())
PART_RE = re.compile(r"(?=.*[0-9])[A-Z0-9]+(?:-[A-Z0-9]+)*")
EXCLUDED = re.compile(r"40[0-9]{2,3}|45[0-9]{2}|74[A-Z]+[0-9]+|74[0-9]{2,3}|(?:COM|LPT)[0-9]")


def check(items):
    if not isinstance(items, list) or not items:
        return ["マスターには型番の配列が必要"]
    errors = []
    previous = None
    for item in items:
        part = item.get("PartNumber") if isinstance(item, dict) else None
        if not isinstance(part, str) or not PART_RE.fullmatch(part) or EXCLUDED.fullmatch(part):
            errors.append(f"{part!r}: 汎用型番の表記または対象系列を確認")
            continue
        order = (0, int(part)) if part.isdigit() else (1, part)
        if previous is not None and order <= previous:
            errors.append(f"{part}: 重複または並び順を確認")
        previous = order
        refs = item.get("CompatiblePartNumbers", [])
        if (not isinstance(refs, list)
                or any(not isinstance(n, str) or not re.fullmatch(r"74x[0-9]+[A-Z]*", n) for n in refs)
                or len(set(refs)) != len(refs)):
            errors.append(f"{part}: 74 系の対応番号を確認")
        rarity = item.get("Rarity")
        if "Rarity" not in item:
            errors.append(f"{part}: Rarity が未記入")
        elif rarity is None:
            if item.get("Verified") is not False:
                errors.append(f"{part}: Rarity の null は機能未照合のときのみ有効")
        elif not isinstance(rarity, str) or (rarity and rarity not in RARITIES):
            errors.append(f"{part}: Rarity を確認")
        if item.get("FakeCaution") is not None and type(item["FakeCaution"]) is not bool:
            errors.append(f"{part}: FakeCaution の三値を確認")
        if item.get("isDIP") is not True or type(item.get("Verified")) is not bool:
            errors.append(f"{part}: DIP 品の存在と照合状態を確認")
        if item.get("Verified"):
            for key in ("Description", "Description_JP"):
                if not isinstance(item.get(key), str) or not item[key].strip():
                    errors.append(f"{part}: {key} が空")
            if not re.fullmatch(r"[0-9]{2}_[a-z0-9_]+", str(item.get("Category"))):
                errors.append(f"{part}: 分類名を確認")
            for key in ("Pins", "Units"):
                value = item.get(key)
                if type(value) is not int or value < 1 or (key == "Pins" and value % 2):
                    errors.append(f"{part}: {key} を確認")
    return errors


def crossref(items, seven):
    """4000 系・キリル型番を除き、周辺 IC の比較番号を照合する。"""
    parts = {r["PartNumber"] for r in items}
    expected = {(r["PartNumber"], n) for r in items for n in r.get("CompatiblePartNumbers", [])}
    actual = [(p, r["PartNumber"]) for r in seven for p in r.get("CompatiblePartNumbers", [])
              if p in parts or re.fullmatch(r"(?!4[0-9]{3,4}$)[0-9]+", p)]
    errors = ["74 系の対応番号が重複"] if len(actual) != len(set(actual)) else []
    errors.extend(f"片側だけの対応 {p} / {n}" for p, n in sorted(expected ^ set(actual)))
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--crossref", help="74 系の公開マスター")
    args = parser.parse_args()
    with open(OVERVIEW, encoding="utf-8") as stream:
        text = stream.read()
    items = json.loads(text)
    errors = check(items)
    if args.crossref:
        with open(args.crossref, encoding="utf-8") as stream:
            errors.extend(crossref(items, json.load(stream)))
    if text != json.dumps(items, indent=2, ensure_ascii=False) + "\n":
        errors.append("マスターの JSON 書式が不一致")
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(items)} 件（照合済み {sum(i['Verified'] for i in items)} 件、"
          f"レア度あり {sum(bool(i['Rarity']) for i in items)} 件）")

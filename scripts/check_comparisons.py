"""74 系の機能番号から DIP 確認済みの登録品と調査候補を別々に引く。"""
import argparse
import json
import re
from pathlib import Path

from check_overview import OVERVIEW, PART_RE

ROOT = Path(__file__).resolve().parents[1]
LEADS = ROOT / "overview/compatible_part_numbers.json"
GUIDE = ROOT / "usage/compatible.md"


def render(parts, leads, numbers=None):
    used = {r["PartNumber"] for r in parts}
    lines = [
        "# 74 系との機能比較", "",
        "[型番一覧](index.md) · [候補の JSON](../overview/compatible_part_numbers.json) · "
        "[採録基準・資料の版](../work-in-progress/2026-12-30_crossref.md)", "",
        "同じ機能を調べる入口です。端子配置・電気特性・タイミングは個別に確認してください。", "",
        "## メーカー資料で DIP を確認した登録品", "",
        "| 74 系 | 型番 | 機能 |", "|---|---|---|",
    ]
    for row in parts:
        part = row["PartNumber"]
        for number in row.get("CompatiblePartNumbers", []):
            if numbers is not None and number not in numbers:
                raise ValueError(number)
            lines.append(f"| {number} | [{part}](parts/{part}/{part}.md) | {row['Description_JP']} |")
    lines += [
        "", "## 対照資料にある調査候補", "",
        "外形を未確認のため、マスターやレア度の集計には含めません。原表の表記単位で掲載し、"
        "末尾の記号の有無だけで別製品とは判断しません。＊は WEMA での生産予定を表します。", "",
        "比較欄の / は機能を介した対応です。84 系は同じ行組の 74 系、32xx は同機能の 82xx、"
        "CD4xxx は 74 系に登録済みの 4000 系対応を経由します。", "",
        "| 74 系 | 表記 | 原表の国・メーカー | 比較欄 | 出典 |", "|---|---|---|---|---|",
    ]
    for row in leads:
        part, number = row["PartNumber"], row["GenericPartNumber"]
        url = row["Source"]
        if (part in used or not PART_RE.fullmatch(part) or not re.fullmatch(r"74x[0-9]+[A-Z]*", number)
                or (numbers is not None and number not in numbers)
                or row["Verification"] != "research-lead" or type(row["Planned"]) is not bool
                or not url.startswith("https://") or not row["Origin"] or not row["Reference"]):
            raise ValueError(f"調査候補の登録を確認 {part} / {number}")
        used.add(part)
        page = url.partition("#page=")[2]
        source = f"WEMA 印刷{int(page)-1}頁 / PDF {page}頁" if page else "Elektron BBS"
        star = "＊" if row["Planned"] else ""
        lines.append(f"| {number} | {part}{star} | {row['Origin']} | {row['Reference']} | [{source}]({url}) |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--crossref", type=Path, help="74 系の公開マスター")
    args = parser.parse_args()
    numbers = None
    if args.crossref:
        numbers = {r["PartNumber"] for r in json.loads(args.crossref.read_bytes())}
    leads = json.loads(LEADS.read_bytes())
    data = render(json.loads(Path(OVERVIEW).read_bytes()), leads, numbers)
    if args.apply:
        GUIDE.write_text(data, encoding="utf-8")
    elif GUIDE.read_text(encoding="utf-8") != data:
        raise SystemExit("比較表を --apply で再生成してください")
    print(f"調査候補 {len(leads)} 表記")

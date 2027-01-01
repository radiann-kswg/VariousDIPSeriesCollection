# 2027-01-01 記憶器の 9 型番を MemoryDIPSeriesCollection へ移した

## 決定（所有者、2027-01-01）

両方の台帳に載っていた 9 型番は MemoryDIPSeriesCollection を正本にし、こちらからはサブモジュール `seriesMemory` へのリンクで参照する。重複しない型番（アナログの分類、6116、HM65728B など）は残す。

## 対象

6264、62256、27C010、27C020、27C040、27C080、27C128、27C256、27C512。

## 変更

- マスター・出典・型番の頁・レア度の判定表から 9 型番を外した。7 型番の出典は、向こうの台帳と同じことを確かめてから外した。27C128 と 27C512 は機能の欄が空だったので、向こうの照合結果が正本になる。
- `overview/moved_parts.json` を新設し、型番一覧の末尾に移した先の表を出すようにした。
- 9 型番の頁へのリンクは、MemoryDIPSeriesCollection の頁の URL に直した。6264 の端子列の間隔の比較図は、ここに残した。
- 入手履歴の検査は、移した型番の行があっても通るようにした。雛形の例は 6264 から NE555 に替えた。
- README の件数は、収録 77 → 68、照合済み 68 → 61。レア度を記入した型番は 65（移す前の README は 65 と書いていたが、数え直すと 74 だった）。

## 検査

`python scripts/check_overview.py`（`--crossref` も）、`python scripts/check_comparisons.py`、`python scripts/sync_collection.py`、`python -m unittest discover -s scripts`。

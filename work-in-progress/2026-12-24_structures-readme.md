# 回路構造資料の導入と README の整備　2026-12-24

## 目的

- 回路の内部構造をまとめた VariousDIPSeriesStructure を `structures/` のサブモジュールとして導入する（2026-12-24 所有者の指示）。
- README と図を、7400SeriesCollection・4000SeriesCollection と同じ構成にそろえる（同日、所有者の依頼）。

## 変更点

- `structures/` に VariousDIPSeriesStructure（`163bb47`）を追加し、`AGENTS.md` に参照の決まりを書いた。それまであった `structures/` は Git 管理外の空フォルダで、中身がないことを確かめてから置き換えた。
- README を「どこから調べるか」「収録状況」「型番の読み方」「まず試す」「詳しく」の順に組み直した。仕様・候補探し・検査の説明は文を変えずに折りたたみへ移し、ライセンスの節を足した。
- 図 1 枚（`collection_paths.png`）を Claude Design のキャンバス「VariousDIPSeriesCollection README 図解」に足した。2026-12-18 の図 2 枚は変えていない。

## 実行コマンド

```sh
git submodule add https://github.com/radiann-kswg/VariousDIPSeriesStructure.git structures
python scripts/check_overview.py
python scripts/sync_collection.py
python scripts/check_datasheet_sources.py
python -m unittest discover -s scripts
```

## 検証結果

- 上の検査はすべてエラーなし（70 件、照合済み 61 件。テスト 21 件が成功）。README の相対リンクはすべて実在した。
- 図は PNG を目視し、はみ出しと重なりがないことを確かめた。

## 残課題

- 型番ページ（`usage/parts/`）から `structures/parts/` への直接のリンクは無い。`scripts/sync_collection.py` で生成する形を検討する。
- 7400SeriesCollection が隣にない作業コピーでは、テスト `test_links` が `AGENTS.md` の相対リンク `../7400SeriesCollection/docs/ledger-storage.md` で失敗する。この変更の前（`c7a3bd6`）からの状態で、今回は直していない。
- GitHub 上での README の表示確認。

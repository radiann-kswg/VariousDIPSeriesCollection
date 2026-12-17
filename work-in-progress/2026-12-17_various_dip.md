# 各種 DIP IC の収録開始　2026-12-17

## 目的と変更点

74 系・CMOS 4000 系の汎用番号に収まらない DIP IC の公開資料と非公開の入手履歴を分離した。初期コミット 0b74585 は 4000SeriesCollection からの複製。

- [公開マスター](../overview/various_dip_series_ic_overview.json)は数字と英数字の汎用型番を扱う。対象は 6264・62256・NE555。資料の実型番はメーカー別の例として扱う。
- [出典](../datasheets/various_dip_sources.json)に資料の版、照合頁、取得日、SHA-256 を収録。datasheets の項目別照合に沿い、日立2件は1・2頁、STMicroelectronics は1・18頁を目視した。外部サイト掲載のメーカー資料を使用。公開対象は参照情報のみ。
- [台帳の雛形](../getstarting.example/README.md)は実型番を Other に統一した。写真の記録と個別の判定は Git 管理外の台帳フォルダに限定する。

## 検証

`python -m unittest discover -s scripts -p "test_various_dip.py" -v` で公開マスター・雛形・ローカル台帳を検査。公開 JSON の追加前にファイル不足を確認し、追加後は3件合格。別途、メモリ上の例で正常3通りと不正6通りを照合した。公開資料3件は check_datasheet_sources の get_pdf と verify_pages でハッシュとページ範囲を照合した。

写真と本人照合の個数を分け、不正な型や負数を含む合成データで検査漏れを再現した。検査追加後に同じコマンドで4件合格。

## 残課題

テンプレート由来の 4000 系資料・生成処理・サブモジュールは残している。各種 DIP のレア度、メーカー間の置換可否と実機動作は未評価。

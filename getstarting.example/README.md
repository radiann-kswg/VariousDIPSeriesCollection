# 各種 DIP IC の入手履歴

[記入例](various_dip_series_ic_collection_acquisition_history.example.json)の構造で、Git 管理外の `getstarting/various_dip_series_ic_collection_acquisition_history.json` に記録する。新規作成時は空配列から始める。記入例の品種は転記しない。

- [公開マスター](../overview/various_dip_series_ic_overview.json)の順に、入手した汎用型番ごとに1行を置き、`isDIP` を合わせる。購入先不明は空配列にする。
- `GottenItemsMN_Other` に外形・速度などの記号を含む実型番を重複なく並べる。`GottenItemsMaker` は刻印で読めた表示名だけを実型番ごとに記入する。資料発行元と販売店から補わない。
- `GottenItemsCheck` に実型番ごとの判定を置く。`ItemState` は写真による照合が `photo`、本人照合が `owner`、受領のみが `received`。未受領の注文は入手分に含めない。
- `photo` では写真で同定した個数を `PhotoCount` に記入する。本人だけが同定した個体は `OwnerCount` に分ける。両方あれば `photo` とし、重複しない個数を正の整数で記録する。`owner` の個数は任意。`received` に照合個数は記入しない。写真番号・位置・保留分を非公開の照合表に残す。撮影し直した個体を以前の数に足さない。
- `FakeCaution` は注意ありなら true、注意不要なら false、未判定は null。`isConfirmated` は photo または owner で注意不要のときだけ true、それ以外の入手分は null。
- 行の注意は1件でも true なら true、全件 false なら false、ほかは null。確認済みは全件 true のときだけ true。空の入手行は作らない。

## 更新前後の確認

更新を依頼されたときは元の台帳を同じ非公開フォルダ内に退避する。変更後はリポジトリのルートで `python -m unittest discover -s scripts -p test_various_dip.py -v` を実行する。手元に台帳がなければ実データの検査だけをスキップする。写真・個別明細・照合表はすべて `getstarting/` 内にとどめる。

# 汎用 DIP のレア度

[型番一覧](../usage/index.md) · [10区分の判定基準](../AGENTS.md#レア度の調べ方)

レア度は、個人が汎用型番に該当する DIP 品を少量で入手できるかを表します。特定メーカーの旧品、速度記号、刻印やロットを指定した場合の希少性は別に判断します。

## 判定表

| 汎用型番 | 機能 | レア度 | 判定日 | 調べた DIP 品と根拠 |
|---|---|---|---|---|
| 6264 | 64 Kbit SRAM | Normal | 2026-12-17 | Alliance Memory AS6C6264-55PCN、PDIP-28。[注文表](https://www.alliancememory.com/wp-content/uploads/Alliance-Memory_64K_AS6C6264v2.0July2017.pdf#page=12)と [DigiKey](https://www.digikey.jp/ja/products/detail/alliance-memory-inc/AS6C6264-55PCN/4234595)・[Mouser](https://www.mouser.jp/ja/ProductDetail/Alliance-Memory/AS6C6264-55PCN?qs=LD2UibpCYJoQnvGJLyETNg%3D%3D) で通常流通を確認。 |
| 62256 | 256 Kbit SRAM | Normal | 2026-12-17 | Alliance Memory AS6C62256-55PCN、PDIP-28。[注文表](https://www.alliancememory.com/wp-content/uploads/AS6C62256-23-March-2016-rev1.2.pdf#page=12)と [DigiKey](https://www.digikey.jp/en/products/detail/alliance-memory-inc/AS6C62256-55PCN/4234592)・[Mouser](https://www.mouser.jp/ja/ProductDetail/Alliance-Memory/AS6C62256-55PCN?qs=LD2UibpCYJqgbIupMJnGTQ%3D%3D) で通常流通を確認。 |
| NE555 | 単回路タイマー | Commons | 2026-12-17 | Texas Instruments NE555P、PDIP-8。[メーカーの現行表示](https://www.ti.com/product/NE555/part-details/NE555P)と [DigiKey](https://www.digikey.jp/ja/products/detail/texas-instruments/NE555P/277057)・[Mouser](https://www.mouser.jp/en/ProductDetail/Texas-Instruments/NE555P?qs=rkhjVJ6%2F3EIf4CWgjIKuKQ%3D%3D) の豊富な小口在庫を確認。 |
| SN75189A | 4回路RS-232ラインレシーバー | Normal | 2026-12-17 | [TI SN75189AN](https://www.ti.com/product/SN75189A/part-details/SN75189AN) は PDIP-14 の現行品。[Mouser](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN75189AN?qs=WzgTT80quPFHDK4qY3Pm7w%3D%3D) で小口販売を確認。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/SN75189AN/277390) は取り寄せ扱い。 |

## 判定の範囲

- **6264 と 62256** は [Alliance Memory の製品カタログ（PDF 24 頁）](https://www.alliancememory.com/wp-content/uploads/Alliance_Selection_Guide_Print_02122026-revised.pdf#page=24)に DIP 品があり、両販売店に小口の取り扱いがあります。旧日立品の製造継続や、端子列間隔が異なる品種の入手性までは確認していません。
- **NE555** はメーカーが生産中と明示し、両販売店で1個から入手できる主要品と判断しました。[型番ページ](../usage/parts/NE555/NE555.md)に掲載した STMicroelectronics の NE555N と、供給を調べた TI の NE555P はメーカーが異なります。
- 販売店の表示は検索時点の参考情報です。数量、価格、納期、将来の供給、実機での置換可否は保証しません。参照した資料の版は[調査記録](../work-in-progress/2026-12-17_rarity.md)に記載しています。

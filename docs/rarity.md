# 汎用 DIP のレア度

[型番一覧](../usage/index.md) · [10区分の判定基準](../AGENTS.md#レア度の調べ方)

レア度は、個人が汎用型番に該当する DIP 品を少量で入手できるかを表します。特定メーカーの旧品、速度記号、刻印やロットを指定した場合の希少性は別に判断します。

## 未判定と機能不明

| JSON の値 | 一覧と型番ページの表示 | 適用条件 |
|---|---|---|
| `"Rarity": ""` | 未判定 | 入手性の査定が済んでいない。 |
| `"Rarity": null` | Unknown(-) | 機能の裏付けが取れず、査定対象を定められない。公開マスターでは `Verified: false` の場合に限る。 |

どちらも10区分の集計と購入計画の分類から外します。型番の索引にしか載っていない場合も、機能が不明な間は高いレア度を付けません。機能を確認したら入手性を調べ、調査中は空文字に戻します。JSON では `Rarity` キーを必ず書き、表示用の文字列は保存しません。

## 判定表

| 汎用型番 | 機能 | レア度 | 判定日 | 調べた DIP 品と根拠 |
|---|---|---|---|---|
| 6264 | 64 Kbit SRAM | Normal | 2026-12-17 | Alliance Memory AS6C6264-55PCN、PDIP-28。[注文表](https://www.alliancememory.com/wp-content/uploads/Alliance-Memory_64K_AS6C6264v2.0July2017.pdf#page=12)と [DigiKey](https://www.digikey.jp/ja/products/detail/alliance-memory-inc/AS6C6264-55PCN/4234595)・[Mouser](https://www.mouser.jp/ja/ProductDetail/Alliance-Memory/AS6C6264-55PCN?qs=LD2UibpCYJoQnvGJLyETNg%3D%3D) で通常流通を確認。 |
| 62256 | 256 Kbit SRAM | Normal | 2026-12-17 | Alliance Memory AS6C62256-55PCN、PDIP-28。[注文表](https://www.alliancememory.com/wp-content/uploads/AS6C62256-23-March-2016-rev1.2.pdf#page=12)と [DigiKey](https://www.digikey.jp/en/products/detail/alliance-memory-inc/AS6C62256-55PCN/4234592)・[Mouser](https://www.mouser.jp/ja/ProductDetail/Alliance-Memory/AS6C62256-55PCN?qs=LD2UibpCYJqgbIupMJnGTQ%3D%3D) で通常流通を確認。 |
| 4N35 | フォトトランジスター出力フォトカプラー | Commons | 2026-12-17 | [Vishay の標準品](https://www.vishay.com/docs/81181/4n35.pdf#page=1)は DIP-6。[DigiKey](https://www.digikey.com/en/products/detail/vishay-semiconductor-opto-division/4N35/1738522) で小口在庫が豊富。 |
| HM65728B | 2K語 × 8ビットのスタティックRAM | Rare | 2026-12-17 | [Matra MHS の旧資料](https://tvsat.com.pl/PDF/H/HM3E65728B_tem.pdf#page=1) と [HM3-65728BH-5 の少量出品](https://www.ebay.com/itm/325270891799)を確認。旧在庫の流通に基づき、メーカーでの終息は未確認。 |
| LB1060AB | 電話回線終端用の双方向スイッチ | Rare | 2026-12-17 | [AT&T の機能資料](https://www.casa.co.nz/semiconductors/ATT-1988-Microelectronic_Products_Selection_Guide_302p.pdf#page=54) と [Electronic Surplus](https://www.electronicsurplus.com/at-t-lb1060ab-loop-termination-switch) の小口在庫を確認。DIP-8 のメーカー図は未照合。 |
| LB1405 | 5灯LEDレベルメーター用ドライバー | Rare | 2026-12-17 | [Sanyo 旧資料](https://www.pilianidis.gr/images/sync_products/03-LB1405/03-lb1405.pdf#page=1) の DIP-16。[Assy-fe](https://assy-fe.com/producto/lb1405/) で小口在庫あり。現行生産は未確認。 |
| LM324 | 4回路オペアンプ | Commons | 2026-12-17 | [TI LM324N](https://www.ti.com/product/LM324/part-details/LM324N) は現行 PDIP-14。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM324N/277627) で小口在庫が豊富な汎用品。 |
| LM339 | 4回路差動コンパレーター | Commons | 2026-12-17 | [TI LM339N](https://www.ti.com/product/LM339/part-details/LM339N) は現行 PDIP-14。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM339N/277628) で小口在庫が豊富な汎用品。 |
| LM358 | 2回路オペアンプ | Commons | 2026-12-17 | [TI LM358P](https://www.ti.com/product/LM358/part-details/LM358P) は現行 PDIP-8。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM358P/277042) で小口在庫が豊富な汎用品。 |
| MC75108 | 2回路差動ラインレシーバー | Rare | 2026-12-17 | [Motorola 旧資料](https://bitsavers.trailing-edge.com/components/motorola/_dataBooks/1993_Motorola_Linear_Interface_ICs_Vol_2.pdf#page=311) の P 形。[Radwell](https://www.radwell.com/Brand/NXP%20SEMICONDUCTOR?CategoryId=6087&Page=12&TopCategoryId=1011) で MC75108P の保守在庫を確認。現行生産は未確認。 |
| NE555 | 単回路タイマー | Commons | 2026-12-17 | Texas Instruments NE555P、PDIP-8。[メーカーの現行表示](https://www.ti.com/product/NE555/part-details/NE555P)と [DigiKey](https://www.digikey.jp/ja/products/detail/texas-instruments/NE555P/277057)・[Mouser](https://www.mouser.jp/en/ProductDetail/Texas-Instruments/NE555P?qs=rkhjVJ6%2F3EIf4CWgjIKuKQ%3D%3D) の豊富な小口在庫を確認。 |
| SN75189A | 4回路RS-232ラインレシーバー | Normal | 2026-12-17 | [TI SN75189AN](https://www.ti.com/product/SN75189A/part-details/SN75189AN) は PDIP-14 の現行品。[Mouser](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN75189AN?qs=WzgTT80quPFHDK4qY3Pm7w%3D%3D) で小口販売を確認。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/SN75189AN/277390) は取り寄せ扱い。 |
| TDA2582 | 水平偏向回路と連携する電源制御IC | Rare | 2026-12-17 | [Philips 旧資料](https://bitsavers.trailing-edge.com/components/philips/_dataBooks/1986_IC02b_Philips_Video_and_Associated_Systems_TDA1524A_to_TEA2000.pdf#page=236) と [Radio Kölsch](https://www.lampen-ersatzteile.de/TDA2582-DIP16-Philips-IC-integrierte-Schaltung) の DIP-16 旧在庫を確認。現行生産は未確認。 |
| TL510 | ストローブ付き差動コンパレーター | Rare | 2026-12-17 | [TI の旧資料](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1984_TI_Linear_Circuits_Data_Book.pdf#page=302) と [Partstack](https://partstack.com/p/texas-instruments/tl510cp/1156932307) の小口価格、[WIN SOURCE](https://www.win-source.net/category/integrated-circuits-ics/linear/linear-comparators/rochester-electronics) の数量条件を確認。保守流通を基準とし、メーカーの終息通知は未確認。 |
| TMS3477 | CVSD方式の音声処理IC | Rare | 2026-12-17 | [TI の用途資料](https://www.ti.com/lit/ug/spru164/spru164.pdf#page=125) と [Specialty Parts](https://specialtypartsinc.com/products/1-pc-tms3477nl-ti-ic-speech-synthesizer-with-rcdg-sdip28-pin-1) の TMS3477NL 単品販売を確認。NL の外形はメーカー資料未照合。 |
| ULN2004A | 7回路ダーリントントランジスターアレイ | Normal | 2026-12-17 | [TI ULN2004AN](https://www.ti.com/product/ULN2004A/part-details/ULN2004AN) は現行 PDIP-16。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/ULN2004AN/277625) で通常の小口流通を確認。 |

## 判定の範囲

- **6264 と 62256** は [Alliance Memory の製品カタログ（PDF 24 頁）](https://www.alliancememory.com/wp-content/uploads/Alliance_Selection_Guide_Print_02122026-revised.pdf#page=24)に DIP 品があり、両販売店に小口の取り扱いがあります。旧日立品の製造継続や、端子列間隔が異なる品種の入手性までは確認していません。
- **NE555** はメーカーが生産中と明示し、両販売店で1個から入手できる主要品と判断しました。[型番ページ](../usage/parts/NE555/NE555.md)には TI の NE555P と STMicroelectronics の NE555N の両方を掲載しています。
- 販売店の表示は検索時点の参考情報です。数量、価格、納期、将来の供給、実機での置換可否は保証しません。参照した資料の版は[調査記録](../work-in-progress/2026-12-17_rarity.md)に記載しています。

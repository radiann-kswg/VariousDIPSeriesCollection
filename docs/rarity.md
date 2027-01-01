# 汎用 DIP のレア度

世界的にほぼすべての人が入手できる場合は、在庫・価格・相場の制約で評価します。生産停止中または再入荷未定では N+・R+・SR+・UR を使います。一部の個人・法人しか入手できない場合は供給状態を問わず LU、世界的に誰も入手できない廃盤は XU です。根拠不足は保留します。[全件の再査定記録](../work-in-progress/2027-01-01_world-rarity.md)を参照してください。

[型番一覧](../usage/index.md) · [11区分の判定基準](../AGENTS.md#レア度の調べ方)

レア度は、国際的に誰がどの条件で対象品を注文できるかを表します。特定メーカーの旧品、速度記号、刻印やロットを指定した場合の希少性は別に判断します。

## 未判定と機能不明

| JSON の値 | 一覧と型番ページの表示 | 適用条件 |
|---|---|---|
| `"Rarity": ""` | 未判定 | 入手性の査定が済んでいない。 |
| `"Rarity": null` | Unknown(-) | 機能の裏付けが取れず、査定対象を定められない。公開マスターでは `Verified: false` の場合に限る。 |

どちらも11区分の集計と購入計画の分類から外します。型番の索引にしか載っていない場合も、機能が不明な間は高いレア度を付けません。機能を確認したら入手性を調べ、調査中は空文字に戻します。JSON では `Rarity` キーを必ず書き、表示用の文字列は保存しません。

## 判定表

記憶器の 9 型番（6264・62256・27C010・27C020・27C040・27C080・27C128・27C256・27C512）の判定は、2027-01-01 に [MemoryDIPSeriesCollection](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/docs/rarity.md) へ移しました。

[2026-12-30 の照合記録](../work-in-progress/2026-12-31_rarity.md)に基づき、SN75161B・SN75188・SN75ALS161 の行を更新しました。日付は販売条件の参照日です。

[分野別の調査記録](../work-in-progress/2026-12-17_dip-reference.md)に候補を探した一覧、照合した資料の版とページを記載しています。終了判定の対象は各行に示した製品です。別メーカー、速度、外形の扱いは個別に確認してください。

| 汎用型番 | 機能 | レア度 | 判定日 | 調べた DIP 品と根拠 |
|---|---|---|---|---|
| 6116 | 2K語 × 8ビットの非同期SRAM | Rare | 2026-12-17 | [Renesas 6116SA15TPG](https://www.renesas.com/en/document/dst/6116sala-data-sheet?r=13278#page=11)（DIP-24）。15 ns 品は販売店で終息表示。[Jameco の 70 ns 品](https://www.jameco.com/z/6116P-70-HITACHI-IC-6116P-70-CMOS-SRAM-16-384-Bit-2Kx8-70-ns_242675.html) など保守流通を基準とした。系列全体の終息は未確認。 [DigiKey](https://www.digikey.com/en/products/detail/renesas-electronics-corporation/6116SA15TPG/2008361) |
| 8214 | 8段階割込み優先度コントローラ | Rare | 2026-12-29 | [Intel資料](https://pulsar-cad.com/datasheets/56/05/00000000556.pdf#page=1) のDIP-24。 [若松通商 P8214](https://wakamatsu.biz/products/detail/455926) と [サンエレクトロ NEC μPB8214C](https://www.sun-elle.com/esp/prd2001_82140.html) の専門店小口販売を根拠とする。メーカー終息通知は未確認。 |
| 8216 | 4ビット非反転双方向バス送受信器（3ステート出力） | Rare | 2026-12-30 | [Intel資料](https://pulsar-cad.com/datasheets/59/05/00000000559.pdf#page=1)（DIP-16）、[NEC μPB8216C/D](https://www.retrodocs.fr/wp-content/uploads/pdf/Nec-PB8216.pdf#page=4)（PDIP/CDIP-16）、[三菱 M5L8216P](https://www.bitsavers.org/components/mitsubishi/_dataBooks/1985_Mitsubishi_Microprocessors_And_Peripheral_Circuits.pdf#page=50)（DIP-16）。[若松 NEC C](https://wakamatsu.biz/products/detail/456503)・[NEC D](https://wakamatsu.biz/products/detail/456504)・[三菱 P](https://wakamatsu.biz/products/detail/456405)の専門店小口販売に基づく。Intel刻印品の個人小口供給とメーカー終息通知は別に確認する。 |
| 4N35 | フォトトランジスター出力フォトカプラー | Commons | 2026-12-17 | [Vishay の標準品](https://www.vishay.com/docs/81181/4n35.pdf#page=1)は DIP-6。[DigiKey](https://www.digikey.com/en/products/detail/vishay-semiconductor-opto-division/4N35/1738522) で小口在庫が豊富。 |
| 4N36 | ベース端子付きフォトトランジスター出力フォトカプラー | Normal | 2026-12-17 | [Vishay 4N36](https://www.vishay.com/docs/81181/4n35.pdf#page=1)（DIP-6）。標準 DIP の小口在庫あり。メーカーの供給状態は未照合。 [DigiKey](https://www.digikey.com/en/products/detail/vishay-semiconductor-opto-division/4N36/1738523) |
| 4N37 | ベース端子付きフォトトランジスター出力フォトカプラー | Normal | 2026-12-17 | [Vishay 4N37](https://www.vishay.com/docs/81181/4n35.pdf#page=1)（DIP-6）。標準 DIP の小口在庫あり。メーカーの供給状態は未照合。 [DigiKey](https://www.digikey.com/en/products/detail/vishay-semiconductor-opto-division/4N37/1738524) |
| AM9511A | 16/32ビット固定小数点・32ビット浮動小数点算術演算プロセッサ | Rare | 2026-12-29 | [AMD 1987年資料](https://bitsavers.trailing-edge.com/components/amd/_dataBooks/1987_AMD_MOS_Microprocessors_and_Peripherals_Data_Book.pdf#page=21) のAM9511A-4DC（CDIP-24）。[eBay AMD表記の中古品](https://www.ebay.com/itm/355514453005) で日本向け小口販売を確認。 [国内店](https://store.shopping.yahoo.co.jp/orangepicoshop/pico-i-092.html) は欠品。専門流通中心、メーカー終息通知未確認。 |
| HM65728B | 2K語 × 8ビットのスタティックRAM | Rare | 2026-12-17 | [Matra MHS の旧資料](https://tvsat.com.pl/PDF/H/HM3E65728B_tem.pdf#page=1) と [HM3-65728BH-5 の少量出品](https://www.ebay.com/itm/325270891799)を確認。旧在庫の流通に基づき、メーカーでの終息は未確認。 |
| LB1060AB | 電話回線終端用の双方向スイッチ | Rare | 2026-12-17 | [AT&T の機能資料](https://www.casa.co.nz/semiconductors/ATT-1988-Microelectronic_Products_Selection_Guide_302p.pdf#page=54) と [Electronic Surplus](https://www.electronicsurplus.com/at-t-lb1060ab-loop-termination-switch) の小口在庫を確認。DIP-8 のメーカー図は未照合。 |
| LB1405 | 5灯LEDレベルメーター用ドライバー | Rare | 2026-12-17 | [Sanyo 旧資料](https://www.pilianidis.gr/images/sync_products/03-LB1405/03-lb1405.pdf#page=1) の DIP-16。[Assy-fe](https://assy-fe.com/producto/lb1405/) で小口在庫あり。現行生産は未確認。 |
| LM13700 | バッファー付き2回路トランスコンダクタンスアンプ | Abolition(R+) | 2026-12-17 | [TI LM13700N/NOPB](https://www.ti.com/lit/ds/symlink/lm13700.pdf#page=1)（DIP-16）。[TI 終了通知 20210505000.3](https://www.mouser.com/PCN/Texas_Instruments_PCN20210505000_2021051212340278.pdf#page=3) の対象。表面実装品は別扱い。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM13700N-NOPB/228996) |
| LM2901 | 4回路差動コンパレーター | Normal | 2026-12-17 | [TI LM2901N](https://www.ti.com/lit/ds/symlink/lm2901.pdf#page=28)（DIP-14）。注文表で現行。通常の小口在庫あり。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM2901N/277626) |
| LM2903 | 2回路差動コンパレーター | Commons | 2026-12-17 | [TI LM2903P](https://www.ti.com/lit/ds/symlink/lm2903.pdf#page=24)（DIP-8）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM2903P/372786) |
| LM2904 | 2回路オペアンプ | Normal | 2026-12-17 | [TI LM2904P](https://www.ti.com/lit/ds/symlink/lm2904.pdf#page=36)（DIP-8）。注文表で現行。マーケットプレイスに小口在庫あり。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM2904P/379712) |
| LM311 | ストローブ付き差動コンパレーター | Commons | 2026-12-17 | [TI LM311P](https://www.ti.com/lit/ds/symlink/lm311.pdf#page=25)（DIP-8）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM311P/277038) |
| LM318 | 高速オペアンプ | Normal | 2026-12-17 | [TI LM318P](https://www.ti.com/lit/ds/symlink/lm318.pdf#page=5)（DIP-8）。注文表で現行。マーケットプレイスに小口在庫あり。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM318P/13496871) |
| LM324 | 4回路オペアンプ | Commons | 2026-12-17 | [TI LM324N](https://www.ti.com/product/LM324/part-details/LM324N) は現行 PDIP-14。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM324N/277627) で小口在庫が豊富な汎用品。 |
| LM339 | 4回路差動コンパレーター | Commons | 2026-12-17 | [TI LM339N](https://www.ti.com/product/LM339/part-details/LM339N) は現行 PDIP-14。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM339N/277628) で小口在庫が豊富な汎用品。 |
| LM348 | 4回路オペアンプ | Normal | 2026-12-17 | [TI LM348N](https://www.ti.com/lit/ds/symlink/lm348.pdf#page=11)（DIP-14）。注文表で現行。通常の小口在庫あり。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM348N/476163) |
| LM358 | 2回路オペアンプ | Commons | 2026-12-17 | [TI LM358P](https://www.ti.com/product/LM358/part-details/LM358P) は現行 PDIP-8。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM358P/277042) で小口在庫が豊富な汎用品。 |
| LM386 | 低電圧オーディオパワーアンプ | Commons | 2026-12-17 | [TI LM386N-1/NOPB](https://www.ti.com/lit/ds/symlink/lm386.pdf#page=22)（DIP-8）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM386N-1-NOPB/6284) |
| LM3914 | 10段ドット／バー表示LEDドライバー | Abolition(R+) | 2026-12-17 | [TI LM3914N-1/NOPB](https://www.ic-components.cz/files/80/LM3914N-1-NOPB.pdf#page=25)（DIP-18）。[TI 終了通知 20171214001](https://www.mouser.com/PCN/Texas_Instruments_PCN20171214001_20171219131857164.pdf#page=2) の対象。2017年8月の注文表は外形確認に使用。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM3914N-1-NOPB/334820) |
| LM393 | 2回路差動コンパレーター | Commons | 2026-12-17 | [TI LM393P](https://www.ti.com/lit/ds/symlink/lm393.pdf#page=27)（DIP-8）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM393P/277045) |
| LM555 | 単回路タイマー | Commons | 2026-12-17 | [TI LM555CN/NOPB](https://www.ti.com/lit/ds/symlink/lm555.pdf#page=17)（DIP-8）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM555CN-NOPB/6575) |
| LM741 | 汎用オペアンプ | Commons | 2026-12-17 | [TI LM741CN/NOPB](https://www.ti.com/lit/ds/symlink/lm741.pdf#page=13)（DIP-8）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/LM741CN-NOPB/6322) |
| MAX232 | チャージポンプ内蔵RS-232送受信器（送信2・受信2） | Normal | 2026-12-17 | [TI MAX232N](https://www.ti.com/lit/ds/symlink/max232.pdf#page=13)（DIP-16）。注文表で現行。マーケットプレイスに小口在庫あり。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/MAX232N/13468392) |
| MC1488 | 4回路RS-232ラインドライバー | Abolition(R+) | 2026-12-17 | [TI MC1488N](https://www.ti.com/lit/ds/symlink/mc1488.pdf#page=8)（DIP-14）。TI の注文表は Obsolete。余剰在庫の掲載は生産継続の根拠に含めない。 [Partstack](https://partstack.com/p/texas-instruments/mc1488n/1413127425) |
| MC1489 | 4回路RS-232ラインレシーバー | Abolition(R+) | 2026-12-17 | [TI MC1489N](https://www.ti.com/lit/ds/symlink/mc1489.pdf#page=10)（DIP-14）。TI の注文表は Obsolete。販売店でも取扱終了。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/MC1489N/277051) |
| MC75108 | 2回路差動ラインレシーバー | Rare | 2026-12-17 | [Motorola 旧資料](https://bitsavers.trailing-edge.com/components/motorola/_dataBooks/1993_Motorola_Linear_Interface_ICs_Vol_2.pdf#page=311) の P 形。[Radwell](https://www.radwell.com/Brand/NXP%20SEMICONDUCTOR?CategoryId=6087&Page=12&TopCategoryId=1011) で MC75108P の保守在庫を確認。現行生産は未確認。 |
| NE5532 | 低雑音オーディオ用2回路オペアンプ | Commons | 2026-12-17 | [TI NE5532P](https://www.ti.com/lit/ds/symlink/ne5532.pdf#page=13)（DIP-8）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/NE5532P/277056) |
| NE555 | 単回路タイマー | Commons | 2026-12-17 | Texas Instruments NE555P、PDIP-8。[メーカーの現行表示](https://www.ti.com/product/NE555/part-details/NE555P)と [DigiKey](https://www.digikey.jp/ja/products/detail/texas-instruments/NE555P/277057)・[Mouser](https://www.mouser.jp/en/ProductDetail/Texas-Instruments/NE555P?qs=rkhjVJ6%2F3EIf4CWgjIKuKQ%3D%3D) の豊富な小口在庫を確認。 |
| NE556 | 2回路バイポーラタイマー | Commons | 2026-12-17 | [TI NE556N](https://www.ti.com/lit/ds/symlink/ne556.pdf#page=15)（DIP-14）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/NE556N/372495) |
| SN75188 | 4回路RS-232ラインドライバー | Normal | 2026-12-30 | TI SN75188N PDIP-14、SLLS094C 注文表 Active / Production。Mouser 1個から、1,016個・¥222.6（検索抜粋）。 [SLLS094C PDF p.8](https://www.ti.com/lit/ds/symlink/sn75188.pdf#page=8)・[Mouser](https://www.mouser.jp/en/ProductDetail/Texas-Instruments/SN75188N?qs=HE9hdJajmer8F9deQZgjCQ%3D%3D) |
| SN75189A | 4回路RS-232ラインレシーバー | Normal | 2026-12-17 | [TI SN75189AN](https://www.ti.com/product/SN75189A/part-details/SN75189AN) は PDIP-14 の現行品。[Mouser](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN75189AN?qs=WzgTT80quPFHDK4qY3Pm7w%3D%3D) で小口販売を確認。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/SN75189AN/277390) は取り寄せ扱い。 |
| TDA2582 | 水平偏向回路と連携する電源制御IC | Rare | 2026-12-17 | [Philips 旧資料](https://bitsavers.trailing-edge.com/components/philips/_dataBooks/1986_IC02b_Philips_Video_and_Associated_Systems_TDA1524A_to_TEA2000.pdf#page=236) と [Radio Kölsch](https://www.lampen-ersatzteile.de/TDA2582-DIP16-Philips-IC-integrierte-Schaltung) の DIP-16 旧在庫を確認。現行生産は未確認。 |
| TL071 | 低雑音FET入力オペアンプ | Normal | 2026-12-17 | [TI TL071CP](https://www.ti.com/lit/ds/symlink/tl071.pdf#page=36)（DIP-8）。注文表で現行。Rochester Electronics 経由の小口在庫あり。 [DigiKey](https://www.digikey.com/en/products/detail/rochester-electronics-llc/TL071CP/13490101) |
| TL072 | 低雑音FET入力2回路オペアンプ | Normal | 2026-12-30 | [TI TL072CP](https://www.ti.com/product/ja-jp/TL072/part-details/TL072CP) の現行表示と [千石電商](https://www.sengoku.co.jp/mod/sgk_cart/detail.php?code=5ARW-4FGA) の DIP-8・1個からの販売表示を確認。前回の1店の入荷待ちを国内全体に適用しない。実在庫は未照合。 |
| TL510 | ストローブ付き差動コンパレーター | Rare | 2026-12-17 | [TI の旧資料](https://bitsavers.trailing-edge.com/components/ti/_dataBooks/1984_TI_Linear_Circuits_Data_Book.pdf#page=302) と [Partstack](https://partstack.com/p/texas-instruments/tl510cp/1156932307) の小口価格、[WIN SOURCE](https://www.win-source.net/category/integrated-circuits-ics/linear/linear-comparators/rochester-electronics) の数量条件を確認。保守流通を基準とし、メーカーの終息通知は未確認。 |
| TLC555 | 単回路CMOSタイマー | Commons | 2026-12-17 | [TI TLC555CP](https://www.ti.com/lit/ds/symlink/tlc555.pdf#page=29)（DIP-8）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/TLC555CP/277502) |
| TLC556 | 2回路CMOSタイマー | Normal | 2026-12-17 | [TI TLC556CN](https://www.ti.com/lit/ds/symlink/tlc556.pdf#page=22)（DIP-14）。注文表で現行。通常の小口在庫あり。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/TLC556CN/277504) |
| TMS3477 | CVSD方式の音声処理IC | Rare | 2026-12-17 | [TI の用途資料](https://www.ti.com/lit/ug/spru164/spru164.pdf#page=125) と [Specialty Parts](https://specialtypartsinc.com/products/1-pc-tms3477nl-ti-ic-speech-synthesizer-with-rcdg-sdip28-pin-1) の TMS3477NL 単品販売を確認。NL の外形はメーカー資料未照合。 |
| ULN2002A | PMOS駆動用7回路ダーリントントランジスターアレイ | Normal | 2026-12-17 | [TI ULN2002AN](https://www.ti.com/lit/ds/symlink/uln2002a.pdf#page=23)（DIP-16）。注文表で現行。TI 品は取り寄せ。[ST の DIP-16](https://www.digikey.com/en/products/detail/stmicroelectronics/ULN2002A/599600) に小口在庫あり。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/ULN2002AN/1912613) |
| ULN2003A | クランプダイオード付き7回路ダーリントントランジスターアレイ | Commons | 2026-12-17 | [TI ULN2003AN](https://www.ti.com/lit/ds/symlink/uln2003a.pdf#page=23)（DIP-16）。注文表で現行。小口在庫が豊富な主要品。 [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/ULN2003AN/277624) |
| ULN2004A | 7回路ダーリントントランジスターアレイ | Normal | 2026-12-17 | [TI ULN2004AN](https://www.ti.com/product/ULN2004A/part-details/ULN2004AN) は現行 PDIP-16。[DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/ULN2004AN/277625) で通常の小口流通を確認。 |
| ULN2803A | クランプダイオード付き8回路ダーリントントランジスターアレイ | Commons | 2026-12-17 | [STMicroelectronics ULN2803A](https://www.st.com/resource/en/datasheet/uln2803a.pdf#page=1)（DIP-18）。DIP-18 の小口在庫が豊富。 [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/ULN2803A/599591) |
| Z8441 | Z80用2チャネルシリアルI/O（SIO/1） | Rare | 2026-12-17 | [Zilog Z0844104PSC](https://bitsavers.trailing-edge.com/components/zilog/_dataBooks/1992_Zilog_Microprocessors_and_Peripherals.pdf#page=1314)（DIP-40）。旧品の単品出品を確認。メーカーの終了通知は未照合。 [eBay](https://www.ebay.com/itm/168916019059) |
| Z84C20 | Z80用2ポートパラレルI/O（PIO） | Abolition(R+) | 2026-12-30 | [Zilog ZAC23-0047](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5752/ZAC23-0047%E2%80%93EOL-LTB.pdf#page=2) で Z84C2006PEG・08PEG・10PEG の PDIP-40 が終了。最終受注は2024-01-30。[流通側の終了表示](https://www.digikey.in/en/products/detail/zilog/Z84C2006PEG/929207)も一致。旧 PEC 品の終了日とは区別。 |
| Z84C30 | Z80用4チャネルカウンター／タイマー（CTC） | Abolition(R+) | 2026-12-17 | [Zilog Z84C3006PEC](https://bitsavers.trailing-edge.com/components/zilog/_dataBooks/1992_Zilog_Microprocessors_and_Peripherals.pdf#page=86)（DIP-28）。PEC は販売店で終息表示。同系列の [Zilog 終了通知 ZAC25-0031](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6596/PCN_ZAC25-0031.pdf#page=1) は Z84C3006PEG などが対象。 [DigiKey](https://www.digikey.com/en/products/detail/zilog/Z84C3006PEC/305474) |

## 判定の範囲

- **NE555** はメーカーが生産中と明示し、両販売店で1個から入手できる主要品と判断しました。[型番ページ](../usage/parts/NE555/NE555.md)には TI の NE555P と STMicroelectronics の NE555N の両方を掲載しています。
- 販売店の表示は検索時点の参考情報です。数量、価格、納期、将来の供給、実機での置換可否は保証しません。参照した資料の版は[調査記録](../work-in-progress/2026-12-17_rarity.md)に記載しています。

## IEEE インターフェース（2026-12-19）

GPIB・BTL・10BASE-T の DIP 10件を査定しました。型番ごとの[今回の調査記録](../work-in-progress/2026-12-19_ieee-interface-dip.md)を参照してください。旧メーカー注文表でDIP品の終了を確認し、通常の小口流通も確認できなかった `SN75162B` は ManiacRare(SSR) とし、表面実装品の供給は混ぜていません。

| 汎用型番 | 機能 | レア度 | 調査日 | 調べた DIP 品と流通の根拠 |
|---|---|---|---|---|
| SN75160B | IEEE 488（GPIB）のデータ線 DIO1～DIO8 用8チャネル送受信器 | Normal | 2026-12-19 | [`SN75160BN`](https://www.ti.com/lit/ds/symlink/sn75160b.pdf#page=11)（DIP-20）。TI の注文表では Active。マルツで1個から注文できる取り寄せ表示（DigiKey 上流在庫）。 [マルツ](https://www.marutsu.co.jp/pc/i/14246594/) |
| SN75161B | 単一コントローラ構成のGPIB管理・ハンドシェイク線用8チャネル送受信器 | Normal | 2026-12-30 | TI SN75161BN PDIP-20、SLLS005B 注文表 Active / Production。Mouser 1個から、569個・$6.13（検索抜粋）。 [SLLS005B PDF p.14](https://www.ti.com/lit/ds/symlink/sn75161b.pdf#page=14)・[Mouser](https://www.mouser.com/en/c/semiconductors/logic-ics/bus-transceivers/?package+%2F+case=PDIP-20&packaging=Tube) |
| SN75162B | 複数コントローラ構成のGPIB管理・ハンドシェイク線用8チャネル送受信器 | ManiacRare(SSR) | 2026-12-19 | [`SN75162BN`](https://datasheet.octopart.com/SN75161BN-Texas-Instruments-datasheet-10256019.pdf#page=14)（DIP-22）。メーカー旧注文表で BN は終了。専門店には問い合わせ扱いの手がかりがあるが、日本の個人向け確定小口在庫は未確認。 [TI 旧注文表](https://datasheet.octopart.com/SN75161BN-Texas-Instruments-datasheet-10256019.pdf#page=14) |
| SN75ALS056 | IEEE 896系の用途に対応する8チャネルBTLバス送受信器 | Rare | 2026-12-19 | [`SN75ALS056N`](https://www.ti.com/lit/ds/symlink/sn75als056.pdf#page=1)（DIP-20）。Rochester の保守在庫の検索表示あり。国内向け注文可否とメーカーのN品終了通知は未確認。 [Findchips](https://www.findchips.com/search/SN75ALS056N) |
| SN75ALS057 | IEEE 896系の用途に対応する4チャネルBTLバス送受信器 | Rare | 2026-12-19 | [`SN75ALS057N`](https://www.ti.com/lit/ds/symlink/sn75als056.pdf#page=1)（DIP-20）。DigiKey 米国は Obsolete 表示と Rochester の出品を併記。販売店表示とメーカー終了通知を分け、後者と日本向け条件は未確認。 [DigiKey米国](https://www.digikey.com/en/products/detail/texas-instruments/SN75ALS057N/13525102) |
| SN75ALS160 | GPIBデータ線用8チャネル送受信器（ALS） | Normal+ | 2026-12-19 | [`SN75ALS160N`](https://www.ti.com/lit/ds/symlink/sn75als160.pdf#page=11)（DIP-20）。TI の注文表では Active。販売ページはあるが、日本向け即納小口は未確認。 [TI製品ページ](https://www.ti.com/product/SN75ALS160/part-details/SN75ALS160N) |
| SN75ALS161 | 単一コントローラ構成のGPIB管理・ハンドシェイク線用8チャネル送受信器（ALS） | Normal | 2026-12-30 | TI SN75ALS161N PDIP-20、SLLS019F 注文表 Active / Production。Mouser 1個から、77個・$17.43（検索抜粋）。 [SLLS019F PDF p.14](https://www.ti.com/lit/ds/symlink/sn75als161.pdf#page=14)・[Mouser](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN75ALS161N?qs=q81XD9WTF%252BIhiZREHdtVTw%3D%3D) |
| ENC28J60 | SPIで接続する10BASE-T Ethernetコントローラ（MAC・PHY内蔵） | Normal | 2026-12-19 | [`ENC28J60-I/SP`](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/39662e.pdf#page=99)（DIP-28）。日本向けの複数の通常流通店に SPDIP の小口取り扱い。 [DigiKey日本](https://www.digikey.jp/ja/products/detail/microchip-technology/ENC28J60-I-SP/1680061)・[マルツ](https://www.marutsu.co.jp/pc/i/12510850/) |
| TMS9914A | トーカ・リスナ・コントローラ機能を持つGPIB制御IC | Rare | 2026-12-19 | [`TMS9914ANL`](https://bitsavers.trailing-edge.com/components/ti/TMS9900/TMS9914A_General_Purpose_Interface_Bus_Controller_Data_Manual_Dec82.pdf#page=52)（DIP-40）。国内専門店に少数残り、個人出品も確認。メーカーの終了通知と出荷ロットは未確認。 [若松通商](https://wakamatsu.biz/products/detail/412134)・[メルカリ](https://jp.mercari.com/item/m28971070969) |
| UPD7210 | 外付けバス送受信器を使うGPIB制御IC | Rare | 2026-12-19 | [`uPD7210C`](https://ardent-tool.com/datasheets/NEC_uPD7210.pdf#page=1)（DIP-40）。国内専門店に小口在庫表示（調査時143個・税込1,280円）。通常の主要流通ではなく専門店経由を確認。メーカー終了通知は未確認。 [部品屋](https://www.buhieen.com/view/item/000000001094) |

## 2026-12-30 の初回査定（JST）

Intel の4件は海外の専門・余剰流通に基づく暫定評価です。終息と日本への配送は未確認です。

| 汎用型番 | 機能 | レア度 | 調査日 | 調べた DIP 品と流通の根拠 |
|---|---|---|---|---|
| 8205 | 3入力8出力バイナリデコーダ | Rare | 2026-12-30 | Intel P8205 PDIP-16、OEO 3個・€2.75（検索抜粋）。専門・余剰流通。生産終了は未確定。 日本向け小口は未確認のため暫定。 [Intel 98-153D PDF p.246](https://bitsavers.trailing-edge.com/components/intel/MCS80/98-153D__MCS-80_Users_Manual_Oct77.pdf#page=246)・[OEO](https://www.oeo-bv.nl/ics/drivers_recievers-interfaces/20822-p8205.html) |
| 8212 | 3状態出力付き8ビット入出力ポート | Rare | 2026-12-30 | Intel P8212 DIP-24、Poeller 7個・$11.29。Jameco はメーカー無指定（検索抜粋）。専門・余剰流通。生産終了は未確定。 日本向け小口は未確認のため暫定。 [Intel 98-153D PDF p.252/261](https://bitsavers.trailing-edge.com/components/intel/MCS80/98-153D__MCS-80_Users_Manual_Oct77.pdf#page=252)・[Poeller](https://poellertechnologies.com/product/part-number-p8212/)・[Jameco](https://www.jameco.com/z/8212-Major-Brands-8212-8-Bit-Input-Output-Port-with-3-State-Output-Buffers-DIP-24_52468.html) |
| 8228 | 8080A用システムコントローラ兼バスドライバ | Rare | 2026-12-30 | Intel D8228 DIP-28、OEO 1個・€6（検索抜粋）。専門・余剰流通。生産終了は未確定。 日本向け小口は未確認のため暫定。 [Intel 98-153D PDF p.119](https://bitsavers.trailing-edge.com/components/intel/MCS80/98-153D__MCS-80_Users_Manual_Oct77.pdf#page=119)・[OEO](https://www.oeo-bv.nl/ics/geheugen-ram/21661-8228-keramisch.html) |
| 8238 | 8080A用システムコントローラ兼バスドライバ（書込み信号先行） | Rare | 2026-12-30 | Intel D8238 DIP、eBay 10個・$5.95。端子数は資料で確認（検索抜粋）。専門・余剰流通。生産終了は未確定。 日本向け小口は未確認のため暫定。 [Intel 98-153D PDF p.119](https://bitsavers.trailing-edge.com/components/intel/MCS80/98-153D__MCS-80_Users_Manual_Oct77.pdf#page=119)・[eBay](https://www.ebay.com/itm/336827883706) |
| LTV-851 | 高耐圧フォトトランジスター出力フォトカプラー | Normal | 2026-12-30 | LITE-ON DIP-4。DigiKey Active 937個、Mouser 957個、各1個から $1.11（検索抜粋）。 [LITE-ON BNS-OD-C131/A4 Rev.C p.2](https://datasheet.octopart.com/LTV-851-Lite-On-datasheet-137081480.pdf#page=2)・[DigiKey](https://www.digikey.com/en/products/detail/liteon/LTV-851/3199524)・[Mouser](https://www.mouser.com/en/ProductDetail/LITEON/LTV-851?qs=UthHEQd%2FUBA8sLU1Lw%252B7dw%3D%3D) |

## 2026-12-31 の初回査定（JST）

[照合記録](../work-in-progress/2026-12-31_scarcity.md)に基づく評価です。機能は対象品の識別用で、公開マスターの資料照合状態は維持しています。

| 汎用型番 | 機能 | レア度 | 調査日 | 調べた DIP 品と流通の根拠 |
|---|---|---|---|---|
| M50442 | 画面表示・PLL用マイクロコンピュータ | ManiacRare(SSR) | 2026-12-31 | 三菱電機 M50442-XXXSP は画面表示・PLL用42ピン縮小DIL。-529SP は国内見積20個、-505SP は別マスクで要照会135個。小口即売の裏付けがなく専門調達に限られる。数量の記載があるためUR以上は見送り。 [三菱電機技報 60巻9号 1986年9月 67(659)頁・PDF 73頁（検索抜粋）](https://www.giho.mitsubishielectric.co.jp/giho/pdf/1986/8609.pdf#page=73)・[国内の見積欄（検索抜粋）](https://www.tohri.co.jp/cgi/oyamada7j_cojp.cgi?aa=ICM)・[1SourceComponents（検索抜粋）](https://www.1sourcecomponents.com/partinfo/M50442.htm) |
| M51387 | CRT用RGB増幅器 | Rare | 2026-12-31 | 三菱電機 M51387P はCRT用RGB 3ch増幅器（30P4）。eBay は三菱 DIP30 7個表示・16.51 USD。国内にDIP30 38個の照会欄があるが小口流通に含めず。 [三菱電機 M51387P 2-906頁・PDF 1頁、版不明](https://www.kontest.ru/datasheet/mitsubishi/m51387p.pdf#page=1)・[eBay（検索抜粋）](https://www.ebay.com/itm/407268767156)・[国内在庫照会](https://www.tohri.co.jp/cgi/oyamada5_cojp.cgi?aa=M) |

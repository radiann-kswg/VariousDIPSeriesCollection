# 汎用 DIP の同機能品を探すための資料調査（2026-12-17）

公開カタログを機能別に広げ、番号から具体的な DIP 注文型番を引けるようにした。英語版 Wikipedia の一覧と関連項目は候補の検索に使用した。以下にはメーカー資料で機能と外形を照合できた品種を掲載する。各表は分野別の抜粋で、記事の全項目や同一仕様の代替品の一覧ではない。

[レア度判定表](../docs/rarity.md)の同じ汎用型番の行に、メーカーの状態と小口流通の根拠を記載した。PDF は [出典 JSON](../datasheets/various_dip_sources.json) の SHA-256 と組にして扱う。

## オペアンプ、コンパレーター、表示、タイマー

[LM 系列の一覧](https://en.wikipedia.org/wiki/List_of_LM-series_integrated_circuits)と[リニア IC 一覧](https://en.wikipedia.org/wiki/List_of_linear_integrated_circuits)から増幅器、比較器、表示ドライバーとタイマーを選定した。[555 の派生品](https://en.wikipedia.org/wiki/555_timer_IC)と [NE5532](https://en.wikipedia.org/wiki/NE5532) も参照し、TL07x と TLC 系は TI の同機能品から補った。

LM13700 の旧 DIP 実型番は [TI 終了通知 20210505000.3 の3頁](https://www.mouser.com/PCN/Texas_Instruments_PCN20210505000_2021051212340278.pdf#page=3) で確認した。LM3914 は [TI 終了通知 20171214001 の2頁](https://www.mouser.com/PCN/Texas_Instruments_PCN20171214001_20171219131857164.pdf#page=2) を旧注文表より優先した。

| 汎用型番 | 機能 | レア度 | 実型番と外形 | 資料番号と版 | PDF 頁 | 参照日 |
|---|---|---|---|---|---|---|
| [LM311](../usage/parts/LM311/LM311.md) | ストローブ付き差動コンパレーター | Commons | TI LM311P · DIP-8 | SLCS007K · Rev. K, 2017-03 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm311.pdf#page=1)、[25](https://www.ti.com/lit/ds/symlink/lm311.pdf#page=25) | 2026-12-17 |
| [LM393](../usage/parts/LM393/LM393.md) | 2回路差動コンパレーター | Commons | TI LM393P · DIP-8 | SLCS005AH · Rev. AH, 2025-04 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm393.pdf#page=1)、[27](https://www.ti.com/lit/ds/symlink/lm393.pdf#page=27) | 2026-12-17 |
| [LM2903](../usage/parts/LM2903/LM2903.md) | 2回路差動コンパレーター | Commons | TI LM2903P · DIP-8 | SLCS005AH · Rev. AH, 2025-04 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm2903.pdf#page=1)、[24](https://www.ti.com/lit/ds/symlink/lm2903.pdf#page=24) | 2026-12-17 |
| [LM2901](../usage/parts/LM2901/LM2901.md) | 4回路差動コンパレーター | Normal | TI LM2901N · DIP-14 | SLCS006Z · Rev. Z, 2025-05 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm2901.pdf#page=1)、[28](https://www.ti.com/lit/ds/symlink/lm2901.pdf#page=28) | 2026-12-17 |
| [LM2904](../usage/parts/LM2904/LM2904.md) | 2回路オペアンプ | Normal | TI LM2904P · DIP-8 | SLOS068AB · Rev. AB, 2024-10 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm2904.pdf#page=1)、[36](https://www.ti.com/lit/ds/symlink/lm2904.pdf#page=36) | 2026-12-17 |
| [LM741](../usage/parts/LM741/LM741.md) | 汎用オペアンプ | Commons | TI LM741CN/NOPB · DIP-8 | SNOSC25D · Rev. D, 2015-10 / Package Option Addendum 2025-11-10 | [1](https://www.ti.com/lit/ds/symlink/lm741.pdf#page=1)、[13](https://www.ti.com/lit/ds/symlink/lm741.pdf#page=13) | 2026-12-17 |
| [LM348](../usage/parts/LM348/LM348.md) | 4回路オペアンプ | Normal | TI LM348N · DIP-14 | SLOS058D · Rev. D, 2026-12 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm348.pdf#page=1)、[11](https://www.ti.com/lit/ds/symlink/lm348.pdf#page=11) | 2026-12-17 |
| [LM386](../usage/parts/LM386/LM386.md) | 低電圧オーディオパワーアンプ | Commons | TI LM386N-1/NOPB · DIP-8 | SNAS545D · Rev. D, 2023-08 / Package Option Addendum 2025-11-09 | [1](https://www.ti.com/lit/ds/symlink/lm386.pdf#page=1)、[22](https://www.ti.com/lit/ds/symlink/lm386.pdf#page=22) | 2026-12-17 |
| [LM318](../usage/parts/LM318/LM318.md) | 高速オペアンプ | Normal | TI LM318P · DIP-8 | SLOS063B · Rev. B, 2002-12 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/lm318.pdf#page=1)、[5](https://www.ti.com/lit/ds/symlink/lm318.pdf#page=5) | 2026-12-17 |
| [NE5532](../usage/parts/NE5532/NE5532.md) | 低雑音オーディオ用2回路オペアンプ | Commons | TI NE5532P · DIP-8 | SLOS075K · Rev. K, 2025-12 / Package Option Addendum 2026-12-05 | [1](https://www.ti.com/lit/ds/symlink/ne5532.pdf#page=1)、[13](https://www.ti.com/lit/ds/symlink/ne5532.pdf#page=13) | 2026-12-17 |
| [TL071](../usage/parts/TL071/TL071.md) | 低雑音FET入力オペアンプ | Normal | TI TL071CP · DIP-8 | SLOS080W · Rev. W, 2025-07 / Package Option Addendum 2026-12-12 | [1](https://www.ti.com/lit/ds/symlink/tl071.pdf#page=1)、[36](https://www.ti.com/lit/ds/symlink/tl071.pdf#page=36) | 2026-12-17 |
| [TL072](../usage/parts/TL072/TL072.md) | 低雑音FET入力2回路オペアンプ | Normal+ | TI TL072CP · DIP-8 | SLOS080W · Rev. W, 2025-07 / Package Option Addendum 2026-12-12 | [1](https://www.ti.com/lit/ds/symlink/tl072.pdf#page=1)、[38](https://www.ti.com/lit/ds/symlink/tl072.pdf#page=38) | 2026-12-17 |
| [LM13700](../usage/parts/LM13700/LM13700.md) | バッファー付き2回路トランスコンダクタンスアンプ | Abolition(R+) | TI LM13700N/NOPB · DIP-16 | SNOSBW2F · Rev. F, 2015-11 | [1](https://www.ti.com/lit/ds/symlink/lm13700.pdf#page=1) | 2026-12-17 |
| [LM3914](../usage/parts/LM3914/LM3914.md) | 10段ドット／バー表示LEDドライバー | Abolition(R+) | TI LM3914N-1/NOPB · DIP-18 | SNVS761B · Rev. B, 2013-03 / Package Option Addendum 2017-08-23 | [1](https://www.ic-components.cz/files/80/LM3914N-1-NOPB.pdf#page=1)、[25](https://www.ic-components.cz/files/80/LM3914N-1-NOPB.pdf#page=25) | 2026-12-17 |
| [NE556](../usage/parts/NE556/NE556.md) | 2回路バイポーラタイマー | Commons | TI NE556N · DIP-14 | SLFS023I · Rev. I, 2025-03 / Package Option Addendum 2026-09-18 | [1](https://www.ti.com/lit/ds/symlink/ne556.pdf#page=1)、[15](https://www.ti.com/lit/ds/symlink/ne556.pdf#page=15) | 2026-12-17 |
| [TLC555](../usage/parts/TLC555/TLC555.md) | 単回路CMOSタイマー | Commons | TI TLC555CP · DIP-8 | SLFS043K · Rev. K, 2026-01 / Package Option Addendum 2026-09-18 | [1](https://www.ti.com/lit/ds/symlink/tlc555.pdf#page=1)、[29](https://www.ti.com/lit/ds/symlink/tlc555.pdf#page=29) | 2026-12-17 |
| [TLC556](../usage/parts/TLC556/TLC556.md) | 2回路CMOSタイマー | Normal | TI TLC556CN · DIP-14 | SLFS047D · Rev. D, 2026-03 / Package Option Addendum 2026-12-09 | [1](https://www.ti.com/lit/ds/symlink/tlc556.pdf#page=1)、[22](https://www.ti.com/lit/ds/symlink/tlc556.pdf#page=22) | 2026-12-17 |
| [LM555](../usage/parts/LM555/LM555.md) | 単回路タイマー | Commons | TI LM555CN/NOPB · DIP-8 | SNAS548D · Rev. D, 2015-01 / Package Option Addendum 2025-11-10 | [1](https://www.ti.com/lit/ds/symlink/lm555.pdf#page=1)、[17](https://www.ti.com/lit/ds/symlink/lm555.pdf#page=17) | 2026-12-17 |

## 検証

- メーカー資料の機能、注文型番、外形を目視照合した。資料の読解には kicad-happy のデータシート照合手順を使い、公開範囲と未照合表示は code-review の手順で点検した。
- `python scripts/sync_collection.py --apply` で分類別 JSON、資料目次と型番ページを更新した。
- `python scripts/check_overview.py` と `python scripts/sync_collection.py` でマスターの形式と再生成結果が一致した。
- `python scripts/check_datasheet_sources.py --cached --check-pages` で資料の SHA-256 と参照ページ範囲を確認した。
- `python -m unittest discover -s scripts` と `git diff --check` が合格した。

## 残課題

未照合の品種は資料と入手経路が確認できた段階で再判定する。販売店の即納可否は変動する。電気的な置換と実機動作は未検証。

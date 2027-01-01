<a href="https://github.com/radiann-kswg/LustrousTechnica_Instrument"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/LustrousTechnica-Instrument-light.svg"><img src="docs/brand/LustrousTechnica-Instrument.svg" alt="LustrousTechnica Instrument" width="64" align="right"></picture></a>

# VariousDIPSeriesCollection

**タイマー、インターフェース、アナログ、CPU の周辺など、74 系・4000 系に入らない DIP パッケージの IC を、汎用型番ひとつから調べられる収集データベース。** 機能、メーカー資料で確かめた実型番と外形、小口での入手のしやすさ（レア度）、回路の中身を、同じ番号でつなぎます。**[型番一覧を開く](usage/index.md)**

![汎用型番ひとつから、型番一覧・型番ごとの頁・外形の照合・入手しやすさ・資料・回路の中身の 6 つへ同じ番号でたどれる](docs/design/images/collection_paths.png)

## どこから調べるか

| 目的 | 入口 |
|---|---|
| 型番や機能で探す | [型番別ページの一覧](usage/index.md) · [分類別 JSON](overview/categories/) · [マスター](overview/various_dip_series_ic_overview.json) |
| 実型番と外形を照合する | [照合手順](usage/checklist.md) · [NE555 の例](usage/parts/NE555/NE555.md) |
| 入手のしやすさの根拠を見る | [レア度の判定表](docs/rarity.md) · [査定手順](docs/rarity-appraisal.md) |
| 資料の出典をたどる | [出典・版・SHA-256](datasheets/various_dip_sources.json) · [収集状況](datasheets/various_dip_series_ic_datasheet_collection_status.json) |
| 回路の中身を読む | [`structures/`](https://github.com/radiann-kswg/VariousDIPSeriesStructure)（サブモジュール VariousDIPSeriesStructure。トランジスタとブロックの組み方の図と、[型番から頁を引く表](https://github.com/radiann-kswg/VariousDIPSeriesStructure/blob/main/parts/README.md)） |
| 個人の入手履歴を付ける | [入手履歴の雛形](getstarting.example/README.md) |

> **収録状況（2027-01-01）**
>
> | 項目 | 件数 |
> |---|---|
> | 収録している汎用型番 | 68 |
> | 分類・機能・回路数・ピン数をメーカー資料で照合した型番 | 61 |
> | レア度を記入した型番 | 65 |
>
> 照合は代表品についての記録です。所持、実機動作や他社製品との互換性は対象に含みません。

[74 系との比較表](usage/compatible.md)に、Intel の周辺 IC と東欧・西欧などの対照番号をまとめました。DIP を確認した登録品と、二次資料から得た調査候補を分けています。候補は上の件数に含みません。

74 系の実品とその相当品は [7400SeriesCollection](https://github.com/radiann-kswg/7400SeriesCollection)、CMOS 4000 系の実品は [4000SeriesCollection](https://github.com/radiann-kswg/4000SeriesCollection) が対象です。このリポジトリは単独で利用できます。

## 型番の読み方

| 汎用型番 | 用途 | メーカー資料で照合した例 |
|---|---|---|
| [6116](usage/parts/6116/6116.md) | 2K語 × 8ビットの非同期SRAM | Renesas 6116SA15TPG · DIP-24 |
| [LM358](usage/parts/LM358/LM358.md) | 2回路オペアンプ | TI LM358P · DIP-8 |
| [NE555](usage/parts/NE555/NE555.md) | 単回路のバイポーラタイマー | STMicroelectronics NE555N · DIP-8 |

![NE555N は NE555 で検索し、STMicroelectronics の場合は資料18頁で N と DIP-8 を照合する](docs/design/images/collection_features.png)

[NE555 の資料](usage/parts/NE555/NE555.md)で、末尾の記号を含む実型番を確認できます。

### 同じ型番の外形を比べる

記憶器の台帳へ移した 6264 を例にします。`HM6264BLP-8L` は `6264` で探せます。型番ページでメーカー・末尾記号・外形を照合し、「注文型番と外形」のリンクから資料の該当ページを開いてください。日立の [6264](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/6264/6264.md) は、同じ28ピンでも BLP と BLSP で端子列の間隔が異なります。

![日立 HM6264BLP-8L は 600 mil、HM6264BLSP-8L は 300 mil。上面から見た比較図](docs/design/images/6264_pitch.png)

[照合手順](usage/checklist.md) · [図の読み方と出典](docs/design/images/README.md)

## まず試す

Python 3.10 以上で、リポジトリのルートから実行します。標準ライブラリだけで動きます。

```sh
python scripts/check_overview.py
```

`python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json` で双方向の参照を、`python scripts/check_comparisons.py` で比較表を検査します。表の再生成には後者に `--apply` を付けます。

公開マスターの形と並びを検査し、件数（照合済み、レア度あり）を表示します。

回路構造の資料（`structures/`）はサブモジュールです。取得していないときは次を実行します。

```sh
git submodule update --init
```

アナログ信号用 IC（A/D・D/A 変換器など）と記憶器は、[MCPAndAnalogDIPSeriesCollection](https://github.com/radiann-kswg/MCPAndAnalogDIPSeriesCollection)（`seriesMCPAndAnalog/`）と [MemoryDIPSeriesCollection](https://github.com/radiann-kswg/MemoryDIPSeriesCollection)（`seriesMemory/`）が専用の台帳です。上のコマンドで一緒に取得でき、それぞれの `structures/` まで取得するときは `--recursive` を付けます。記憶器の 9 型番（6264・62256・27C010・27C020・27C040・27C080・27C128・27C256・27C512）は 2027-01-01 に MemoryDIPSeriesCollection へ移し、[型番一覧の末尾](usage/index.md)からたどれます。オペアンプなどのアナログの分類と、6116・HM65728B はここに残しています。

## 詳しく

<details>
<summary><b>収録範囲と仕様</b></summary>

[公開マスター](overview/various_dip_series_ic_overview.json)は汎用型番ごとに1行、[出典](datasheets/various_dip_sources.json)は同じ並びでメーカー資料を実型番ごとに記録します。

| 項目 | 意味 |
|---|---|
| `PartNumber` | 汎用型番の文字列。数字は数値順、次に英数字を辞書順に並べます。半角大文字・数字・区切りのハイフンを使い、数字を含めます。 |
| `Category` · `Description` · `Description_JP` | 7400 系と共通の機能分類と、英語・日本語の機能説明です。 |
| `isDIP` · `Units` · `Pins` | DIP 品が存在する型番を `true` で収録し、代表品の回路数とピン数を記録します。 |
| `Verified` | 代表品の分類・機能・回路数・ピン数を資料で確認すると `true`。所持、実機動作や他社製品との互換性は判定の対象外です。 |
| `Rarity` | 国際的な入手性は[共通の11区分](AGENTS.md#レア度の調べ方)で表します。未判定は `""`、機能の裏付けが取れない場合は `null`（`Unknown(-)`）です。[判定と出典](docs/rarity.md)を参照してください。 |
| `FakeCaution` | 贋作注意はレア度と独立した任意の三値で、省略時も未判定です。 |

個人の記録は[入手履歴の雛形](getstarting.example/README.md)に沿って Git 管理外の `getstarting/` に置きます。公開資料の収録件数は所持数とは別です。

</details>

<details>
<summary><b>同じ用途の未入手候補を探す</b></summary>

[分野別の調査記録](work-in-progress/2026-12-17_dip-reference.md)では、英語版 Wikipedia の [LM 系列一覧](https://en.wikipedia.org/wiki/List_of_LM-series_integrated_circuits)、[リニア IC 一覧](https://en.wikipedia.org/wiki/List_of_linear_integrated_circuits)、[EPROM 型番表](https://en.wikipedia.org/wiki/EPROM)などから探した品種を、メーカー資料の該当ページと照合できます。[レア度の根拠](docs/rarity.md)には確認した DIP 品の供給状況と販売店を記載しています。

手元に入手履歴がある場合は、リポジトリ直下で次を実行します。

```sh
python scripts/list_candidates.py
```

資料照合と査定が済んだ型番から、入手履歴にある汎用型番を受領のみのものも含めて除外し、レア度・機能・実型番例を画面に表示します。台帳がない場合は処理を止めます。公開ファイル、入手履歴、購入計画は更新しません。結果を保存する場合も `getstarting/` 内に置いてください。

</details>

<details>
<summary><b>データの更新と検査</b></summary>

Python 3.10 以上を使います。リポジトリ直下で次を実行すると、公開データ、生成物、リンク、台帳の雛形を検査します。ローカル台帳がない環境ではその検査だけを省略します。

```sh
python scripts/check_overview.py
python scripts/sync_collection.py
python -m unittest discover -s scripts -v
```

マスターや出典の変更後は `python scripts/sync_collection.py --apply` で[分類別 JSON](overview/categories/)、[資料の収集状況](datasheets/various_dip_series_ic_datasheet_collection_status.json)、[目次](usage/index.md)と型番ページを再生成し、上の検査を繰り返します。旧分類や旧型番のファイルは自動削除しません。

資料を照合する場合は `python scripts/check_datasheet_sources.py --download` で取得して SHA-256 を検査します。保存先は Git 管理外の `datasheets/.cache/` です。ページ検査と目視用の書き出しには追加で PyMuPDF が必要です。

```sh
python scripts/check_datasheet_sources.py --cached --check-pages
python scripts/check_datasheet_sources.py --cached --part NE555 --page 1
```

作業の規則は [AGENTS.md](AGENTS.md)、経緯は[作業記録](work-in-progress/)にあります。

</details>

<details>
<summary><b>フォルダの構成</b></summary>

```text
VariousDIPSeriesCollection/
├── overview/                 # マスターと、分類ごとの一覧
├── datasheets/               # 出典の記録と収集状況（PDF 本体は Git 管理外）
├── usage/                    # 型番別ページと照合手順
├── structures/               # 【サブモジュール】回路構造の資料（VariousDIPSeriesStructure）
├── seriesMCPAndAnalog/       # 【サブモジュール】アナログ信号用 DIP IC の台帳（MCPAndAnalogDIPSeriesCollection）
├── seriesMemory/             # 【サブモジュール】記憶器 DIP IC の台帳（MemoryDIPSeriesCollection）
├── docs/                     # レア度の判定表と査定手順、概要の図、ロゴ
├── schemas/                  # レア度の列挙定義
├── scripts/                  # 検査、一覧の生成、出典の確認、テスト
├── getstarting.example/      # 台帳（入手履歴）の雛形。実データの getstarting/ は Git 管理外
├── work-in-progress/         # 作業ログと調査記録
└── AGENTS.md                 # 作業の規則（AI エージェント共通）
```

</details>

## ライセンス

リポジトリ本体は [MIT License](LICENSE)。`SOUL.md`（会話用のロールプレイプロンプト）は対象外で、条件は [ROLEPLAY-LICENSE.md](ROLEPLAY-LICENSE.md) にあります。概要の図の書体（マルミーニャ・でんきチップ・ヘッドアップデイジー）は SIL OFL 1.1 で、画像に描いただけです。フォントのファイルは含みません。

ラストラステクニカ・インストゥルメントのロゴ（[`docs/brand/`](docs/brand/README.md)）はこのリポジトリの MIT License の対象に含まず、[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) で提供します。

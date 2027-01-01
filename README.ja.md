# ファクター検証：42 の事前指定セル、初回通過 3、最終生存 0

[English](README.md) | [中文](README.zh.md) | 日本語

[![License: MIT + CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue)](#ライセンス)
[![Verify](https://github.com/ON9z/factor-falsification-release/actions/workflows/verify.yml/badge.svg)](https://github.com/ON9z/factor-falsification-release/actions/workflows/verify.yml)
![Release](https://img.shields.io/badge/release-v0.2.4-blue)
![Status](https://img.shields.io/badge/status-protocol--specific%20negative%20result-orange)

ライフサイクル： 研究リリース v0.2.4（2027-01-01、日付は UTC+8）。状態：凍結済み（正誤表のみ）。著者： Jiadong Lin（林嘉栋）、独立研究者。ご指摘は GitHub issues へ。

> あらかじめ決めた 10 ゲートの基準を実際に適用すると、何が起きるか。 A 株のクロスセクションファクター 14 個を 3 つの保有期間（5・10・20 営業日）で検証すると、事前指定の「ファクター×期間」セルは 42 個になります。評価可能なのは 39 セル。そのうち 3 セルが 10 ゲートを初回通過しますが、その後の検査ですべて落ち、評価可能 39 セルの最終生存は 0 です。

このリポジトリは、その負の結果を支えるプロトコル、ファクター定義、バックテスターのソース、集計判定を公開しています。生の A 株データは含まれません。

対象読者：事前指定したファクター検証の実施記録を読みたい研究者・実務者。反証プロトコルでは生存 0 が想定された結果であり、価値はプロトコルと監査記録にあります。売買シグナルの供給源ではありません。

![Factor Falsification ファネルの概要](assets/overview.svg)

## 要点

- **何を検証したか。** A 株クロスセクションファクター 14 個 × 保有期間 3 つ = 42 の事前指定セル。評価可能 39、サンプルなし 3（`analyst_rating` の全期間）。2016 年以降の前調整日次データ、動的コストモデル、訓練＝前半 60% / テスト＝後半 40%。
- **10 ゲート判定。** FAIL 36、PASS 3、サンプルなし 3。最終生存は 0/39。
- **見かけ上生存した 3 セルと、その後検査で落ちた理由：**
  - `size`（h=10、h=20）——ゲートは通るが正体は小型株ベータ。上場廃止・生存者バイアス補正を入れると超過リターンは負に転じる。
  - `analyst_upside`（h=20）——ゲート通過後、事後検査で 4 つの理由から残らない。調整バグが test t を膨らませ（h20 10.598 → 7.371、1.44 倍。修正後もゲートは通過）、2016〜2017 年の小型株モメンタム期への集中、メンバーシップ対ランキング（full_membership −0.83% 対 full_ranking +3.59%）、個人投資家では実行不能（カバレッジ約 27%、top-5 の個人投資家向け実行可能変種のネット t = 0.62）。
- **示さないこと。** ファクター投資が不可能だということでも、どこにもクロスセクションの信号がないということでもありません。これは 1 つの A 株サンプル、1 つのファクターライブラリ、1 つのコストモデル、1 つのプロトコルにおける負の結果です。MC4 の 61 ファクター調査（ハードゲート通過 0/61、測定系の交絡のため不引用）や PandaAI の 6 レポート・5 ファクタープール探索とは合算しません。プロトコルも数え方も違います。

## 42 セルの行列をひと目で

| 段階 | セル数 |
|---|---:|
| 事前指定（14 ファクター × 3 期間） | 42 |
| 評価可能 | 39 |
| 利用可能サンプルなし（`analyst_rating` h=5・10・20） | 3 |
| 10 ゲート初回：PASS | 3 |
| 10 ゲート初回：FAIL | 36 |
| その後の検査を通過して生存 | 0 |

出典：`data/reverify_factors.json`（1 セル 1 レコード。`FAIL` 36、`PASS` 3、`error: 無サンプル` 3）。

### PASS した 3 セルと、その後の顛末

| ファクター（方向） | h | test 超過（t） | ネット超過（t） | なぜ残らないか |
|---|---:|---|---|---|
| `size`（小型株ロング） | 10 | +0.84%（7.94） | +0.35%（3.29） | 小型株ベータであって alpha ではない。上場廃止・生存者補正後に超過が負に転じる |
| `size`（小型株ロング） | 20 | +1.80%（9.82） | +1.31%（7.14） | 同上 |
| `analyst_upside`（高値ロング） | 20 | +0.77%（7.47） | +0.44%（4.34） | 調整バグの膨張を訂正（h20 test t 10.598 → 7.371、1.44 倍。修正後もゲート通過）、2016〜2017 年への集中、メンバーシップ対ランキング、個人投資家では実行不能 |

数値は行列ファイル `data/reverify_factors.json`（test 期間、サンプル外）から。`size` の「上場廃止・生存者補正後に負へ転じる」は `docs/factor-graveyard.md` と論文に記載があり、修正後の系列そのものは本リポジトリに含まれません。

最も「生存」に近かった `analyst_upside` の完全な崩壊記録（`data/combined_rerun_20260904.json`、`data/analyst_upside_*.json`、`docs/factor-graveyard.md`）：

1. 調整バグ（膨張であり、却下理由そのものではない）。 h20 の test t は修正前 10.598、修正後 7.371（1.44 倍）。full-sample t は 18.629 → 7.083（2.63 倍）。`docs/ERRATA.md` がこの訂正を記録しています。過去の「約 2 倍」は test t の比を指します。行列セル（`data/reverify_factors.json`）は行列用の再実行値 7.465 を記録し、7.371 は `data/combined_rerun_20260904.json` の値です。修正後もセルは 10 ゲートをすべて通過しており、崩壊は以下の検査によるものです。
2. 期間への集中。 h20 の `by_year_top_excess`：2016 年 +12.09%（t 8.91）、2017 年 +22.86%（t 12.02）、2021 年 −1.33%、2022 年 −1.57%、2023 年 −2.92%、2024 年 −3.47%（t −7.61）、2025 年 −0.71%。
3. メンバーシップ対ランキング。 h20 の `full_membership` 超過は −0.83%（t −6.02）、`full_ranking` は +3.59%（t 16.90）。信号はランキングの極端な端にあり、「アナリストが好む銘柄が実際に上がる」ことではありません。
4. 個人投資家では実行不能。 カバレッジは 0.2685（約 27%）。top-5 の個人投資家向け実行可能変種はネット超過 +0.14%、ネット t = 0.62（n = 1029）。他のポートフォリオ分けは `data/analyst_upside_retail_executable.json` にあります。

### Deflated Sharpe Ratio と T = 111 の意味

第 7 ゲートは Deflated Sharpe Ratio（Bailey & López de Prado）で `DSR ≥ 0.95` を要求します。`T` はセッションをまたいで累積される候補探索回数で、42 セルではありません。失敗ラベルのうち 34 個（FAIL 36 中）が `T = 111` を記録しています。これは累積の候補探索回数であり、試行ログが完全な場合にのみ正確です。残り 2 つの FAIL セル（`size` h=5、`analyst_upside` h=10）は別のゲートで落ち、このゲートは通っています。

## 10 ゲート

該当する全ゲートを通過したセルのみ PASS、1 つでも落ちれば FAIL。実装は `scripts/factor_backtester.py`（`_verdict`）、説明は `docs/validation-standard.md`。

| # | ゲート | 通過基準 | 防ぐ「自己欺瞞」 |
|---|---|---|---|
| 1 | test 超過の有意性 | test 超過 > 0 かつ \|t\| ≥ 2 | 方向だけを見てノイズを見ない |
| 2 | 動的コスト後のネット超過 | `excess_net > 0` かつ `net_t ≥ 2` | グロスでは有意、コスト後に有意でない |
| 3 | train/test 同符号 | サンプル外で反転しない | 訓練期間だけで成立 |
| 4 | 部分期間の符号一致 | `sign_consistent_frac ≥ 0.75` | 一期間の運 |
| 5 | 置換検定 | `p < 0.05`（test t < 1.5 は直接 FAIL） | クロスセクションのノイズ |
| 6 | 増分（複合のみ） | 最強の単一成分に対して `increment > 0` | 複合が単一ファクターの衣替え |
| 7 | DSR デフレーション | `DSR ≥ 0.95`、`T` = 累積探索回数 | 多重検定・探索の自己欺瞞 |
| 8 | カバレッジ下限チェック | カバレッジ ≥ 20% | 部分集合を全ユニバースの alpha に偽装 |
| 9 | 未カバー要因の監査 | カバー部分集合に時価総額・業種・ST の系統的偏りなし | カバー部分集合が「別のファクター」 |
| 10 | データ契約 | 時点ユニバース、健全な価格、有限のファクター。違反はデータバグ | 汚いデータを信号とみなす |

動的フリクションモデル（`scripts/factor_backtester.py`）：`cost = BASE_COST + ILLIQ_COST × median_amount_day / amount_i`（`COST_CAP` で上限）。`BASE_COST = 0.001`、`ILLIQ_COST = 0.001`、`COST_CAP = 0.0075`（Amihud 型の非流動性コスト）。この定数の算術ミスは 2026-09-05 に修正・再実行され、再実行後、`size` は h=10 と h=20 でネット正です（h=5 は負）。

## データと執行の約束

- **シグナルと約定：** シグナルは `t` 日の終値、エントリーは翌営業日の始値 `open[t+1]`、イグジットは `close[t+h]`。`fwd_ret = close[t+h] / open[t+1] − 1`。
- **ベンチマーク：** 当日の取引可能ユニバースの等加重平均（時価総額加重指数ではない）。
- **時点ユニバース：** 取引可能な A 株のみ（ETF・ファンド除外）、上場廃止は `delist_date` で除外。
- **実行可能性：** エントリー日の一字・張り付きストップ高は買えず除外、イグジット日のストップ安は最初に売れる日の終値へ繰り延べ。
- **カレンダーとリーク：** 先渡リターンはグローバル営業日カレンダーで整列。ファクターは過去データのみ（rolling/shift 因果）。クロスセクションの順位は当日内のみ。
- **サンプル：** A 株の前調整日次データ。訓練＝前半 60%、テスト＝後半 40%。既定の選択比率は top/bottom 10%（有効銘柄 30 未満の日はスキップ）。
- **ファクターライブラリ：** `scripts/factor_library.py` に原子定義 28 個。行列に入る 14 個：`size`、`pe_ttm`、`pb`、`roe`、`roa`、`net_margin`、`revenue_growth`、`profit_growth`、`debt_to_asset`、`analyst_rating`、`analyst_upside`、`rating_upgrade`、`main_net_flow`、`super_large_flow`。

## 中身

| パス | 内容 | 最初に開く人 |
|---|---|---|
| `docs/validation-standard.md` | 10 ゲート、フリクションモデル、DSR、基準が生まれた失敗の歴史 | プロトコルを一か所で読みたい人 |
| `docs/factor-graveyard.md` | 各ファクターの死因、PASS 3 セルの崩壊記録、42 セル外の初期の反証（ML・テクニカル・イベント・資金流） | 失敗カタログを見たい人 |
| `docs/ERRATA.md` | 過去の「約 2 倍」表現の訂正（h20 test t の比 1.44 倍、full-sample t 約 2.6 倍） | 訂正後の数値を確認したい人 |
| `scripts/factor_library.py` | 原子ファクター定義 28 とデータ開始日（行列に入る 14 ファクターは `data/reverify_factors.json` と `docs/factor-graveyard.md` に記載） | 数式を見たい人 |
| `scripts/factor_backtester.py` | 10 ゲートのバックテスター（`_verdict`）、動的コスト、DSR、試行カウンター | 実装を見たい人 |
| `data/`（JSON 9 本） | 集計判定のみ：`reverify_factors.json`（42 セル）、`combined_rerun_20260904.json`（analyst_upside のバグ・期間・メンバー・ランキング）、個人投資家での実行可能性・集中度のファイル | 表を再計算したい人 |
| `verify.py`、`MANIFEST.json` | 標準ライブラリのみのパッケージ検査、ファイル別 SHA-256 一覧 | 1 コマンドで確認したい人 |
| `docs/`（その他） | `DATA_AVAILABILITY.md`、`EXCLUSIONS.md`、`PRIVACY.md`、`SECURITY.md`、`THIRD_PARTY.md`、`REDACTION_LOG.json` | データの入手可否と除外項を見たい人 |

推奨の読む順：`docs/validation-standard.md` → `data/reverify_factors.json` → `docs/factor-graveyard.md` → `docs/ERRATA.md`。

## クイックスタート

パッケージ検査はこのリポジトリ単体で動きます（Python 3.10+、標準ライブラリのみ。CI は 3.12）：

```bash
python -X utf8 verify.py
```

期待される出力（実測）：

```json
{
  "ok": true,
  "package": "factor-falsification",
  "files": 31,
  "bytes": 252985,
  "errors": [],
  "error_count": 0
}
```

検査する内容：全ファイルの `MANIFEST.json` との照合（SHA-256）、禁止パス断片・禁止ファイル種別、認証情報・PII パターン。検査しない内容：ファクター統計、ゲート判定、バックテストの再計算。合格はパッケージが無傷であることを意味するだけで、科学的な再現ではありません。

判定ファイルから 36 / 3 / 3 の内訳を再計算するには：

```bash
python -X utf8 -c "import json; from collections import Counter; d=json.load(open('data/reverify_factors.json', encoding='utf-8')); print(Counter((r.get('verdict') or 'no-sample') for r in d))"
# Counter({'FAIL': 36, 'no-sample': 3, 'PASS': 3})
```

## 再現できること・できないこと

| できること | できないこと |
|---|---|
| 10 ゲート基準、ファクター定義、バックテスターのソースを再利用する | バックテスターを単体で動かす：FinAgent データ層（`src.agent.factor_library`、`src.analysis.limit_up`）に依存し、`system.data_root` の SQLite `market_data.db` を読みます |
| 36/3/3 の内訳を再計算し、全集計判定を読む | ライセンス済み A 株データなしで行列を再計算する（生データは提供元ライセンス・著作権・サイズ・プライバシーの理由で除外） |
| PASS 3 セルの崩壊記録を読む | 同梱の集計フィールドを超えて DSR や試行ログを再実行する |
| `verify.py` でパッケージの整合性を確認する | `verify.py` の合格を独立な再現とみなす |

10 ゲートを通過した 3 セルと、事後検査でそれぞれが落ちる根拠は `data/post_protocol_checks.json` にも機械可読で記録しています（PASS 3 セル、生存 0）。

## 範囲と限界

- **1 つのサンプル・1 つのプロトコルでの負の結果。** 2016 年以降の A 株データ（ただし `scripts/factor_library.py` によれば一部の入力はもっと後から：ファンダメンタル 2016-04-30、資金流フィールド 2024-01-02、一部のバリュエーション 2025-08-01）、14 ファクター、1 つのコストモデル、1 回の訓練/テスト分割。クロスセクションの信号が存在しないことや、ファクター投資が不可能であることは示しません。
- **しきい値はプロトコルの選択。** 部分期間の一貫性 0.75、カバレッジ 20%、DSR 0.95、|t| ≥ 2 は宣言された約束であり、普遍的な定数ではありません。
- **「0/39」はプロトコル裁定の件数**であり、39 回の独立した反証ではありません。
- **DSR の実装は独立に検証されていません。** `T` は試行ログの完全さに依存します。
- **合算しない。** MC4 の 61 ファクター調査は別プロトコルです。台帳はハードゲート通過 0/61 と記録しますが、測定系の交絡として不引用（C11）とし、調査自体は弱い/未決 44、逆方向 6、測定不能 6、10 ゲートとブラインド holdout 待ちの候補 5 を報告しています。PandaAI の 6 レポート・5 ファクタープール探索はプラットフォーム固有で、これも合算しません。
- **投資助言ではありません。**

## 用語集

| 用語 | 意味 |
|---|---|
| セル | 「ファクター×保有期間」の組（例：`size` の h=20）。分析の単位 |
| h = 5 / 10 / 20 | 保有期間（営業日） |
| test 超過 | サンプル外（後半 40% の日付）の等加重ユニバースに対する平均超過リターン |
| ネット超過 | 動的コストモデル適用後の超過（第 2 ゲート） |
| DSR | Deflated Sharpe Ratio。第 7 ゲートは試行回数 `T` の下で ≥ 0.95 を要求 |
| `T = 111` | DSR 失敗ラベルに記録された累積候補探索カウンター（FAIL 36 中 34）、42 セルではない |
| qfq | A 株の前調整価格 |
| 時点ユニバース（PIT） | 当時取引可能で上場廃止済みを除いたユニバース |
| MC4 調査 | 別系統の 61 ファクター予備スクリーニング（C11、測定系交絡、不引用）。10 ゲート行列ではない |
| PASS（ゲートラベル） | 10 ゲートすべてを通過したセル。その後の検査でなお却下され得る |
| beta / alpha | β は共通のエクスポージャー（市場や size など）で説明されるリターン、α はそれを超えるリターン。生のリターンが正でも α が有意でないセルは生存とみなさない |
| 事前登録（prespecified） | 結果を見る前にプロトコルで固定したもの（ここでは 42 セル = 14 ファクター × 3 期間）。後から選んだものは探索的と明記 |
| 上場廃止 / 生存者バイアス補正 | サンプルから外れる銘柄（上場廃止）のリターンを調整し、現在上場している生存者のみを数えないようにする。プロトコルはリターン系列にこの補正を適用 |
| 測定系交絡（instrument-confounded） | 結果が測定方法と切り離せない（ファクターではなく測定系・手法による可能性がある）もの。印を付けて証拠として引用しない |

## よくある質問

<details>
<summary><b>ファクター投資はうまくいかないという証明ですか？</b></summary>

いいえ。2016 年以降の 1 つの A 株サンプル、1 つのファクターライブラリ、1 つのコストモデル、1 つのプロトコルでの負の結果です。クロスセクションの信号が存在しないことや、他の市場・サンプルでこれらのファクターが失敗することは示しません。
</details>

<details>
<summary><b>バックテストを再実行できますか？</b></summary>

このリポジトリだけではできません。`scripts/factor_backtester.py` は FinAgent データ層とライセンス済み SQLite 相場 DB に依存し、生の A 株データは含まれていません。すぐ動くのは `verify.py` だけです。
</details>

<details>
<summary><b>緑の CI チェックは何を意味しますか？</b></summary>

パッケージが `MANIFEST.json` と一致し、禁止ファイル種別・パスがなく、認証情報・PII パターンに当たらないことだけです。パッケージの整合性チェックであって、科学的再現ではありません。
</details>

<details>
<summary><b>size の h=10 と h=20 はゲートを通ったのに残らなかったのはなぜ？</b></summary>

10 ゲートの連言は通過しましたが、`size` は小型株ベータです。上場廃止・生存者バイアス補正を入れると超過は負に転じます（`docs/factor-graveyard.md`、`docs/validation-standard.md` §4.6）。
</details>

<details>
<summary><b>analyst_upside の h=20 はなぜ後の検査で落ちたのですか？</b></summary>

4 つの理由：調整バグが h20 test t を膨らませた（修正後 10.598 → 7.371、1.44 倍）。超過が 2016〜2017 年に集中（年別 +12.09%、+22.86%）。メンバーシップ −0.83% 対ランキング +3.59% で、信号はランキングの極端端のみ。個人投資家カバレッジ約 27%、top-5 の個人投資家向け実行可能変種のネット t = 0.62。
</details>

<details>
<summary><b>T = 111 とは？</b></summary>

バックテスターがセッションをまたいで累積し、DSR 失敗ラベルに書き込む候補探索回数（FAIL 36 中 34）。42 セルではなく、試行ログが完全な場合にのみ正確です。
</details>

<details>
<summary><b>0/39、MC4 の 0/61、PandaAI の数値は合算できますか？</b></summary>

できません。プロトコルもサンプルも分母も違います（論文 §3.4）。MC4 は測定系交絡（C11）として不引用です。
</details>

<details>
<summary><b>factor-graveyard の「約 2 倍」はどう読めばいい？</b></summary>

過去の表現です。`docs/ERRATA.md` が訂正しています：h20 test t の比は 1.44 倍（10.598 → 7.371）、約 2.6 倍は full-sample t（18.629 → 7.083）。歴史的な文章はそのまま残しているので、引用には ERRATA の値を使ってください。この歴史的表現を含む 2026-09-05 の旧スナップショットは[旧スナップショットリポジトリ](https://github.com/ON9z/factor-falsification-legacy)にアーカイブされています。
</details>

## 引用

```bibtex
@software{lin_factor_falsification_2026,
  author  = {Lin, Jiadong},
  title   = {Factor Falsification: 42 Prespecified Cells, Three Apparent Survivors, Zero That Survive},
  year    = {2026},
  version = {0.2.4},
  url     = {https://github.com/ON9z/factor-falsification-release},
  note    = {Protocol-specific negative result; raw A-share data excluded}
}
```

論文タイトルは *No Survivors in 42 Prespecified Factor Cells: Protocol-Specific Negative Results in A-Share Cross-Sectional Factor Research*（著者 Jiadong Lin、林嘉栋）。arXiv 投稿は保留中（endorser が必要）で、arXiv 番号はまだありません。機械可読な引用メタデータは `CITATION.cff` にあります。

## ライセンス

コードは MIT License（`LICENSE`）、文書は CC BY 4.0（`LICENSE-CC-BY-4.0`）です。適用範囲・除外物・免責事項は `LICENSING.md` を参照。GitHub はルートの `LICENSE` を MIT として認識します。

## 関連リリース

この 4 つのリポジトリは 1 つの研究プログラムからの独立したリリースです。数値はリポジトリ間で合算しません。

| リポジトリ | 内容 | 領域 |
|---|---|---|
| [FinAgent](https://github.com/ON9z/finagent-paper-release) | 中国金融市場のペーパートレーディング研究用プロトタイプ + 28 件の主張台帳 | LLM エージェントと評価ガバナンス |
| [RAG 評価](https://github.com/ON9z/rag-evaluation-release) | 検索カバレッジは回答の正しさではない：小規模 RAG 評価 | LLM 評価と測定 |
| Factor Falsification（本リポジトリ） | A 株ファクター 42 事前指定セルの 10 ゲート検証：生存 0 | ファクター研究 |
| [PandaAI Mining](https://github.com/ON9z/pandaai-mining-release) | PandaAI ファクター探索：5 ファクターのプール、alpha は主張しない | ファクター研究 |

`-release` はこの研究プログラムの除染済み・バージョン付き公開リリースを表します。Factor Falsification の 2026-09-05 の旧スナップショットは[旧スナップショットリポジトリ](https://github.com/ON9z/factor-falsification-legacy)にアーカイブ済みで、`-release` リポジトリに置き換えられています。同著者の別プロジェクト：[agent-lessons](https://github.com/ON9z/hoh-lun-ong-gow) —— 長期的な AI エージェント協働の失敗モードとエンジニアリングガイドライン（アクティブ）。

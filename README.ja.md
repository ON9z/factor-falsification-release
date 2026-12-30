# ファクター検証：42 の事前指定セル、初回通過 3、最終生存 0

[English](README.md) | [中文](README.zh.md) | **日本語**

![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue) ![verify](https://img.shields.io/badge/verify.py-passing-brightgreen) ![status](https://img.shields.io/badge/status-protocol--specific-orange)

14 個の A 株クロスセクションファクターを 3 つの保有期間（5・10・20 営業日、2016 年以降の前調整日次データ）で検証した、10 ゲートの記録です。42 の事前指定セルのうち評価可能は 39、`analyst_rating` は 3 期間ともサンプルなし。10 ゲートの判定では 3 セルが初回通過しますが、その後の検査ですべて落ち、評価可能 39 セルの最終生存は 0 です。

## 初回通過した 3 セルに何が起きたか
- `size`（h=10、h=20）はゲートを通りますが、正体は小型株ベータ。上場廃止・生存者バイアス補正を入れると超過リターンは負に転じます。
- `analyst_upside`（h=20）は通った後に三つで落ちます。調整バグ（h20 の test t は 10.6 → 7.4、1.44 倍）、2016–2017 年の小型株モメンタム期への集中、小売では実行不能（カバレッジ約 27%、小売の純 t は 0.62）。
- マトリクスの 36 FAIL、3 PASS、3 サンプルなしは**10 ゲート判定のラベル**で、最終生存は 0/39 です。Deflated Sharpe Ratio は完全な試行回数 `T` に依存し、失敗ラベルには `T=111` が記録されています。これは 42 セルではなく累積の候補探索回数で、試行ログが不完全なら甘くなります。
- 別系統の MC4 61 ファクター調査は 10 ゲートの判定ではありません。台帳には「ハードゲート通過 0/61」とありますが測定系の交絡・不引用（C11）で、調査自体は弱い/未決 44、逆方向 6、測定不能 6、10 ゲートとブラインド holdout 待ちの候補 5 を報告しています。比較も合算もしません。

## 中身
- `docs/validation-standard.md`、`docs/factor-graveyard.md`、`scripts/factor_library.py`（原子定義 28、うち 14 がマトリクス対象）、`scripts/factor_backtester.py`、`data/reverify_factors.json`、再集計 JSON。
- `docs/ERRATA.md` に過去の「約 2 倍」という表現の訂正があります（h20 test t の比は 1.44 倍、10.6→7.4。約 2.6 倍は full-sample t）。
- パッケージ確認：`python -X utf8 verify.py`（Python 3.10 以上、標準ライブラリのみ）は、manifest のハッシュ、禁止されたファイル種別・パス、認証情報・PII パターンを検査し、JSON（`ok: true`、ファイル数、バイト数、errors）を出力します。検索指標や judge スコアの再計算はしません。緑のバッジはパッケージが壊れていないという意味で、科学的な再現を意味しません。

生の A 株データは含みません。バックテスターは FinAgent のデータ層とスキーマに依存し、単独では動きません。コードは MIT、文書は CC BY 4.0 です。

## 使える部分・使えない部分
10 ゲートの標準、ファクター定義、ソース、集計判定を再利用し、パッケージの完全性を確認できます。ライセンス済み A 株データがなければマトリクスは再現できません。特定のサンプル・期間・プロトコルでの負の結果であり、クロスセクションの信号が存在しないとか、ファクター投資は不可能だという証明ではありません。
関連：[RAG 評価](https://github.com/ON9z/rag-evaluation-release) · [FinAgent](https://github.com/ON9z/finagent-paper-release) · [PandaAI](https://github.com/ON9z/pandaai-mining-release)。

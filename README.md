# やしろの教材レビュー

社会科教材クリエイター・やしろのnote教材に寄せられたレビューを一覧で見られるページです。

**▶ 公開ページ：https://yashiro-kyozai.github.io/review/**

## 更新のしくみ

1. Googleドライブの「教材レビューCSV」フォルダに、公式LINEから書き出したCSVを上書き保存する
   - ファイル名は `#番号_ジャンル.csv`（例：`#24_歴史.csv`）
2. 月1回（毎月1日）、Claudeがフォルダを確認し、`tools/build.py` で `index.html` を作り直してこのリポジトリに反映する
3. テスト用IDの新しい感想など、判断が必要なものは反映を保留し、確認のお知らせを送る

CSVそのもの（LINEの表示名などを含む）は、このリポジトリには置きません。

## ファイル

- `index.html` … 公開ページ
- `tools/build.py` … CSVフォルダから `index.html` を作るスクリプト（`python3 tools/build.py <CSVフォルダ>`）
- `tools/config.json` … 教材の一覧、ジャンル、関連記事、承認済みの感想、校種の補正ルール
- `tools/template.html` … ページのひな形
- `tools/state.json` … 前回の件数と更新日、既に反映した感想の記録（新しい感想の判定用）

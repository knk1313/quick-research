# AGENTS.md

このファイルは、このリポジトリで動くAIコーディングエージェント（Claude Code、OpenAI Codexなど）が共通で参照する**禁止事項と最低限のチェック**を集めた索引である。

- **Claude Code**：ルートの`CLAUDE.md`が`@AGENTS.md`で取り込む
- **OpenAI Codex**：ルートの`AGENTS.md`を直接読み込む

本ファイルは、AIが**コードを書く・直す・出す**ときに踏み外してはいけない事項に絞る。

## プロジェクト概要

`README.md`を参照。スキルの本体は`skills/quick-research/`にある。`SKILL.md`が手順、`scripts/`が本文の抽出（`gather.py`）、保存モードでの出典の保存（`save_source.py`）、照合（`verify.py`）、`references/`が答えの形と信憑性の基準である。

`verify.py`と`save_source.py`は標準ライブラリーだけで書く。Claudeアプリの実行環境で依存を入れずに動かすため、またCIで依存を入れずにテストするため。

## コマンド

リポジトリのルートで実行する。スクリプトの依存は、各スクリプトの先頭（PEP 723）に書いてあり、`uv run` が初回に入れる。

| 用途 | コマンド |
| --- | --- |
| テスト（照合のスクリプト。ネットワークを使わない） | `python3 -m unittest discover -s tests -v` |
| スクリプトの構文 | `python3 -m py_compile skills/quick-research/scripts/*.py` |
| プラグインの設定の検証 | `claude plugin validate .` |
| Claudeアプリ用のzipを作る | `bash scripts/build-zip.sh`（`dist/quick-research.zip`） |
| ページの取得を手で試す | `uv run skills/quick-research/scripts/gather.py --out <作業フォルダー> --query "<検索語>" <URL>` |

## git操作

**gitを操作しない**。次の操作は、すべて人間が行う。人間が明示的に依頼したときだけ実行する。

- ブランチの作成・切り替え
- `add`、`commit`、`push`、`merge`、`rebase`、`reset`、`stash`
- PRの作成

コードの変更は、作業ツリーに残すところまでで止める。状態を確認する読み取り専用のコマンド（`git status`、`git log`、`git diff`など）は実行してよい。

## ドキュメント

**ドキュメントと既存のコードが食い違うときは、動いているコードを正とする**。

- コードを変えたら、それを説明するドキュメントも同じ変更の中で直す
- ほかの食い違いは、正しい中身がコードから確かめられ、1つの節に収まるなら、その場で直して返答に書く
- コードのほうが誤りかもしれないもの、方針や仕様を変えるもの、1つの節を超えるものは直さず、最後の返答で挙げる
- 情報を増やしすぎない。コードを読めばわかることは書かず、ほかの文書にあることはリンクにする。書き足す前に、古い記述を消せないか見る
- Markdownの文書は、AGENTS.mdを含め、1ファイル10,000文字以内にする（数え方：UTF-8のロケールで`wc -m`）。新しく超えるなら削るか、ファイルを分けてリンクする。すでに超えているファイルは、触っても文字数を増やさない

## 規約

- **コミットメッセージ**：日本語。1行目に`feat:`などの種別prefixを付ける（`feat`、`fix`、`refactor`、`perf`、`chore`、`docs`、`test`、`ci`）。
- **Issue**：タイトルに種別prefixを付ける。本文は`.github/ISSUE_TEMPLATE/`のテンプレート（`機能追加.md`か`バグ修正.md`）を選び、その見出し構成のまま全項目を埋める。調査タスクは`機能追加.md`を使う。
- **PR**：`.github/pull_request_template.md`の見出し構成のまま全項目を埋める。
- **コードのコメント・ドキュメント文字列**：日本語で書く。

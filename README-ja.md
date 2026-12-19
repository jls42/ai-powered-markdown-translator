# AI 搭載 Markdown 翻訳ツール

🌍 [フランス語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README.md) | [英語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-en.md) | [スペイン語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-es.md) | [中国語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-zh.md) | [ドイツ語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-de.md) | [日本語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-ja.md) | [韓国語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-ko.md) | [アラビア語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-ar.md) | [ヒンディー語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-hi.md) | [イタリア語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-it.md) | [オランダ語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-nl.md) | [ポーランド語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-pl.md) | [ポルトガル語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-pt.md) | [ルーマニア語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-ro.md) | [スウェーデン語](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-sv.md)

<h4 align="center">📊 コード品質</h4>

<p align="center">
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=alert_status" alt="品質ゲートの状態"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=security_rating" alt="セキュリティ評価"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=reliability_rating" alt="信頼性評価"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=sqale_rating" alt="保守性評価"></a>
</p>
<p align="center">
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=coverage" alt="カバレッジ"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=vulnerabilities" alt="脆弱性"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=bugs" alt="バグ"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=code_smells" alt="コードの臭い"></a>
</p>
<p align="center">
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=duplicated_lines_density" alt="重複行 (%)"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=sqale_index" alt="技術的負債"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=ncloc" alt="コード行数"></a>
</p>
<p align="center">
  <a href="https://app.codacy.com/gh/jls42/ai-powered-markdown-translator/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade"><img src="https://app.codacy.com/project/badge/Grade/ae3e86bcb20643308c5eb5e1380e3b3c" alt="Codacy バッジ"></a>
  <a href="https://www.codefactor.io/repository/github/jls42/ai-powered-markdown-translator"><img src="https://www.codefactor.io/repository/github/jls42/ai-powered-markdown-translator/badge" alt="CodeFactor"></a>
</p>

Markdown ファイルを、コードブロック、インラインコード、URL、アンカー、表、フロントマターの
構造を維持したまま、ある言語から別の言語へ翻訳します。
モデルの呼び出し方法は 11 通り。5 つの API、従量課金のない 4 つのサブスクリプション、
2 つのルーターに対応し、各モデルが実際に何を保持できるかを示す
測定結果も公開しています。

## 概要

- **11 通りのプロバイダー接続方法**：OpenAI、Mistral、Claude、Gemini、Grok の API；
  従量課金のない ChatGPT（Codex）、Grok、Google（Antigravity）、Claude（Claude
  Code）のサブスクリプション；OpenCode（オープンソース、無料またはローカル）と OpenRouter
  （400 以上のモデル）のルーター。
- **トークンの欠落による破損を防止**：コードブロック、インラインコード、
  URL、アンカー、引用を呼び出し前にトークンへ置き換え、
  応答時に検証します。1 つでも欠けていれば、ファイルは書き込まれません。
- **長い文書**：モデルのコンテキストウィンドウに合わせて分割します。
- **言語に合わせた数値表記**：`120 000` と `1,5` は、英語では `120,000`
  と `1.5` に、ヒンディー語では `1,20,000` と `1.5` になります。表も対象です。
  これはモデルへの指示であり、応答後に検証するガードはありません。
- **`--news` モード**：情報収集記事向けに、英語の引用を保護し、
  言語ごとにフラグを管理します。
- **`--eco` モード**：高速で低価格のモデルを使用します。
- **翻訳に関する注記**を、先頭、末尾、または両方に任意で追加できます。

## インストール

```bash
pip install ai-powered-markdown-translator     # ou : pipx install ai-powered-markdown-translator
aipmt --help                                   # ou : python -m aipmt --help
```

Python 3.11 以降が必要です。リポジトリからのインストールについては、
[貢献する](#貢献する)を参照してください。

## 設定

キーは次の 3 か所から、優先順位の高い順に読み込まれます。それぞれ、
それまでに設定されていない値だけを補います。

|     | 場所                                            | 用途                             |
| --- | --------------------------------------------- | ------------------------------------- |
| 1   | 環境変数                     | CI、コンテナー、一時的な上書き |
| 2   | 現在のディレクトリ（または親ディレクトリ）の `.env` | プロジェクト専用のキー            |
| 3   | `~/.config/aipmt/.env`                        | 一度設定すれば、どこでも有効       |

```bash
mkdir -p ~/.config/aipmt
cat > ~/.config/aipmt/.env <<'EOF'
OPENAI_API_KEY=votre-clé-api-openai
XAI_API_KEY=votre-clé-api-xai
MISTRAL_API_KEY=votre-clé-api-mistral
ANTHROPIC_API_KEY=votre-clé-api-anthropic
GOOGLE_API_KEY=votre-clé-api-google
OPENROUTER_API_KEY=votre-clé-api-openrouter
EOF
chmod 600 ~/.config/aipmt/.env
```

`GOOGLE_API_KEY` の代わりに `GEMINI_API_KEY` も使用できます。ユーザー設定ファイルは
`XDG_CONFIG_HOME`（絶対パスのみ）に従い、Windows では `%APPDATA%` に従います。
キーがない場合、コマンドはこの 3 か所を一覧表示します。

**プロジェクトの `.env` では、呼び出し先の変更も、実行するプログラムの選択も
できません。** このファイルが提供するのはキーだけであり、接続先や実行ファイルではありません。
`_BASE_URL`、`_API_BASE`、`_ENDPOINT`、`_BIN` に該当するすべての変数（`CODEX_BIN`、
`GROK_BIN`、`OPENCODE_BIN`、`AGY_BIN`）、`GROK_HOME`、プロキシ（`HTTP_PROXY`、
`HTTPS_PROXY`、`ALL_PROXY`）、証明書ストア（`SSL_CERT_FILE`、
`SSL_CERT_DIR`、`REQUESTS_CA_BUNDLE`、`CURL_CA_BUNDLE`）、`XDG_CONFIG_HOME` /
`APPDATA` は、警告とともに無視されます。クローンしたリポジトリが、
キーを別の場所へ送信したり、最初の翻訳時に独自のプログラムを実行させたりできては
いけません。また、このファイルは変数展開を行わずに読み込まれます。
`NOM=${OPENAI_API_KEY}` を書いても、キーはコピーされません。これらの変数は
環境変数または `~/.config/aipmt/.env` に設定してください。

任意の変数：`XAI_BASE_URL`（既定値 `https://api.x.ai/v1`）、
`CLAUDE_TIMEOUT`（呼び出しごとの秒数、既定値 900）、`CODEX_BIN`、`CODEX_TIMEOUT`
（既定値 600）、`GROK_BIN`、`GROK_HOME`（既定値 `~/.grok`）、`GROK_TIMEOUT`
（既定値 900）、`GROK_TRANSLATE_SANDBOX`、`AGY_BIN`、`AGY_TIMEOUT`（既定値 900）、
`OPENCODE_BIN`、`OPENCODE_TIMEOUT`（既定値 600）、`OPENROUTER_BASE_URL`
（`https://` が必須）、`OPENROUTER_TIMEOUT`（既定値 900）、
`OPENROUTER_PREFLIGHT_TIMEOUT`（既定値 30）。それぞれの詳細は、
対応するプロバイダーの節で説明しています。

## はじめに

```bash
# un fichier
aipmt --file document.md --target_dir out/ --source_lang fr --target_lang en

# un répertoire
aipmt --source_dir content/fr --target_dir content/en --source_lang fr --target_lang en

# un autre provider
aipmt --use_gemini --file document.md --target_dir out/ --target_lang ja
```

`document.md` をスペイン語に翻訳すると、`--target_dir` に `document-es.md` が生成されます。
`--include_model` を指定すると、`document-es-gpt-6.1-terra.md` になります。拡張子は
常に `.md` になります。`article.mdx` は `article-en.md` になります。ただし、
`--keep_filename` を指定すると元の名前を保持します。既存の翻訳は、
`--force` を指定しない限りスキップされます。

終了コード：すべて成功またはスキップされた場合は `0`、失敗したファイルが残っている
場合は `1`（標準エラー出力に一覧を表示）、設定に問題がある場合は `2` です。
失敗したファイルは、書き込み自体に失敗した場合も含めて、書き込まれません。
内容を隣接するファイルに書き込んでから名前を変更します。再実行するだけで対処できます。

## モデルの選び方

実際の文書 2 件を、各モデルで同じ 14 言語に翻訳して測定しました。
**数値は、翻訳が書き込まれ、原文との構造上の差異がなかった言語の数を、
14 言語中で示しています。**

| モデル                | 利用方法                 | 情報量の多い情報収集記事 | この README    | 差異の内容と該当する言語数                                                                                                                          |
| --------------------- | --------------------------------- | ----------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Gemini 3.8 Flash**  | Google サブスクリプション（Antigravity）   | ✅ 14/14                | ✅ 14/14     | どちらの文書にも差異なし                                                                                                                                 |
| **Claude Sonnet 5.5** | Anthropic API キー                 | ✅ 14/14                | ✅ 14/14     | どちらの文書にも差異なし                                                                                                                                 |
| **Gemini 3.7 Flash**  | Google API キー                    | ✅ 14/14                | ⚠️ 13/14     | 14 言語中 1 言語：太字の単語が 1 つ増加（ja）                                                                                                                      |
| **Gemini 3.7 Flash**  | Google サブスクリプション（Antigravity）   | ✅ 14/14                | ⚠️ 13/14     | 14 言語中 1 言語：太字の単語が 1 つ減少（ko）                                                                                                                     |
| **GPT-5.6 Sol**       | ChatGPT サブスクリプション、または OpenAI キー | ✅ 14/14                | ⚠️ 12/14     | 14 言語中 2 言語：太字の単語が 1 つ減少（ar、ja）                                                                                                                |
| **GLM-5.2**           | OpenRouter キー                    | ✅ 14/14                | ⚠️ 11/14     | 14 言語中 3 言語：太字の単語が 1 つ減少（hi、ja、ko）                                                                                                            |
| Claude Sonnet 5       | Claude サブスクリプション（Claude Code）   | ⚠️ 13/14                | ⚠️ 13/14     | 記事では 14 言語中 1 言語：太字の単語が 1 つ増加（zh）；この README では 1 言語：表の行が直前の行に連結され、表示されなくなった（ar）            |
| Claude Haiku 4.5      | Claude サブスクリプション（Claude Code）   | ⚠️ 11/14                | ✅ 14/14     | 記事では 3 言語：節の見出しがレベル 1 に変更（en、pl、ro）；この README では比較ツールによる差異なし。ただし、英語で内部リンクが重複 |
| Claude Sonnet 5       | Anthropic API キー                 | ⚠️ 11/14                | ⚠️ 12/14     | 記事では 3 言語：コードブロックが出現（es、de、hi）；この README では 2 言語：リンクのマークアップが欠落（sv）、単語が太字に（zh）                              |
| Claude Haiku 4.5      | Anthropic API キー                 | ⚠️ 7/14                 | ✅ 14/14     | 記事では 7 言語：節の見出しがレベル 1 に変更。日本語ではフランス語のまま残った；この README では差異なし                                              |
| Claude Haiku 5.5      | Anthropic API キー                 | ⚠️ 11/14                | ❌ 12/14     | 記事では 3 言語：節の見出しのレベルが変更、または重複（ja、ko、zh）；この README では 2 言語が拒否され、インラインコードが欠落（ar、hi）    |
| Qwen 3.7 Flash        | OpenRouter キー                    | ❌ 8/14                 | ⚠️ 10/14     | 記事では 1 言語が拒否され、ほかの 5 言語に差異；この README では約 40 語が `code` で囲まれた（ar）                                                    |
| Grok 4.6              | Grok サブスクリプション                   | ❌ 8/14                 | 未評価     | インラインコードと URL が返されなかったため、14 言語中 5 言語が拒否；オランダ語は全体にわたって差異                                                               |
| GPT-OSS 20B           | ローカルモデル（Ollama）             | ❌ 7/14                 | 再測定なし | 14 言語中 4 言語が拒否：モデルがフランス語の文章を残したため、ガードが停止                                                                  |
| MiMo v2.5（無料）   | OpenCode Zen、アカウント不要         | ❌ 11/14                | 再測定なし | 1 言語が拒否；ポーランド語で節が 1 つ欠落                                                                                                                  |
| Mistral Large         | Mistral API キー                   | ❌ 5/14                 | ❌ 1/14      | **節全体が消失**：記事では 1 言語（hi）、この README では 3 言語（ar、hi、ko）。さらに記事では 3 言語が拒否                                |
| DeepSeek V4 Flash     | OpenRouter キー                    | ❌ 3/14                 | 再測定なし | 14 言語中 10 言語が拒否；1 言語あたり 37 分                                                                                                                 |
| Claude Opus 5.5       | Claude サブスクリプション（Claude Code）   | ❌ 0/14                 | ✅ 14/14     | 生物学の短報が原因で、Opus のガードレールが記事を全 14 言語で拒否；この README では差異なし                                               |

|     | 記号の意味                                                                                                                                                                                 |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ✅  | 全 14 言語への翻訳が完了し、原文との差異なし                                                                                                                                       |
| ⚠️  | 全 14 言語への翻訳が完了。差異は**マークアップ**に限られる。太字の単語、`code`、角括弧を失ったリンクなど。文章、URL、コードブロック、節の欠落はない |
| ❌  | 少なくとも 1 言語を翻訳できなかった（ファイルは拒否され、書き込まれない）、**または**書き込まれたファイルに内容の欠落がある                                                                      |

押さえておくべき点：

- **拒否された翻訳は、破損した翻訳ではありません。** 応答にトークンが
  欠けている場合、ファイルは書き込まれず、その言語は拒否として
  数えられます。記事に対する Grok の結果がこれに該当します。非ラテン文字の
  5 言語で、最初の分割部分からインラインコード 4 つと
  URL 3 つが欠落しました。
- **モデルは、たった 1 文を理由に文書全体を拒否することがあります。** Opus 5.5 は
  この README を差異なく翻訳しますが、情報収集記事は一切翻訳しません。
  生物学の短報でガードレールが応答を停止します。ファイルは
  書き込まれず、aipmt が理由を表示します。
- **この保護の仕組みは、見出し、表、フロントマター、本文を
  対象にしていません。** モデルが節を削除しても、ツールはそのファイルを
  問題なく書き込んでしまいます。Mistral がこれに該当します。これらの要素は
  トークンに置き換えられず、現在のガードでは検査しません。
  `scripts/compare_structure.py` は節の欠落を検出しますが、事後の検出です。
- **先頭行のモデルは、現在 Google のサブスクリプションでは提供されていません。**
  Antigravity は 12 月 19 日に Gemini 3.8 Flash を取り下げ、
  `--use_antigravity` は Gemini Helium に切り替わっています。この README の日本語と
  ヒンディー語だけで測定したところ、7 回中 7 回の翻訳で差異がありませんでした。この行は
  特定時点の測定結果として残しており、現在の既定モデルではありません。
- **この README に対する Grok の評価はありません**。CLI セッションが 12 言語の
  処理後に期限切れになり、そのうち 11 言語には差異がありませんでした。途中で中断した測定は評価しません。
- **言語よりも文書の情報密度が影響します。** Grok は通常の
  README では対応できますが、リンクの多い記事では、
  オランダ語を含めて対応できなくなります。

測定日と対象文書：「この README」列は、2026 年 9 月 9 日に、
このファイルの固定した版（785 行、インラインコード 285 個、表の行 89 行）で測定しました。
その後、内容は修正されています。ただし Antigravity と Claude Code の行は、
9 月 26 日に 1.14.0 とともに公開された、より短い版
（600 行、インラインコード 257 個、表の行 85 行）で測定し、API 経由の Claude
Sonnet 5.5、Haiku 5.5、Haiku 4.5 の行は、10 月 18 日に
同じ版で測定しました。「情報量の多い情報収集記事」列は、
9 月 4 日と 5 日に 589 行の記事で実施した測定によるものです。ただし Grok の行は、
9 月 9 日に同じ情報収集記事の別の版で再測定し、Antigravity と
Claude Code の行は 9 月 26 日に同じ記事で、前述の Claude の 3 行は
10 月 18 日に測定しました。完全な表、所要時間、測定手順は、
[詳細な測定結果](#詳細な測定結果)に掲載しています。
## すべてのオプション

| オプション                   | 説明                                                                                                   |
| ------------------------ | ------------------------------------------------------------------------------------------------------------- |
| `--file`                 | 翻訳する単一の Markdown ファイル（`--source_dir` の代替）                                             |
| `--source_dir`           | Markdown ファイルを含む入力ディレクトリ（既定値：`content/posts`）                                   |
| `--target_dir`           | 翻訳済みファイルの出力ディレクトリ（既定値：`traductions_en`）                                    |
| `--source_lang`          | 翻訳元の言語（既定値：`fr`）                                                                                  |
| `--target_lang`          | 翻訳先の言語（既定値：`en`）                                                                                   |
| `--model`                | 使用する特定のモデル                                                                                  |
| `--eco`                  | 低コストのモデルを使用                                                                              |
| `--use_mistral`          | Mistral AI API を使用                                                                                     |
| `--use_claude`           | Claude API を使用                                                                                         |
| `--use_gemini`           | Gemini API を使用                                                                                         |
| `--use_grok`             | xAI（Grok）API を使用 — `XAI_API_KEY` が必要                                                           |
| `--use_codex`            | ChatGPT サブスクリプションの利用枠で Codex CLI を使用                                                    |
| `--use_grok_cli`         | Grok サブスクリプションの利用枠で Grok CLI を使用                                                        |
| `--use_antigravity`      | Google AI Pro または Ultra サブスクリプションの利用枠で Antigravity CLI（`agy`）を使用                       |
| `--use_claude_code`      | Claude Pro または Max サブスクリプションの利用枠で Claude Code CLI（`claude -p`）を使用                      |
| `--use_opencode`         | OpenCode で設定済みのプロバイダーに対して OpenCode（オープンソース）を使用；`--model provider/modèle` が必要 |
| `--use_openrouter`       | OpenRouter を使用 — `OPENROUTER_API_KEY` と `--model fournisseur/modèle` が必要                          |
| `--force`                | 再翻訳を強制                                                                                       |
| `--keep_filename`        | 元のファイル名を保持                                                                          |
| `--news`                 | ニュースモード：英語の引用を保護し、言語ごとのフラグを管理                                      |
| `--add_translation_note` | 翻訳注記を追加                                                                                |
| `--note_position`        | 注記の位置：`top`、`bottom`（既定値）、または `both`                                                     |
| `--note_format`          | 注記の形式：`legacy`（既定値、太字の段落）または `marker`                                            |
| `--include_model`        | 出力ファイルにモデル名を含める                                                            |
| `--reasoning_effort`     | GPT-5.x の推論労力：`none`/`low`/`medium`/`high`/`xhigh`                                         |

9 個の `--use_*` フラグは相互排他的です。2 個を組み合わせると
拒否されます。

## プロバイダー

### API 経由：OpenAI、Mistral、Claude、Gemini、Grok

```bash
aipmt --source_dir content/fr --target_dir content/en --target_lang en             # OpenAI, défaut
aipmt --use_mistral --source_dir content/fr --target_dir content/es --target_lang es
aipmt --use_claude  --source_dir content/fr --target_dir content/de --target_lang de
aipmt --use_gemini  --source_dir content/fr --target_dir content/ja --target_lang ja
aipmt --use_grok    --source_dir content/fr --target_dir content/pt --target_lang pt
```

`--eco` は各プロバイダーの低コスト層に切り替えます。

| プロバイダー    | 高品質（既定）                                                     | 低コスト（`--eco`）      |
| ----------- | -------------------------------------------------------------------- | ------------------------- |
| OpenAI      | `gpt-6.1-terra`                                                      | `gpt-6-luna`              |
| Claude      | `claude-sonnet-5-5`                                                  | `claude-haiku-5-5`        |
| Mistral     | `mistral-large-latest`                                               | `mistral-small-latest`    |
| Gemini      | `gemini-4-hydrogen`                                                  | `gemini-3.1-flash-lite`   |
| Codex       | `gpt-6.1-sol`（`--model` で `gpt-5.6-sol`、`terra`、`luna` も指定可能） | `gpt-5.6-luna`            |
| Grok API    | `grok-4.7`                                                           | `grok-4.3`                |
| Grok CLI    | `grok-4.7`                                                           | 同じ — `--eco` は無効 |
| Antigravity | `gemini-helium-medium`                                               | `gemini-helium-low`       |
| Claude Code | `sonnet`、推論労力 `low`                                               | 同じ — `--eco` は無効 |
| OpenCode    | `--model provider/modèle` が必須                                | 同じ — `--eco` は無効 |
| OpenRouter  | `--model fournisseur/modèle` が必須                             | 同じ — `--eco` は無効 |

既定のモデルには、採用前に測定したうえで、各プロバイダーの最新世代を使用します。
OpenAI では GPT-6、Google では Gemini 4 Hydrogen、
xAI では 1.19.0 以降 Grok 4.7 です。以前のモデルも引き続き
`--model`（`gpt-5.6-terra`、`gemini-3.8-flash`、`grok-4.6` など）で指定でき、
Google の上位モデルである Gemini 4 Argon と Carbon も指定できます。aipmt は
GPT と Grok の推論労力を自動設定し、`--eco` では無効にします。
`--reasoning_effort` で強制指定できます。Gemini には常に、そのモデルが受け付ける
最も低いレベルを設定します。
Gemini API に一時的な障害（503、429、タイムアウト）が発生した場合は、
10 秒、20 秒、40 秒の間隔で最大 3 回呼び出しを再試行します。応答がない試行は
5 分で打ち切り、同じように再試行します。
そのため、サーバーが応答しない場合でも無期限に停止することはなく、
最長でも 20 分程度でそのセグメントが失敗します。

### ChatGPT サブスクリプションでの利用：`--use_codex`

公式の Codex CLI を操作します。翻訳は ChatGPT サブスクリプションの
利用枠から差し引かれ、API キーも従量課金も不要です。

```bash
pip install openai-codex-cli-bin   # package officiel OpenAI (~250 Mo), ou : npm install -g @openai/codex
codex login
aipmt --use_codex --eco --file README.md --target_dir . --target_lang it
```

- 実行ファイルは `CODEX_BIN`、次に `PATH`、最後に
  `openai-codex-cli-bin` パッケージの順で検索します。`~/.codex/auth.json` は一切読みません。
- `OPENAI_API_KEY` と `CODEX_API_KEY` はサブプロセスの環境から
  削除されます。キーが存在しても API に切り替わることはありません。
- 各セグメントは、5 時間の利用枠で少なくとも 1「メッセージ」を消費します。
  検証に失敗して再試行した場合は 2 メッセージです。OpenAI が公表している
  Plus プランでの目安は、`gpt-5.6-luna`（`--eco`）が 5 h あたり
  250～2,000 メッセージ、`gpt-5.6-sol` が 10～100 メッセージです。
- 1.16.3 までの既定モデルである `--model gpt-5.6-sol`、`--model gpt-5.6-terra`、
  `--model gpt-5.6-luna` もサブスクリプション経由で利用できます。
- サーバーが 429 を返してもファイルは失われません。Codex が自動で再接続し、
  aipmt はターンの終了を待ちます。最終的に 429 が解消しない場合は、
  30 秒、次に 60 秒待ってセグメントを再試行します。アカウントに利用権限のない
  モデルを指定すると、400「ChatGPT アカウントで Codex を使用する場合、このモデルはサポートされません」
  が返されます。
- API より遅く、文書が長いほど差が広がります。この README では、
  `gpt-5.6-sol` の言語あたりの中央値が 6 min 46 s で、
  `gemini-3.7-flash` は 36 s です。
- CI では拒否されます（`CI` または `GITHUB_ACTIONS` が定義されている場合）。
  サブスクリプションの認証には個人用のセッションファイルを使用するため、
  共有ランナーに置くべきではありません。
- 変数：`CODEX_BIN`、`CODEX_TIMEOUT`（セグメントあたりの秒数、既定値 600）。

### Grok サブスクリプションでの利用：`--use_grok_cli`

公式の Grok Build CLI を使い、SuperGrok または
X Premium+ のサブスクリプションで同じ仕組みを利用します。

```bash
curl -fsSL https://x.ai/cli/install.sh | bash
grok login                                      # ou : grok login --device-code
aipmt --use_grok_cli --file README.md --target_dir . --target_lang pl
```

- **Codex より隔離が弱い点に注意してください。** 多くの最近の Linux 環境では
  Grok の OS サンドボックスが適用されず（AppArmor、コンテナランタイムの
  ソケット）、適用できないプロファイルを指定すると、通知なしに隔離されない状態で
  起動します。そのため、スクリプトは既定ではプロファイルを要求せず、その旨を表示し、
  CLI の `--deny` ルールと、すべてに一致する `*` ルールに依存します。
  これは、保護を黙って解除する代わりに起動を拒否する唯一の層です。
  `GROK_TRANSLATE_SANDBOX=read-only` は OS サンドボックスを必須にし、
  マシンが要件を満たせない場合は起動に失敗します。
- 利用枠は週単位で、Chat、Imagine、Voice と共有されます。
  残量を確認するコマンドはないため、バッチ処理が通知なしに会話用の利用枠を
  消費する場合があります。
- 変数：`GROK_BIN`、`GROK_HOME`（CLI のディレクトリ、既定値 `~/.grok`）、
  `GROK_TIMEOUT`（既定値 900）、`GROK_TRANSLATE_SANDBOX`。

### Google サブスクリプションでの利用：`--use_antigravity`

Antigravity の公式 CLI である `agy` でも同じ仕組みを利用できます。
Google AI Pro または Ultra の契約者は、トークン単位の課金ではなく、
サブスクリプションの利用枠から翻訳分が差し引かれます。この利用枠を使えるのは
この方法だけです。Gemini CLI は 2026 年 6 月 18 日以降、これらのアカウントに
対応していません（[告知](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)）。
また、Antigravity の SDK は API キーまたは Google Cloud プロジェクトしか受け付けません。

```bash
# agy 1.2.11 ou plus récent : https://antigravity.google/docs/cli/install/
agy                                  # une fois : se connecter avec le compte de l'abonnement
aipmt --use_antigravity --file README.md --target_dir . --target_lang en
agy -p /usage --output-format json   # quota restant, sans en consommer
```

- **課金につながる経路を一切残しません。** agy に渡す環境変数は、
  `PATH`、言語とタイムゾーン、端末、ユーザー情報、プロキシと証明書、
  セッションバスに関する限定的な許可リストのみで、キーは一切渡しません。
  一部の環境変数は、何も表示せずに呼び出し先を切り替えるためです
  （測定では、ある変数は文書を第三者のゲートウェイへ送り、別の変数は課金対象の
  Google Cloud プロジェクトへ送りました）。拒否リスト方式では、見直すたびに
  見落としが見つかりました。各セグメントの処理前に、利用枠を消費しない
  `agy -p /config` によって、有料の AI クレジットが無効で、API キーも
  Google Cloud プロジェクトもないことを確認する必要があります。設定が欠けている
  場合も拒否し、条件を満たさなければ何も翻訳しません。さらに、各呼び出しのログで
  サブスクリプションの使用（`authMethod=consumer`）を確認できなければ、
  応答を拒否します。
- **隔離。** 各呼び出しは、非公開の使い捨てホームディレクトリ内で、
  ツールを持たない翻訳エージェントによって実行されます。既存の agy の設定、
  ルール、プラグイン、MCP サーバー、フックは持ち込まれず、履歴にも何も追加されません。
  ログイン情報はキーリングに保持され、aipmt が読むことはありません。
  エージェントが見つからない場合、agy は通知なしにコーディング用エージェントと
  そのツールへ切り替わります。そのため、正しいエージェントを使っていることが
  ログの独立した 1 行で確認できなければ拒否します。文書内でそのメッセージを
  引用しても、確認の代わりにはなりません。
- **プラットフォーム**：キーリングのあるセッション内の Linux
  （D-Bus セッションバス、Secret Service）。macOS も受け付けますが、測定はしていません。
  Windows では、各呼び出しを隔離する環境変数を agy が読み取らないため拒否します。
  セッションバスのない Linux（SSH セッション、コンテナ、サーバー）でも拒否します。
  この環境では agy がトークンを `~/.gemini` 内のファイルに保存しますが、
  隔離によってそのファイルが見えなくなるためです。ログインコードを 1 分待つ代わりに、
  起動前に理由を示して拒否します。
- **モデル**：`agy models` にあるモデルです。Gemini は名前に推論労力を含みます
  （`gemini-helium-medium` など）。接尾辞のない名前は呼び出し前に拒否され、
  `--reasoning_effort` は無効です。agy が Gemini 3.8 Flash の提供を終了して以降、
  既定値は `gemini-helium-medium`、`--eco` では `gemini-helium-low` です。
  12 月 19 日にこの README を日本語とヒンディー語で測定したところ、
  既定モデルでは 7 回中 7 回の翻訳で差異がなく、`--eco` では 7 回中 6 回で差異がなく、
  残る 1 回は太字の単語 1 語の違いでした。Gemini 4 Hydrogen（`gemini-4-hydrogen-medium` など）は
  この利用枠を共有し、消費量が多くなります。中程度の推論労力では、
  5 時間の利用枠の消費率が 0.68 ポイントに対して 1.33 ポイントです。
  より高価な Gemini 4 Neon と Carbon は `--model` で利用できますが、
  ここでは測定していません。Claude には独立した、はるかに小さい利用枠があり、
  測定では 1 回の呼び出しで 5 時間の利用枠の約 1 % を消費しました。
- **利用枠**：グループごとに 5 時間と週単位の枠があり、
  トークンのコストに比例して消費します。著者のアカウントで、
  62,000 文字のこの README を測定したところ、5 時間の利用枠の消費率は
  `gemini-helium-medium` で 0.68 ポイント、`gemini-helium-low` で 0.50 ポイントでした。
  週単位の上限は契約層によって異なります。再試行は agy が再試行可能と
  判定した場合に行います。それ以外では、利用枠を使い切った場合に再試行することはありません。
  `/usage` に表示されるリセット時刻まで、各ファイルの処理が失敗します。
- **API より低速**：測定に使用した情報量の多い記事では、言語あたりの中央値は
  1.19.1 までの既定モデルである `gemini-3.8-flash-medium` で 3 min 59 s、
  `gemini-3.7-flash-medium` で 3 min 14 s でした。一方、API 経由の Gemini 3.7
  Flash は 1 min 18 s でした。
- **中断**：Ctrl-C または端末を閉じる操作で、コマンドとともに agy も停止します。
  利用枠を消費しながらターンの終了まで動き続けることはありません。
  Codex、Grok CLI、OpenCode も同様です。`nohup` の下では翻訳が継続します。
- CI では拒否されます（`CI` または `GITHUB_ACTIONS` が定義されている場合）。
  ログイン情報が個人のキーリングにあるためです。ランナー上では、
  `--use_gemini` を `GOOGLE_API_KEY` とともに使用してください。
- 変数：`AGY_BIN`（なければ `PATH`、次に `~/.local/bin/agy`）、
  `AGY_TIMEOUT`（起動時間を含むセグメントあたりの秒数、既定値 900）。

**利用規約：責任を負うのはご自身のアカウントです。**
[Antigravity の利用規約](https://antigravity.google/terms)（第 6 節）と
[よくある質問](https://antigravity.google/docs/faq/)では、Antigravity のログイン情報を使用して
第三者のソフトウェアからサービスにアクセスすることを禁止しています。
Claude Code、OpenClaw、OpenCode が例示されており、違反するとアカウントが
停止される可能性があります。aipmt はトークンを読み取ったり再利用したりせず、
Google がスクリプトや CI 向けに文書化している
[ヘッドレスモード](https://antigravity.google/docs/cli/headless/)で公式の実行ファイルを起動します。
Google の担当者は、自分の作業のためにローカルスクリプトから `agy -p` を
起動することを「標準的」と評価しています
（[公式フォーラム、2026 年 9 月 25 日、契約上の効力を持たない回答](https://discuss.ai.google.dev/t/is-using-the-official-agy-cli-through-a-local-mcp-server-with-third-party-ai-agents-permitted/184829)）。
ただし、このツールのように配布されるものについて明確に判断した文書はありません。

**公開文書のみを使用してください。** 同じ規約の第 5 節によると、
やり取り（プロンプト、応答、メタデータ）は、Google の製品や機械学習の改善に
使用され、人間によって確認される場合があります。有料サブスクリプションも対象です。
除外するには `enableTelemetry` の設定を使いますが、その効果は文書化されておらず、
aipmt はこの設定を行いません。agy の既存の設定は隔離環境に引き継がれません。
機密情報は一切送信しないでください。
### Claude サブスクリプションの利用：`--use_claude_code`

Claude Code の公式 CLI である `claude` を `-p` モードで使う場合も同じ仕組みです。
Claude Pro または Max の利用者は、翻訳がトークン単位で課金される代わりに、
サブスクリプションの利用枠から差し引かれます。
従量課金の Anthropic API である `--use_claude` と混同しないでください。

```bash
claude                                   # une fois : /login avec le compte de l'abonnement
aipmt --use_claude_code --file README.md --target_dir . --target_lang en
```

- **有料経路は一切残さず、呼び出しごとにそれを確認します。** Claude
  Code に環境から渡されるのは、限定された変数の一覧だけです。API キー、
  トークン、クラウドプロバイダー、aipmt の起動元となる Claude Code セッションの
  識別情報は渡されません。最初のセグメントの処理前に、`claude auth status` が
  Console キーを使わないサブスクリプション接続を示し、利用枠を
  消費しない `/usage` がそれを確認する必要があります。さらに各呼び出しも
  初期化イベントで確認し、確認できなければ応答は拒否されます。
- **「追加使用量」を無効にしてください**（claude.ai、設定 → 使用量）。
  費用をゼロユーロに保つためです。有効な場合、時間枠の利用枠を使い切ると
  自動的に引き継ぎ、エラーを表示せずに課金されます。呼び出しの利用枠レポートに
  それが示されると aipmt は翻訳を停止しますが、その呼び出し自体はすでに計上されています。
- **利用枠は Claude Code のセッションと共有されます。** 各呼び出しは
  5 時間枠と週間枠の使用状況を報告します。80 % を超えると
  （`AIPMT_CLAUDE_MAX_UTILIZATION`）、作業用の枠を使い切らないよう、
  新たなセグメントは開始されません。
- **隔離。** 各呼び出しはツールなしで、専用の使い捨てディレクトリ内で
  実行され、カスタマイズは無効です。`CLAUDE.md`、プラグイン、
  フック、MCP サーバー、設定は読み込まれず、セッションの内容も保存されません。
  添付ファイル機能も無効です。文書内の `@chemin` は
  テキストのままで、ファイルを開きません（実測済み）。
- **モデル**：既定は `sonnet`、推論強度は `low` で、`--eco` でも同じです。
  `--eco` はこの経路には影響しません。同じ文書で測定したところ、`haiku` は
  推論を止められないため 2 倍の時間がかかる一方、
  費用はわずかに低い程度でした。また `opus` は生物学関連の内容を拒否します
  （次の項目）。どちらも `--model` で利用でき、これらの別名は
  各系列の最新モデルを指します。`fable` と `[1m]` の派生版は
  有料クレジットを消費するため拒否されます。`--reasoning_effort` は推論強度を設定しますが、
  翻訳では効果がなく、実測した推論量はゼロかほぼゼロです。
- **Opus は一部の生物学関連コンテンツを拒否します。** 安全制御が
  Sonnet より厳しく、Anthropic のエラーメッセージには
  「生物学研究に近い作業を検出することがある」と記されています。実測では、
  生成された 279 個の分子に関する短いニュース記事が原因で、14 言語すべてで
  記事全体が拒否されました。ファイルは書き込まれません。aipmt は途中で切れた応答を拒否し、
  安全制御が原因であることを示して、`--model sonnet` を勧めます。
- CI（`CI` または `GITHUB_ACTIONS` が設定されている場合）と Windows では拒否されます（未測定）。
- 変数：`AIPMT_CLAUDE_BIN`（未設定なら `PATH`、次に `~/.local/bin/claude`）、
  `AIPMT_CLAUDE_TIMEOUT`（セグメントあたりの秒数、既定値 900）、
  `AIPMT_CLAUDE_MAX_UTILIZATION`（既定値 0.8）、`CLAUDE_CONFIG_DIR`（Claude Code の
  アカウント。プロジェクトの `.env` からは取得しません）。作業ディレクトリは
  `XDG_CACHE_HOME/aipmt/claude-code` 配下です（既定値 `~/.cache`）。

**利用規約：責任を負うのはご自身のアカウントです。**
[Claude Code の法的事項ページ](https://code.claude.com/docs/en/legal-and-compliance)は、
「エンドユーザーが自身の Claude サブスクリプションを使って、改変されていない Claude Code バイナリに
サインインすること」を禁止していません。aipmt が行うのはこれであり、
公式バイナリを起動し、トークンは一切読み取りません。一方、Anthropic は
「サードパーティー開発者が […] ユーザーに代わって Free、Pro、Max プランの
認証情報を使い、リクエストを中継することを許可しない」としており、
「オープンソースプロジェクトを含む」サードパーティーのツールには API キーを推奨し、
その使用量を有料クレジットから差し引く権利を留保しています
（[Claude ヘルプ](https://support.claude.com/en/articles/13189465-logging-in-to-your-claude-account)）。
配布されたツールがバイナリを起動する場合について、明確に判断できる記述はありません。

**データ**：Free、Pro、Max のアカウントでは、プライバシー設定で許可されている場合、
Claude Code もモデルの学習対象になります
（[データに関するページ](https://code.claude.com/docs/en/data-usage)）。aipmt は
ローカルに会話記録を保存しません（`--no-session-persistence`）。機密情報は
渡さないでください。

### 好みのプロバイダーへ：`--use_opencode`

[OpenCode](https://opencode.ai) はオープンソース（MIT）のコーディングエージェントで、
内部で設定したプロバイダーへリクエストを振り分けます。API キー、サブスクリプション、
OpenCode Zen ゲートウェイ（アカウント不要の無料モデル）、ローカルモデルに対応します。
ここでは Zen と Ollama の 2 経路を最初から最後まで測定しました。

```bash
curl -fsSL https://opencode.ai/install | bash   # ou : npm install -g opencode-ai
opencode models                                 # les modèles, au format provider/modèle
opencode auth login                             # facultatif : brancher un fournisseur

# gratuit, sans compte ni clé — données utilisables pour l'entraînement
aipmt --use_opencode --model opencode/mimo-v2.5-free --file README.md --target_dir . --target_lang en
# local, hors ligne
aipmt --use_opencode --model ollama/qwen2.5:7b --file README.md --target_dir . --target_lang de
# sur un abonnement déjà payé
aipmt --use_opencode --model github-copilot/gpt-5 --file README.md --target_dir . --target_lang ja
```

`--model` は必須です。指定しないと、OpenCode はやり取りが学習に
使われる可能性のある無料モデルへフォールバックします。
その選択を利用者に代わって行うことはありません。

各呼び出しの隔離：

- 利用者の設定より優先されるインライン設定で、すべてのツールを禁止した
  `aipmt` エージェントを定義します（`permission: { "*": "deny" }`）。セッション共有は
  無効にし、`--pure` を使い、`--auto` は使いません。
- 空の使い捨て作業ディレクトリを使い、`OPENCODE_DISABLE_PROJECT_CONFIG` と
  `OPENCODE_DISABLE_CLAUDE_CODE` を設定します。これらがないと、OpenCode は
  現在のディレクトリの `AGENTS.md` と `~/.claude/CLAUDE.md` をプロンプトに挿入します。
  グローバルの `~/.config/opencode/AGENTS.md` は引き続き挿入されます。OpenCode では
  除外できません。
- 出力の要件：終了コードが 0、`error` イベントなし、ツール呼び出しなし、
  最終ステップが `stop`、空でないテキスト、そして `aipmt` エージェントが
  実際に読み込まれていること。不明な `--agent` を指定しても OpenCode は失敗せず、
  通知なしでコーディングエージェントにフォールバックします。
- `aipmt` のキーは、OpenCode 自体のキーである `OPENCODE_API_KEY` を除いて
  渡されません。プロバイダーは `aipmt` の `.env` ではなく、
  OpenCode 内で設定します。

留意点：

- Zen の無料モデルは入れ替わりがあり、制限は文書化されておらず、
  やり取りが学習に使われる可能性があります。公開文書向けであり、非公開の内容には使わないでください。
- ローカルモデルには最低 16 k トークンのコンテキストが必要です。セグメントは
  最大 16,000 文字あります。Ollama では 4,096 に設定されていることが多いため、
  `PARAMETER num_ctx 32768` を指定した `Modelfile` を使ってください。
- `--eco` は効果がありません。`--reasoning_effort` は OpenCode の
  `--variant` としてそのまま渡されます。
- OpenCode は各セッションを `~/.local/share/opencode/` に記録します。
- 変数：`OPENCODE_BIN`（未設定なら `PATH`、次に `~/.opencode/bin/opencode`）、
  `OPENCODE_TIMEOUT`（セグメントあたりの秒数、既定値 600）。`OPENCODE_CONFIG` は
  そのまま OpenCode に渡されます。

`~/.config/opencode/opencode.json` に記述する、Ollama 経由のローカルモデルの例：

```bash
ollama pull gpt-oss:20b
printf 'FROM gpt-oss:20b\nPARAMETER num_ctx 32768\n' > gpt-oss-20b-32k.Modelfile
ollama create gpt-oss-20b-32k -f gpt-oss-20b-32k.Modelfile
```

```json
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "ollama": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "Ollama (local)",
      "options": { "baseURL": "http://127.0.0.1:11434/v1" },
      "models": {
        "gpt-oss-20b-32k": {
          "name": "gpt-oss 20B (32k, sans réflexion)",
          "limit": { "context": 32768, "output": 8192 },
          "options": { "reasoningEffort": "none" }
        }
      }
    }
  }
}
```

`reasoningEffort: "none"` は、Ollama がこれらのモデルで既定で有効にする推論を
無効にします。この推論は Modelfile では無効にできません。6 語の文での
実測では、このオプションなしで推論 919 トークンと 68 秒、ありでは 9 トークンでした。

### 400 を超えるモデルへ：`--use_openrouter`

OpenRouter は、共通のクレジット残高で従量課金されるルーターで、
サードパーティーがホストするモデルに接続します。ここで扱うほかの
プロバイダーにはない、中国のオープンモデルも含まれます。

```bash
aipmt --use_openrouter --model z-ai/glm-5.2 --file README.md --target_dir . --target_lang en
```

`--model` は必須です。課金が発生する前に行う事前確認で、
ルーティング特有の 2 点に対応します。

- **同じモデルが、上限の異なる数十のホスティング事業者から提供されます。**
  `z-ai/glm-5.3-flash` では 23 社あり、そのうち 1 社は出力が
  2,048 トークンに制限されています。事前確認では `/api/v1/models/{modèle}/endpoints` を読み、
  出力上限が 8,000 トークン未満の事業者と稼働状態が悪化している事業者を除外し、
  残りを `allow_fallbacks: false` で固定します。
- **推論は出力と同じ単価で課金されます。** `z-ai/glm-5.2` の
  「OK」という応答では、2 トークンに対して 107 トークンでした。既定では無効にし、
  推論が必須のモデルには、受け入れ可能な最低の推論強度を指定します。
  カタログの既定値では、翻訳が終わる前に出力枠を使い切る可能性があるためです。
  `--reasoning_effort` は引き続き優先されます。

```
→ OpenRouter : 30 hébergeur(s) épinglé(s) sur 33, contexte 1048576 tokens,
  sortie plafonnée à 32768, raisonnement coupé
```

- コンテキスト枠はカタログから取得します。16,400 トークン未満のモデルは
  呼び出し前に拒否されます。プロンプトとセグメント用に 8,400、
  出力用に最低 8,000 が必要です。
- スラッグがカタログにない場合、カタログに接続できない場合、必要な上限を
  満たすホスティング事業者がない場合は、コマンドを停止します。
- 出力が空の `finish_reason=length` は、途中切れではなく推論による
  予算の消費です。メッセージで区別します。
- `--eco` は効果がありません。
- 変数：`OPENROUTER_API_KEY`（<https://openrouter.ai/keys>）、
  `OPENROUTER_BASE_URL`（既定値 `https://openrouter.ai/api/v1`、`https://`
  が必須）、`OPENROUTER_TIMEOUT`（既定値 900）、`OPENROUTER_PREFLIGHT_TIMEOUT`
  （既定値 30）。

### 翻訳に関する注記

`--add_translation_note` は、`bottom`（既定）、`top`（フロントマターの後）、
または `both`（`--note_position`）に注記を追加します。形式は `legacy`（太字の
段落、既定）または `marker`（`--note_format`）です。`marker` 形式は、
表示されない Markdown の参照定義
`[ai-translation-note-<placement>]: <> "v=1 source=… target=… model=… date=…"`
と、その後に続く太字の引用で構成されます。GitHub で読めるほか、ビルド時に
remark プラグインで処理できます。

```bash
aipmt --file article.mdx --target_lang en --add_translation_note --note_format marker --note_position top
```

## 詳細な測定結果

測定はすべて `aipmt` で実際に翻訳を実行した結果で、対象は
14 言語です：en、es、de、it、pt、nl、pl、sv、ro、ja、ko、zh、ar、hi。
**書き込み済み**は検証を通過したファイル数、**差異なし**は
`scripts/compare_structure.py` が何も検出しなかったファイル数です。セクション、小見出し、
リンク、異なる URL、コードブロック、インラインコード、表の行、
引用ブロック、太字の語の数が一致していることを示します。

「差異なし」は「何も検出されなかった」という意味で、「同一」という意味ではありません。
比較処理は要素の数を数えるだけで、内容は読みません。レベル 4 の見出しの削除、
インラインコードの内容の置き換え、旗の差し替え、余分な閉じ括弧によって
どこにも移動できなくなった内部リンク
`[texte]((#ancre))` は検出しません。また、言語の正しさも判断しません。

### 情報量の多い動向記事、`--news` モード

[jls42.org の AI 動向記事](https://jls42.org/fr/news)の 1 号：
589 行、140 リンク、21 セクション、保護された英語の引用 3 件。
2026 年 9 月 4 日と 5 日に実施した測定です。

| モデル                                          | アクセス方法              | 書き込み済み | 差異なし   | 言語あたりの中央値 |
| ----------------------------------------------- | ------------------ | ------- | ------------ | -------------- |
| `gemini-3.7-flash`                              | Google API         | 14/14   | ✅ **14/14** | 1 min 18 s     |
| `gemini-3.8-flash-medium` (`--use_antigravity`) | Google サブスクリプション  | 14/14   | ✅ **14/14** | 3 min 59 s     |
| `gemini-3.7-flash-medium` (`--use_antigravity`) | Google サブスクリプション  | 14/14   | ✅ **14/14** | 3 min 14 s     |
| `claude-sonnet-5-5`                             | Anthropic API      | 14/14   | ✅ **14/14** | 3 min 37 s     |
| `gpt-5.6-sol` (`--use_codex`)                   | ChatGPT サブスクリプション | 14/14   | ✅ **14/14** | 11 min 28 s    |
| `z-ai/glm-5.2`                                  | OpenRouter         | 14/14   | ✅ **14/14** | 5 min 37 s     |
| `qwen/qwen3.8-flash`                            | OpenRouter         | 14/14   | ✅ **14/14** | 26 min 23 s    |
| `sonnet` (`--use_claude_code`)                  | Claude サブスクリプション  | 14/14   | ⚠️ 13/14     | 6 min 49 s     |
| `claude-sonnet-5`                               | Anthropic API      | 14/14   | ⚠️ 11/14     | 6 min 31 s     |
| `haiku` (`--use_claude_code`)                   | Claude サブスクリプション  | 14/14   | ⚠️ 11/14     | 15 min 54 s    |
| `claude-haiku-5-5`                              | Anthropic API      | 14/14   | ⚠️ 11/14     | 2 min 54 s     |
| `claude-haiku-4-5`                              | Anthropic API      | 14/14   | ⚠️ 7/14      | 6 min 00 s     |
| `opencode/mimo-v2.5-free`                       | OpenCode Zen       | 13/14   | ❌ 11/14     | 9 min 27 s     |
| `qwen/qwen3.7-flash`                            | OpenRouter         | 13/14   | ❌ 8/14      | 10 min 09 s    |
| `ollama/gpt-oss-20b-32k`                        | ローカル              | 10/14   | ❌ 7/14      | 12 min 39 s    |
| `mistral-large-latest`                          | Mistral API        | 11/14   | ❌ 5/14      | 5 min 32 s     |
| `deepseek/deepseek-v4-flash-0731`               | OpenRouter         | 4/14    | ❌ 3/14      | 37 min 27 s    |
| `grok-4.6` (`--use_grok_cli`)                   | Grok サブスクリプション    | 1/14    | ❌ 1/14      | 23 min 11 s    |
| `opus` (`--use_claude_code`)                    | Claude サブスクリプション  | 0/14    | ❌ 0/14      | —              |

Grok は 9 月 9 日に、同じ動向記事の別の号
（356 行）で再測定しました。14 言語中 9 言語を書き込み、8 言語で差異なしでした。
冒頭の表にはこの数値を記載しています。途中で中断した 3 回の測定は
含めていません。`qwen3.5-27b`（9 言語）と `kimi-k2.6`（4 言語）はクレジット不足、
`z-ai/glm-5.3-flash` は推論設定が原因で 2 件失敗しましたが、
その設定は現在のプロバイダー実装で修正されています。OpenRouter の行は、
`--use_openrouter` 導入前のルーターの既定設定で測定しました。`z-ai/glm-5.2` は
提供版のプロバイダー実装で再測定し、同じ 14/14 でした。数値は
9 月 10 日に現在の比較処理で再計算しました。`qwen3.8-flash` と
`qwen3.7-flash` は初回公開時よりそれぞれ 1 言語増え、ほかは変わっていません。

`--use_antigravity` の行は 9 月 26 日に同じ
記事を使い、4 翻訳を並列実行して測定しました。午前に `gemini-3.7-flash-medium`、
午後に `gemini-3.8-flash-medium` を測定しました。英語では、どちらも
引用の下にあるフランス語訳の 3 行を自ら削除し、旗を勝手に追加することなく、
英語の引用もそのまま保持しました。予備のクリーンアップ処理は何もする必要が
ありませんでした。`--eco`（`gemini-3.7-flash-low`）では、4 言語
（en、ja、ar、hi）のみを測定し、4 言語中 4 言語を書き込み、すべて差異なし、
中央値は 1 分 52 秒でした。同日、より新しい 9 月 25 日号
（438 行、英語の引用 2 件）でも追加検証しました。ブログの外で
`gemini-3.7-flash-medium` を使って翻訳した結果、14 言語中 14 言語を書き込み、
すべて差異なし、言語あたり 87～128 秒でした。

`--use_claude_code` の行は 9 月 26 日に同じ
記事を使い、4 翻訳を並列実行し、推論強度 `low` で測定しました。`sonnet` では、
14 言語すべてで英語の引用がそのまま保持され、英語ではモデルが
フランス語訳の行を自ら削除し、旗も勝手に追加しませんでした。
`opus` はどの言語も書き込みませんでした。結合部位向けに生成された
279 個の分子に関する短い記事が原因で、すべての言語で安全制御が
最後のセグメントの応答を停止しました。この短い記事だけを送っても、
「生物学」の分類で拒否されます。`sonnet` はすべての言語で翻訳しました。`haiku` は
14 言語を書き込みましたが、3 言語（en、pl、ro）でセクション見出しが
レベル 2 からレベル 1 に変わりました。推論を止めることができず、
出力トークンの 61 % を推論が占めるため、`sonnet` の 2 倍以上の時間がかかりました。

`claude-sonnet-5-5`、`claude-haiku-5-5`、`claude-haiku-4-5` の行は、
10 月 18 日に Anthropic API を使い、同じ記事でモデルごとに
4 翻訳を並列実行して測定しました。Sonnet 5.5 は推論の無効化を受け付けません。
aipmt は受け入れ可能な最低の設定を送り、応答には推論が含まれません。
14 言語すべてを書き込み、差異もセグメントの再処理もありませんでした。
英語ではフランス語訳の行を自ら削除し、旗も勝手に追加せず、
英語の引用はすべての言語でそのまま保持されました。Haiku 5.5 は適応型推論を
有効にして測定しました。推論を無効にすると段落全体をフランス語のまま残し、
検証で拒否されました。書き込まれたのは 14 言語中 3 言語です。2 つの Haiku は
同じ短い記事でつまずきました。Haiku 5.5 は日本語、韓国語、
中国語で見出しのレベルを変えたり重複させたりし、Haiku 4.5 は 7 言語で
レベル 1 に変え、日本語ではフランス語のまま残しました。2 文書を
14 言語に翻訳する費用は、Haiku 4.5 が 3.67 $、
Haiku 5.5 が 0.57 $、Sonnet 5.5 が 9.21 $ です。
### このプロジェクトのREADME、標準Markdown

2026年9月9日に固定した版：785行、285個のインラインコード、40個の
ブロック終端、89行の表。4件の翻訳を並列実行。

| モデル                                          | 出力済み | 差異なし | 言語ごとの中央値 | 差異の内容                                                           |
| ----------------------------------------------- | ------- | ---------- | -------------- | ------------------------------------------------------------------------ |
| `gemini-3.8-flash-medium` (`--use_antigravity`) | 14/14   | ✅ 14/14   | 1 min 43 s     | なし                                                                     |
| `opus` (`--use_claude_code`)                    | 14/14   | ✅ 14/14   | 1 min 48 s     | なし                                                                     |
| `haiku` (`--use_claude_code`)                   | 14/14   | ✅ 14/14   | 4 min 02 s     | 比較ツール上はなし；内部リンクの重複（en）                   |
| `claude-sonnet-5-5`                             | 14/14   | ✅ 14/14   | 1 min 18 s     | なし                                                                     |
| `claude-haiku-4-5`                              | 14/14   | ✅ 14/14   | 2 min 06 s     | なし                                                                     |
| `gemini-3.7-flash`                              | 14/14   | ⚠️ 13/14   | 36 s           | 太字の単語1個（ja）                                                      |
| `gemini-3.7-flash-medium` (`--use_antigravity`) | 14/14   | ⚠️ 13/14   | 1 min 22 s     | 太字の単語1個（ko）                                                      |
| `sonnet` (`--use_claude_code`)                  | 14/14   | ⚠️ 13/14   | 2 min 20 s     | 表の1行が直前の行に連結（ar）                         |
| `claude-sonnet-5`                               | 14/14   | ⚠️ 12/14   | 2 min 56 s     | リンク1個（sv）、太字の単語1個（zh）                                        |
| `gpt-5.6-sol` (`--use_codex`)                   | 14/14   | ⚠️ 12/14   | 6 min 46 s     | 太字の単語1個（ar, ja）                                                  |
| `z-ai/glm-5.2` (OpenRouter)                     | 14/14   | ⚠️ 11/14   | 2 min 34 s     | 太字の単語1個（hi, ja, ko）                                              |
| `qwen/qwen3.7-flash`                            | 14/14   | ⚠️ 10/14   | 2 min 17 s     | アラビア語でインラインコード40個が追加；太字（hi, ja, ko）                   |
| `claude-haiku-5-5`                              | 12/14   | ❌ 12/14   | 1 min 14 s     | 2言語で拒否（ar, hi）：返された結果でインラインコードが欠落        |
| `mistral-large-latest`                          | 14/14   | ❌ 1/14    | 2 min 44 s     | セクション1個が欠落（ar, hi, ko）；コードブロックが追加（ja, ko, ro, zh） |

中断された2回の測定は集計に含めていません。Grokは12言語の後にCLIセッションが期限切れ
となり（11言語は差異なし）、`qwen3.8-flash`は2言語の後にホスティング
事業者からHTTP 429が返されました。`opencode/mimo-v2.5-free`と`ollama/gpt-oss-20b-32k`は
この版では再測定していません。277行短かった9月4日と5日の版では、
それぞれ14件中9件の翻訳を出力し、そのうち差異なしはそれぞれ7件
と1件でした。

`--use_antigravity`と`--use_claude_code`の行は、固定した版ではなく、
9月26日に1.14.0とともに公開された版で測定しました。また、
`claude-sonnet-5-5`、`claude-haiku-5-5`、`claude-haiku-4-5`の行は10月18日に、
同じ版で測定しました。600行、257個のインラインコード、30個のブロック終端、85行の
表です。185行
短いため、ほかの行と条件を揃えて比較することはできませんが、
これらの行同士は比較できます。比較ツールが確認しない内部リンクについては、
`gemini-3.8-flash-medium`は14言語すべてで保持し、
`gemini-3.7-flash-medium`はイタリア語で破損させました。
`sonnet`と`opus`はすべてで保持し、`haiku`は
英語で重複させました。`claude-sonnet-5-5`と`claude-haiku-4-5`は
14言語すべてで保持し、`claude-haiku-5-5`は出力した12言語で保持しました。

### 有名なプロジェクトの4つのREADME

FastAPI、Ollama、tldr-pages、Vue.jsをGitHubからそのまま取得しました。
前の2つよりも容易な文書です。この測定では苦戦していたモデルを
対象とし、Geminiを比較基準にしています。

| モデル                    | 対象範囲                  | 出力済み | 差異なし   |
| ------------------------- | -------------------------- | ------- | ------------ |
| `gemini-3.7-flash`        | 4プロジェクト × 14言語     | 56/56   | ✅ **55/56** |
| `opencode/mimo-v2.5-free` | 4プロジェクト × 14言語     | 55/56   | ❌ 47/56     |
| `grok-4.6` （サブスクリプション）   | 4プロジェクト × ar, hi, ja, zh | 16/16   | ❌ 14/16     |
| `ollama/gpt-oss-20b-32k`  | 4プロジェクト × ar, hi, ja, zh | 15/16   | ❌ 9/16      |

### これらの測定の限界

- **網羅的なランキングではありません**：OpenRouterだけでも400を超える
  モデルが提供されていますが、測定したのは15前後です。
- **所要時間は目安です**：測定によって3～6件の翻訳を並列実行しており、
  提供元の処理速度も時間帯によって変動します。
- **特定の時点での観測結果です**：モデルは同じ名前のまま変化し、皆さんの
  文書も私たちのものとは異なります。

ご自身の文書で再測定するには、ファイルの内容を固定したコピーに対して実行します。

```bash
aipmt --file reference.md --target_dir out/ --source_lang fr --target_lang ja --use_gemini --force
aipmt --file veille.mdx   --target_dir out/ --source_lang fr --target_lang ja --use_gemini --news --force
python scripts/compare_structure.py reference.md out/reference-ja.md
# « structure identique », ou la liste des écarts — sortie 0 si identique, 1 sinon
```

## 貢献する

```bash
git clone https://github.com/jls42/ai-powered-markdown-translator.git
cd ai-powered-markdown-translator
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt   # les dépendances, lock entièrement épinglé
pip install -e .                  # le paquet lui-même, en mode éditable
```

この2行はどちらも必要です。`pip install -e .`がないと、`python -m aipmt`は
`No module named aipmt`と応答します。

品質確認ツールの導入は任意ですが、推奨します。

```bash
pipx install pre-commit               # hors venv — absent des requirements
pip install -r requirements-dev.txt   # detect-secrets, pip-audit, mypy, lizard
pre-commit install                    # hooks rapides à chaque commit
pre-commit install --hook-type pre-push  # mypy, SAST, pip-audit, tests avant chaque push
```

リポジトリ内の28件の翻訳（READMEとCHANGELOG、14言語）は、
`./regen_translations.sh --force`で再生成できます。既定ではChatGPTのサブスクリプションでCodexと
`gpt-6.1-sol`を使用し、4件を並列実行します。`REGEN_PROVIDER`と
`REGEN_MODEL`で実行経路を変更できます。`antigravity`はGoogleの
サブスクリプションを使用するため、例外許可なしで実行できます。従量課金のAPI
（`openai`、`gemini`、`grok`、`openrouter`）は、
`REGEN_ALLOW_PAID_API=1`がないと拒否されます。
`REGEN_JOB_TIMEOUT`は各ジョブの上限時間を設定します（600 s、Codexと
Antigravityでは1,800 s）。ツールの詳細は`CLAUDE.md`にあります。

## このスクリプトを使用しているプロジェクト

- **[jls42.org](https://jls42.org)** — 15言語で公開している個人ブログです。
  [毎日のAI動向](https://jls42.org/fr/news)は、このツールで毎日
  翻訳され、上記の測定の基準文書として使われています。

## 著者

Julien LE SAUX
メール：contact@jls42.org

## ライセンス

GNU GENERAL PUBLIC LICENSE バージョン3。[LICENSE](https://github.com/jls42/ai-powered-markdown-translator/blob/main/LICENSE)を参照してください。

## 注意事項

このプログラムは、GPL v3の第15条および第16条に基づき、**一切の保証なし**で
配布されます。「現状のまま」提供され、商品性や特定目的への適合性に関する
保証はありません。また、使用によって生じた損害について、著者は
責任を負いません。この要約よりもライセンス本文が
優先されます。

- **公開前に読み直してください。** 保護の対象はコードブロック、
  インラインコード、URL、アンカー、`--news`モードの引用です。
  見出し、表、フロントマター、文章の意味は対象外です。
- **文書は選択した提供元に送信され**、その利用規約と
  データポリシーが適用されます。一部の無料モデルは、やり取りを
  学習に再利用する場合があります。また、Antigravityの規約では、
  有料サブスクリプションも含め、Googleがやり取りを再利用し、人間による確認に
  回すことが認められています。マシンの外へデータを一切送信しない唯一の方法は、
  ローカルモデルを使うことです。
- **API呼び出しには料金が発生します。** このプログラムは
  支出に上限を設けません。長い文書、失敗後の再試行、推論を多く行う
  モデルは、より多くの費用がかかります。
- **公開された測定結果は特定の時点での観測であり**、保証ではありません。

記載されている製品名および企業名は、それぞれの権利者に帰属します。
このプロジェクトは、それらのいずれとも提携していません。

**gpt-6.1-solでフランス語から日本語に翻訳された記事。**

---
name: quick-research
description: 「〇〇ってなんだっけ」「〇〇ってどうなってるの」「なんで〇〇するの」のような、軽い知識の質問に答えるときに使う。答えの形と深さを固定し（事実で書いた一言、要点、例、注意、出典）、数字・年・固有名詞を出典の本文と機械で照合してから返す。検索と読むページの数に上限を設け、比べる問いや理由を掘る問いのように一人の検索では足りないときは、重ならない2〜4本のサブ質問に分けてサブエージェントで並列に調べ、答えはこれまでどおり会話で返す。用語の意味、仕組み、由来、違い、理由、版や仕様の事実を聞かれたときに使う。手元のファイルやコードについての質問、資料として残す報告書づくり（research-report の役割）には使わない。
---

# quick-research

Answer casual questions with confirmed facts, in the same form and depth every time. What the reader wants is 「すぐ読めて、どこまで信じてよいかがわかる答え」 (an answer that reads quickly and shows how far to trust it), not completeness. Long prose makes the reader hunt for the conclusion, so fix the form.

Write answers in Japanese.

`<SKILL>` is the absolute path of this SKILL.md's directory.

## Identify the environment

Once, at the start, decide how to get page bodies.

- **Fetch mode (取得モード)** (local environments such as Claude Code): when `command -v uv` succeeds and `curl -sI https://example.com` responds. Fetch with `gather.py` and read only relevant paragraphs. `uv run` installs dependencies on first use
- **Save mode (保存モード)** (environments that cannot reach general sites, such as the Claude app): when either of the above fails. Read pages with Web search and Web fetch, and save only the paragraphs used as evidence with `save_source.py`

In both modes, matching (`verify.py`) runs with `python3` (standard library only).

## Flow

1. Read the question (type, depth, whether to broaden, search terms)
2. Search and choose pages to read (when broadening, use 「Broad research」 instead)
3. Get the bodies (`gather.py` in fetch mode; Web fetch and `save_source.py` in save mode)
4. Write the answer
5. Match with `verify.py` and fix only what did not pass
6. Return it

Put working files in `quick-research-<短い名前>/` (short name) in the scratchpad, or a temporary folder.

## 1. Read the question

- Decide the **type**
  - Concept (概念): meaning, mechanism, origin, reason, difference (example: 「HTTPとHTTPSの違いってなんだっけ」). Write the skeleton from knowledge, but confirm facts (names, years, counts) with sources
  - Fact (事実): version, date, numbers, specification, current state (example: 「Python の最新版は」). Knowledge may be outdated: always confirm by search and check the source's date
- Decide the **depth**. The default is 2. 「一言で」「ざっくり」 is 1; 「詳しく」「ちゃんと知りたい」 is 3 (forms: `references/answer-format.md`)
- **Interpretation**: ask back only when there are 2 or more readings and the answer differs greatly. Otherwise take the most plausible one and end the answer with one line: 「〇〇の意味で答えました」
- Decide **whether to broaden**. If any of these applies, collect with 「Broad research」 instead of steps 2 and 3. Otherwise research alone
  - A question comparing 2 or more things from several viewpoints (example: 「uv と pip と Poetry、どれを使えばいい？」)
  - A question digging into reasons or history from several sides (example: 「なんで日本ではキャッシュレス決済の普及が遅れたの」)
  - A depth 3 question likely to need more than 5 searches and 5 pages

  Do not broaden for a term's meaning or a one-phrase question such as a version or date
- Make 2 to 3 **search terms**. If the field's primary information is mostly in English (software, academia), include 1 English term

## 2. Search and choose pages to read

The limit is **3 searches and 4 pages read**.

- Choose 2 to 4 results, preferring primary information: what the party concerned published (official documents, specifications, original books and papers, the creator's articles). Use summary sites and unsourced explanations only when there is nothing else
- Even for a concept question, get at least 1, to match facts written from knowledge against
- If you cannot answer within the limit, stop, return what you found in the answer form, and ask only once: 「広げて調べますか」. If the reader had asked for 「詳しく」「ちゃんと比べて」, proceed to the 「Broad research」 stage without asking. Do not silently exceed the limit
- If told they want to keep it as a document, recommend research-report

## Broad research

When you decide to broaden, replace steps 2 and 3 with the following 5 stages. Writing, matching, and returning (steps 4 to 6) do not change. Answer in the conversation as before; hand over no file.

Do not broaden without the Agent tool (for starting subagents). Stop at the limit of step 2, return what you found in the answer form, and write the range you could not research in 「注意」.

Start all subagent workers (担当, including stage 5's gap research) on Sonnet. With the Agent tool, specify `model: "sonnet"`, because parallel usage grows with the number of workers. The parent itself does the planning (done state, sub-questions), assembles the answer, and matches. Follow a model the user specifies.

1. **Decide the done state**: write in one sentence what the one-phrase answer must be able to say to finish (example: 「uv を選ぶべき場面と、pip で足りる場面が言える」). Do not set up sub-questions that do not affect this sentence
2. **Split into sub-questions**: make 2 to 4 non-overlapping ones. Split by viewpoint, subject, period, or source, so you can say which part of the done state each fills. If 2 are enough, make 2 (each added worker costs tokens)
3. **Ask the workers**: start one worker per sub-question, all in the same response. Put these 6 in the request
   - Purpose: the sub-question to answer and which part of the done state it fills
   - Scope: viewpoint, subject, period, and what other workers cover (to avoid overlap)
   - Information sources: prefer primary information. Confirm in the page body, not search snippets
   - Limit: up to 10 to 15 searches and page reads combined. On reaching the limit, return what has been confirmed so far and the remaining gaps
   - Return format: the form in 「What each worker returns」 below
   - What not to do: do not compose the answer (the parent does) or write files
4. **Collect and align**: if most workers have returned and only 1 has not, proceed without it. The parent saves the returned sources 1 at a time with `save_source.py` (parallel saves collide on source numbers). In fetch mode too, save the workers' sources with `save_source.py`
5. **Fill the gaps**: only when the done state has a gap, do additional research only once. The parent fills it with up to 3 searches and 4 pages, or asks one worker about just the gap. Write gaps still unfilled in 「注意」

### What each worker returns

Have evidence paragraphs returned in a form `save_source.py` accepts as is.

```markdown
## <サブ質問>

### 出典1
- URL：<URL>
- タイトル：<タイトル>
- 発行者：<発行者>
- 日付：<公開日か最終更新日、YYYY-MM-DD。なければ空>
- 参考文献：<ある／ない>

<根拠にする段落を、原文のまま一字一句そのまま。2〜6段落>

### 出典2
...

### 分かったこと
- <サブ質問への答えを2〜4点。基づく出典を [出典1] のように書く>

### 残った穴
- <確かめられなかったこと。なければ「なし」>
```

When saving, pass the URL, title, publisher, and date to `--url`, `--title`, `--site`, and `--published`, and add `--has-references` if the reference list is 「ある」. Numbers follow save order; align `[1]` in the answer with them.

## 3. Get the bodies

### Fetch mode

```bash
uv run <SKILL>/scripts/gather.py --out <作業フォルダー> \
  --query "検索語1" --query "検索語2" URL1 URL2 ...
```

Per source it outputs only the date, writer, presence of references, and relevant paragraphs (top 4 by default). Do not read whole pages with WebFetch (it uses too many tokens). Only when the excerpts are not enough, grep `<作業フォルダー>/sources/<番号>.txt` (<作業フォルダー> = the working folder, <番号> = number) and read the surroundings.

For pages reported as `取得できなかった` (login required, pages drawn with JavaScript, and so on), read them with WebFetch and save with `save_source.py` as in save mode.

### Save mode

Read the page with Web fetch and save the evidence paragraphs verbatim, without paraphrase. Do not save the whole page (copying uses tokens). Aim for 2 to 6 paragraphs per source.

```bash
python3 <SKILL>/scripts/save_source.py --work <作業フォルダー> \
  --url "<URL>" --title "<タイトル>" --site "<発行者>" --published <YYYY-MM-DD> <<'EOF'
<根拠にする段落を原文のまま>
EOF
```

- The date is the publication date or last update date on the page. Omit `--published` if there is none
- Add `--has-references` if the page has a references or footnotes section
- Facts not in the saved paragraphs become `未確認` in matching. Save every paragraph containing facts used in the answer (people, years, counts, names)

## 4. Write the answer

Write to `<作業フォルダー>/answer.md` in the form of `references/answer-format.md`. Follow these.

- **Write 一言 (the one-phrase answer) with facts**: include who, when, what, and how many. Do not end with only an abstract rephrasing such as 「〜だから」「〜のため」
- Make each line of 要点 (key points) one fact or explanation based on either an excerpt or knowledge. Write guesses as 「〜と考えられる」 and separate them from facts
- When sources disagree, write both and add which is newer and which is primary information
- Align source numbers with the numbers of `gather.py` (`[1]`)

## 5. Match

```bash
python3 <SKILL>/scripts/verify.py --answer <作業フォルダー>/answer.md --work <作業フォルダー>
```

There are 3 outputs. See `references/credibility.md` to read and fix them.

- **Checkable terms (確かめられる語)**: which source texts contain the years, numbers, book titles, Latin-letter proper nouns, and katakana names. For a `未確認` term, (a) if excerpts or a grep of the body support it, add the source; (b) if not, attach 「（未確認）」 or delete the term
- **Support for 一言 and 要点**: sources supporting each line (○ 2 or more, △ 1, × none). It is a character-overlap guide, so a × line may stay if it is explanation from knowledge. If a line stating a fact is ×, fix it by (a) or (b)
- **Source clues**: date, writer, references, lines supported. Mark the source list from these

Fix only once. Then run `verify.py` once more and return the answer, showing remaining unconfirmed terms as 「（未確認）」.

## 6. Return

Output `answer.md` to the conversation as is (no file). Do not write work progress (search count, matching table). The reader wants only the answer.

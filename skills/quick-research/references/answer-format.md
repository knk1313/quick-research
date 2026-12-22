# Answer form

There are 3 depth levels. The default is 2. At every depth, do not change the section names or order (with the same things in the same place every time, the reader need not search).

## Depth 2 (default)

```markdown
**一言**：<事実で1〜2文。誰が・いつ・何を・いくつ、を入れる>

**要点**
- <4〜5点。各1〜2文。定義、仕組み、由来、違い、理由のうち、質問に効くもの>

**例**：<1つ。概念の質問なら具体的な場面、事実の質問なら数値や日付の小さな表でもよい>

**注意**：<誤解されやすい点や限界を1〜2点。なければ節ごと省く>

**出典**
1. ○ <タイトル> — <発行者>（<日付>）<URL>
2. △ ...

**次に聞けること**：<質問の候補を2〜3個、「／」で区切る>
```

- 一言: the direct answer to the question. Do not end with only 「〜だから」; include the facts that serve as grounds (people, years, numbers, names)
- 要点: write only one thing per line. Do not repeat a rephrasing of 一言
- Source marks: assign by the criteria in `references/credibility.md`
- Keep the whole within roughly 400 to 700 Japanese characters

## Depth 1 (「一言で」「ざっくり」)

Only 一言 and the sources.

## Depth 3 (「詳しく」「ちゃんと知りたい」)

Add the following 2 sections to depth 2 after 要点. Up to 5 sources, and the search limit is 5.

```markdown
**背景**：<成り立ちや歴史を3〜5文>

**比較**
| 観点 | A | B |
| --- | --- | --- |
```

## After broad research

Keep the section names and order the same as depths 1 to 3. Only the following 2 points differ.

- For a comparison question, add the **比較** (comparison) table after 要点 even at depth 2
- Up to 8 sources. Do not list sources not used in the answer

## Example (depth 2)

Question: 「HTTPとHTTPSの違いってなんだっけ」

```markdown
**一言**：HTTPS は、HTTP の通信を TLS（もとは SSL）で暗号化したもので、1994年に Netscape が自社のブラウザー Netscape Navigator のために作った。URL は `https://` で始まり、既定のポートは HTTP の80に対して443を使う [2][3]。

**要点**
- HTTP はメッセージを平文のまま送受信するが、HTTPS は SSL/TLS や QUIC を使って、サーバーの認証、通信内容の暗号化、改ざんの検出を行う [1]
- これにより、なりすまし、中間者攻撃、盗聴を防げる [1]
- 仕様は2000年5月の RFC 2818 で最初に標準化され、今は HTTP 本体の仕様である RFC 9110 に取り込まれている [1][3]
- HTTP/3 では、下の層の QUIC が暗号化を担う [1]

**例**：公衆無線LANで `http://` のサイトにログインすると、同じネットワークにいる第三者に、送ったパスワードを読まれるおそれがある。`https://` なら通信の中身は暗号化されるので、途中で読まれない。

**注意**：HTTPS が守るのは、通信の相手が本物であることと、途中で読まれたり書き換えられたりしないことまでで、サイトの中身が安全かどうかは保証しない。なお、Google は2018年7月以降、Chrome で HTTP のサイトに「Not Secure」（保護されていない）と表示している [2]

**出典**
1. ○ HTTPS — Wikipedia（2026-08-29 更新）https://ja.wikipedia.org/wiki/HTTPS
2. ○ HTTPS — Wikipedia（英語版、2026-11-03 更新）https://en.wikipedia.org/wiki/HTTPS
3. ○ RFC 2818: HTTP Over TLS — RFC Editor（2000-05）https://www.rfc-editor.org/rfc/rfc2818

**次に聞けること**：TLS のハンドシェイクの流れ／証明書の種類（DV・OV・EV）の違い／HTTP/3 と QUIC の関係
```

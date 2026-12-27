# Source credibility, and how to read the matching results

Do not decide trust by site name. Gather clues for each source and evaluate it by how much support it actually gave in the answer.

## Source marks

| Mark | Criteria |
| --- | --- |
| ○ | Meets 2 or more of: it is primary information / its content agreed with another source (2 or more in `verify.py`'s 「支えた行」, or it supported the same term as another source) / it has a date and a writer or references |
| △ | Meets only 1 |
| × | Meets none. Do not use it as evidence for the answer; when used, add 「（裏付けが弱い）」 |

Claude judges 「一次情報か」 (whether it is primary information). What the party concerned published (the body that sets the specification, the product's developer, the author of the original work, the authority over the law) counts as primary information. Encyclopedias and explanatory articles are secondary information, but with references they can be △ or higher.

## How to look at dates

- For fact questions (versions, numbers, current state), for a source with no date or an old one (guideline: older than 1 year for software, older than 2 years for institutions and statistics), reconfirm with a newer source, or write 「〇〇年時点」 in the answer
- For concept questions, dates need not be a concern. However, for sources that keep being updated, such as Wikipedia, write `modified` (last update date) as the source's date

## Fixing the matching results

### Unconfirmed terms (未確認の語)

`verify.py` extracts the years, numbers, 『』 book titles, Latin-letter proper nouns, and katakana person names (joined with 「・」) in the answer and checks whether the same string is in the source texts. Numbers and Latin-letter names must match as a whole (「Java」 is not confirmed by 「JavaScript」). Facts written from knowledge tend to be caught here.

1. First search for notation variants (「アレグザンダー」 and 「アレクサンダー」, full-width and half-width) with `grep -n "<語>" <作業フォルダー>/sources/*.txt` (<語> = the term). If it is a variant, match the source's notation
2. If it is not a variant, only when there is room within the search limit, add 1 page confirming the term with `gather.py` or `save_source.py` (it is appended to the same working folder)
3. If still not found, attach 「（未確認）」 to the term, or delete the statement containing it

### Lines with × support

Support is judged by overlap of character 2-grams, so paraphrased lines and lines explaining from knowledge tend to be ×.

- If it is an explanation (general understanding such as 「名前があると意図を短く伝えられる」), it may stay as is
- If a line stating a fact (people, years, counts, specifications) is ×, fix it by the same procedure as for unconfirmed terms

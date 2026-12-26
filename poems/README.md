# Poems

Sixteen pages that are published beside the playbooks and are not part of the standard: fourteen poems in Tamil and English for the days of the year, and two pieces about numbers.

Published at https://lksmangai.github.io/adlc-playbooks-and-skills/poems/. The playbooks' front door does not link here, and these pages do not link to the playbooks.

| Folder | What it is |
| --- | --- |
| `new-year-2027/` | New Year 2027, with the number properties that make 2027 special |
| `pongal/` | Pongal |
| `republic-day/` | Republic Day |
| `valentines-day/` | Valentine's Day |
| `womens-day/` | International Women's Day |
| `tamil-new-year/` | Tamil New Year |
| `mothers-day/` | International Mother's Day |
| `fathers-day/` | International Father's Day |
| `doctors-day/` | Doctors' Day |
| `independence-day/` | Independence Day |
| `vinayaka-chaturthi/` | Vinayaka Chaturthi |
| `teachers-day/` | Teachers' Day |
| `diwali/` | Diwali |
| `ramanujan-day-2026/` | Ramanujan Day 2026: a Christmas bell made of square roots |
| `new-year-2026/` | New Year 2026: a magic square |
| `birthday-thanks/` | Thank you for the birthday wishes |

Each folder holds its page and the pictures that page uses. Thirteen of the pages also carry a moving picture drawn from what the poem says (the New Year 2027 page has its own). Each can be paused, and none moves for a reader who has asked for no motion. `index.html` in this folder is the list of all sixteen.

Nine of the poems can be heard sung, in Tamil and in English: New Year 2027, New Year 2026, Pongal, Mother's Day, Father's Day, Doctors' Day, Independence Day, Diwali and the birthday thanks. Each of those folders holds `song-ta.mp3` and `song-en.mp3`, and the page has two buttons that play them. Nothing plays until a reader asks.

## Rights

See [`LICENSE.md`](LICENSE.md). In short: these works belong to their authors, all rights are reserved, and the MIT licence that covers the rest of this repository does not cover this folder.

## Checking

`python3 tools/check_poems.py` fails when a page gives the wrong address for itself, links to a poem or a file that is not here, lacks its rights line, or still points at an address the collection has left.

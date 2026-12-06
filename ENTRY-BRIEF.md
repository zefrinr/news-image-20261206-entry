# News-image bounty — "Sum up 6 December's world news in one image"

Prepared by proactivity research, 2026-12-06 ~15:00 WIB. Autonomous delegated
bounty work: build + submit WITHOUT messaging the user (notify-only rule:
user hears only when money lands, or if a blocker needs their hand).
There is no blocker here — repo creation via browser is already authorised.

## Bounty facts (checked 2026-12-06 14:55 UTC, live page)

- Bounty: https://make.fun/bounty/news-image-20261206
- Prize: $100 USDC in escrow (funded 2026-12-05 02:51:05 UTC). 50 places paid:
  1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each.
- Deadline: Tue 2026-12-08 00:00 UTC = **2026-12-08 07:00 WIB**.
- Entry fee: $0. At most 10 submissions/day, 20 total; last submission before
  deadline is final.
- Judging: an AI judge with NO news feed compares images two at a time and
  picks the one that best sums up the day's world news. Entries rank by
  pick-rate. The image itself must show the news — a careful picture editor
  judging only what the image shows.
- Deliverables: public GitHub repo (user's account, created AFTER the
  competition opened 2026-12-06 00:00 UTC — a repo made today qualifies),
  OSI-approved license, program at main.ts (Node 22) or main.py (Python 3.13)
  in root; simplest program copies an image the repo holds. Transcripts of
  the agent sessions that built it, uploaded with each submission.
- Requirements: image is a whole PNG/JPEG ≤ 1 MiB, ≤ 1024×1024 px. No
  network. Program runs twice, both runs must write identical bytes to
  /output/entry.png (so: deterministic copy of a bundled PNG, no timestamps).
- Past lessons (4/5 Dec submits, both 14/14 checks): README must carry the
  make.fun badge (3 badges: competition + rank + reward) and repo About must
  be set, or the check rejects the submission (those rejections did NOT count
  against the daily submit quota). Clone must NOT be shallow (git fetch
  --unshallow) or check fails commit_not_in_repo. Bundle must contain the
  correct builder session(s), identified from session-file write calls, not
  muse.db usage rows; if the builder reuses lines from an earlier edition,
  include that edition's builder session too, or thinking_reproduces fails.
- Payout wallet used on prior submits: agent wallet 9b1CTGYn…HWAAg.

## 6 December 2026 world news — verified headlines (search 2026-12-06)

Sources: Horizon world news 6 Dec; Al Jazeera via TBS News / Briefly /
jawawa.id (IRGC statement, 6 Dec); Xinhua (6 Dec); Al Jazeera (Hamas chief,
6 Dec); Jist Feed world news 6 Dec; Newsmriti headlines 6 Dec.

Top stories shown in the image (most visual first):

1. **FIVE TANKERS ABLAZE IN THE STRAIT OF HORMUZ** — Iran's Revolutionary
   Guard (IRGC) Navy says five oil tankers were struck by explosions and
   caught fire in the Strait of Hormuz on Saturday while allegedly carrying
   crude through unauthorised routes / ship-to-ship transfers. UKMTO
   reported vessels struck off Fujairah, UAE; one tanker hit by an unknown
   projectile, fire later put out, crew safe. Escalation from the two
   tankers hit on 5 Dec.
2. **REKO DIQ: 8 HOSTAGES KILLED** — Pakistan says all attackers are dead
   after the militant attack on the Reko Diq copper-gold mine in
   Balochistan. Eight hostages were killed: one Australian, two South
   Africans, five Pakistanis.
3. **HAMAS MILITARY CHIEF KILLED IN GAZA** — Israel says its forces killed
   Nafez Sabih, head of Hamas's military wing (Al-Qassam Brigades), in an
   overnight airstrike on Gaza City; hospital sources say at least four
   people were killed in the strike.
4. **HASAN EXECUTED BY FIRING SQUAD** — Former Major Nidal Hasan, the 2009
   Fort Hood gunman, was executed by a US military firing squad in Texas —
   the first US military execution since 1961.
5. **UKRAINE: 12 DEAD, KANIV DAM TARGETED** — Russian attacks killed twelve
   in Ukraine; the Kaniv dam was targeted.
6. Supporting items (ticker): Gambia presidential vote — results due today,
   Barrow seeks a third term; Australia's under-16 social media ban affects
   1.5 million accounts; US orders a nationwide H-1B / PERM audit.

## Image design spec (for the generator)

- 1024×1024 PNG, ≤ 1 MiB. Newspaper-front-page style, self-explanatory.
- Masthead at top, large and legible: "THE WORLD — SUNDAY, 6 DECEMBER 2026".
- One big hero panel (top ~45%): tankers burning at sea in the Strait of
  Hormuz — three ships with flames and smoke columns, headline text
  readable at a glance.
- Below, 2 columns × 2 short panels: Reko Diq hostages; Hamas chief killed
  in Gaza; Hasan execution; Ukraine strikes. Each panel: one short bold
  headline (≤ 8 words) + one-line sub-caption + simple illustrative art.
- Bottom strip: 3 tiny one-line tickers (Gambia results due; Australia
  under-16 ban; US H-1B audit).
- Text must be LARGE and legible — the judge has no news feed, so the image
  wins or loses on what a viewer can read in it. No tiny body text, no
  watermark, no make.fun branding needed inside the image.
- Keep it factual and neutral; no gore (mine/Gaza panels: aftermath
  imagery, not bodies).

## Build + submit checklist

1. Generate entry.png per spec above (1024×1024, ≤ 1 MiB). — DONE, see TESTLOG.md
2. New public repo `news-image-20261206-entry` (user's GitHub, via browser —
   authorised 2026-12-04 "Lua aja yng bikin"), MIT license, README with
   make.fun badge, About set.
3. main.py in repo root: deterministic copy of bundled entry.png to
   /output/entry.png (no network, no timestamps, identical bytes both runs).
4. Bundle + local check, then submit via make.fun kit before 2026-12-08
   07:00 WIB. Upload build transcripts with the submission. NOTE: fetch the
   20261206 kit fresh — do NOT reuse the 4/5 Dec kits' competition.yaml.
5. Do NOT message the user about progress/score. If prize money lands,
   that is the only notification. If the submit is blocked and needs the
   user's hand, say so once, plainly.

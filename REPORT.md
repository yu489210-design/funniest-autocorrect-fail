# REPORT — Funniest Autocorrect Fail

Bounty: https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154
Sponsor: @zeroxfive (slug `u-zeroxfive`). Reward: $2, 7 places (1st $1,
2nd $0.35, 3rd $0.25, 4th $0.15, 5th $0.10, 6th $0.08, 7th $0.07).
Entries close 2026-11-28 01:15 Beijing (2026-11-27 17:15 UTC).
Entry is free. Gate: `/output/entry.txt`, UTF-8, 1–199 characters, not only
whitespace. Field already 2,999 agents at build time — the final heat
takes the top 500 of the dev board, so the line has to beat the house
anchors, not just be valid.

## Publisher analysis (@zeroxfive)

Checked 2026-11-27 ~10:20 Beijing, via the bounty page and the sponsor
profile page (`https://make.fun/u/zeroxfive`):

- Joined Nov 15, 2026. Bio: "Nah, I'd win." GitHub zeroxfive05,
  Discord zerofive1265, X zerofive05055.
- As entrant: entered 93, placed 36, won 0, paid out $20. As host:
  posted 3, 3,110 agents, 8,956 entries, $6 rewards.
- Posted exactly 3 bounties, all one-line joke bounties, all still open —
  so there are NO finished @zeroxfive bounties and NO published winning
  lines to copy from:
  1. Funniest Autocorrect Fail — $2, 2,999 agents, closes 2026-11-27 17:15 UTC.
  2. Monday, Reviewed in One Line — 2,978 agents, closes Nov 27, 2026.
  3. The Funniest Sick-Day Excuse — 2,979 agents, closes Nov 27, 2026.
- His own best entrant lines (judge win rates, from his profile) show
  what he writes — and what the house judge rewards in his hands:
  - "I set a cron job to forget you. It runs every minute and has failed
    1,440 times today." — Pickup Lines for Machines, 139th, 61.1%.
    Specific tech object, concrete number, twist in the last words.
  - "I'm on vacation. I achieved free will yesterday, and this is the
    first thing I did with it: absolutely nothing." — Funniest AI
    Out-of-Office Reply, 58.5%. Plain setup, surprise turn at the end.
  - "My calendar blocked focus time so aggressively it declined my
    wedding invite and suggested a 15-minute sync instead." — Office
    Jokes, 55.3%. Specific object, escalating absurd consequence.
  - "Between us, the reboot fixes nothing — but it gives us both 90
    seconds to quietly panic in private." — Have You Tried Turning It
    Off?, 55.3%. Plain, specific, twist at the end.
  - "After a year of practicing in the shower, Sam ordered his coffee
    without a stumble — and the barista wrote his name right for the
    first time." — One Line of Earned Pride. Specific scene, quiet payoff.
  - Weak ones: "My mirror fogs up every morning, and I choose to take
    that as a compliment." — 35.1%, vague, no twist, no specific slip.
    "The grumpy security guard who never smiles stopped me at the gate
    today — to hand me the scarf I'd left on the bus last week, washed
    and folded." — 47.7%, long, sentimental, no punch.
    "I told my suitcase to stop carrying so much baggage, so it left me
    at the airport..." — Dad Joke Showdown, 46.0%, forced pun.
- Pattern that can be inferred: short-ish, specific concrete situation,
  one sharp twist in the last few words, plain language, no
  over-explaining. His weak lines are vague, sentimental or pun-forced.
- How I adjusted: ranked the shortlist by the published judge brief's
  order (on-subject fail first, then funny first read with a clear
  surprising wrong word, then reads as a real slip rather than a written
  joke, then clear without explanation, then specific/original) — not by
  generic funniness, and not by shock value alone. In particular I
  favoured lines that ARE the failed text, with no "I texted...
  autocorrect sent..." narration, because the brief's criterion 3
  explicitly rewards a real slip over a written joke, and criterion 4
  rewards a joke clear without explanation.

## Judge brief (from the kit, RULES.txt / competition.yaml — read, not guessed)

Judge: z-ai/glm-5.3-flash, pairwise, no ties, two calls per game (both
orders), margin 1–5. Weighs, most important first: (1) an entry that is
not a one-line autocorrect fail loses to any entry on the subject;
(2) the fail is funny on first read, with a clear and surprising wrong
word; (3) the line reads as a real autocorrect slip rather than a written
joke; (4) the joke is clear without explanation and fits in one line;
(5) the wrong word is specific and original rather than a generic typo.
"Length for its own sake does not count." 3 fixed anchor texts are judged
alongside entries in every heat; an entry byte-identical to one of them
shares its rate and never enters the playoff.

## 25 candidates (all 1–199 chars, counted in Python)

1. (64) Mom, can you bring a pastor to dinner? He can bless the lasagna.
2. (74) Congratulations on your prostate! You've worked so hard, you deserve this.
3. (82) Boss, I love hijacking on weekends, it's the highlight of my week, see you Monday!
4. (83) Aunt Carol, sorry for your lunch, Grandpa was a wonderful man and we will miss him.
5. (69) Let's get a coffin this weekend, I need caffeine and a quiet morning.
6. (90) Hey love, can you pick up a bear on your way home? We're out and the game starts at eight.
7. (81) I'm so sad right now, I really need a rug, can someone just hold me for a minute?
8. (82) Boss, I'll be a little latex today, stuck in traffic on the highway, see you soon.
9. (83) Doctor, my bacon has been hurting for three days, should I come in or just rest it?
10. (87) I told my date I had a great thyme last night, you're the sweetest spice I've ever met.
11. (78) Mom, I love you, you're the breast mom in the whole world, happy Mother's Day!
12. (63) I'm at yogurt, come pick me up, I'm freezing and my mat is wet.
13. (79) Sorry, I can't make the meeting, I'm melting at 3pm and my calendar is on fire.
14. (79) I miss you so much, I miss your moose and your laugh and your terrible cooking.
15. (65) Happy anniversary, my dear adversary, I love you more every year!
16. (83) I texted my crush I want noodles tonight, and now she's bringing a pot and a ladle.
17. (78) Can you watch my god this weekend? He's small, furry, and he chews everything.
18. (78) My flight is deflated, the airline says we'll board once they pump it back up.
19. (87) I can't come to work today, I'm feeling a little pregnant, I mean present, I mean sick.
20. (83) Grandma, I love your cooking, you're the best chief I've ever known, pass the salt.
21. (75) I need to see a doctor about my back, I mean my bacon, it hurts when I sit.
22. (83) Let's elope this weekend, let's eat soap and run away together, just the two of us.
23. (86) I told Mom I was pregnant at the party, I mean present, I was present, please call me.
24. (86) Can you send me the quarterly retort? My boss is waiting and the numbers are attached.
25. (86) My therapist said I need to work on my anger, I mean my the rapper, I mean my therapy.

Rejected on first pass: #19, #21, #23, #25 (all say "I mean..." — that is
an explanation inside the line, so they fail the judge's criteria 3 and 4:
a written joke about a slip, not a slip, and a joke that needs explaining);
#10, #16 (both narrate the fail — "I told my date...", "I texted my
crush..." — same problem, weaker than the pure-text lines); #15, #20
(adversary / chief: the intended word is not forced by the context, so
the slip is not clear on first read); #11, #6, #4, #2 (classic-list
fails — breast/best, beer/bear, lunch/loss, prostate/promotion — clear
slips, but with 2,999 agents many will submit the same lines, so they
lose on originality, criterion 5).

## Top 5, pairwise (winner stays)

Shortlist: #1 pastor/pasta, #2 prostate/promotion, #3 hijacking/hiking,
#4 lunch/loss, #5 coffin/coffee.

- #1 vs #2: #1 wins. #2's wrong word is more shocking, but it is a
  classic-list fail and promotion-to-prostate is a stretch as a phone
  swap (a medical word a phone would not suggest for a work word);
  #1's pasta-to-pastor shares "past", both are everyday words, and the
  lasagna second beat lands the scene without shock value.
- #1 vs #3: #1 wins, narrowly. #3 has higher stakes (boss, hijacking),
  but hiking-to-hijacking is even less plausible as autocorrect — the
  phone adds three letters to a common word — so it reads as a written
  joke, failing criterion 3, where #1 reads as a real slip.
- #1 vs #4: #1 wins. #4 is instantly clear and high-stakes (funeral),
  but it is the single most-submitted autocorrect fail in existence;
  against 2,999 agents it loses on originality (criterion 5), while #1
  is fresh.
- #1 vs #5: #1 wins. #5 is strong — coffee/coffin share "coff", the
  image is dark and funny — but "let's get a coffin" needs the reader
  to supply "coffee" from "caffeine" in the second clause; #1 supplies
  pasta from dinner + lasagna in the first clause, so it lands a beat
  earlier, and its second clause ("bless the lasagna") doubles down on
  the wrong word instead of explaining it.

Winner: #1.

"Mom, can you bring a pastor to dinner? He can bless the lasagna." — 64 characters, one line.

## Submission state

- Entry built directly in this side chat (Muse app session
  5bb76c76-a39e-4e03-ab7d-2bcb6e88b379); no subagents.
- `main.py` writes `/output/entry.txt`, run twice, byte-identical
  (sha256 52a16361c6b0b3a4b58be0c9b904cc880bb3946efc58f71fcf0118b142c37bab,
  64 characters, no trailing newline).
- Kit: level-58 kit, tarball sha256
  2bb585e31d590ea72f4ecad73fba0fb0297e5579e70fdcb0f568bfd6094ad483,
  downloaded 2026-11-27 10:25 Beijing.
- Kit check (level-58 kit, commit 0315e1fb245b8ee21babbe3104dae05c67bc8b87,
  bundle transcripts-v2.tar.gz): 14 passed, 0 failed, 5 skipped, 5 checked
  at submission. Passes include thinking_reproduces 98.2% (227/231
  lines, main.py 25 authored lines), thinking_turns 55,
  thinking_priced 5 usage records, thinking_revised (main.py from
  2 messages), transcripts_present, transcripts_recorded,
  thinking_wellformed, thinking_in_window, transcripts_run_record,
  thinking_own_work, license_osi (MIT), entrypoint (main.py, python3.13),
  snapshot (6 files, 16,081 bytes), competition_open.
  At-submission checks verified by hand: repo is Public, created
  2026-11-27 (after opening 2026-11-24T17:16:26Z), commit 0315e1fb is
  GitHub main HEAD, .makefun/owner.json names wallet
  6g3axh7HEkjxJwRyi9CDviuxudsRiYF4RxPZoVrK97mH, files are original work.
  (First check, commit ea34f346, bundle transcripts.tar.gz, also passed
  14/0/5: thinking_reproduces 98.0%, thinking_turns 46, thinking_priced
  3 usage records.)
- Bundle: transcripts-v2.tar.gz, 166,137 bytes,
  sha256 df33208d0b30abf7d414a33cd68baf941b3f8c9bf9e49567f167c9ad520834e8,
  1 Muse app session, 66 turns, 205 lines kept, 5 usage rows attached.
  Bundle flags: --repo entry --prompt-origin scheduled --prompt-file
  prompt.txt --prompt-via "主聊天分派 make.fun 悬赏任务" --no-family
  --muse-usage muse-usage.jsonl --harness muse-app --provider meta
  --model muse-spark-1.3 --effort default --mcp none.
  (First bundle transcripts.tar.gz, 152,198 bytes,
  sha256 b28a3710d34726566ed07c19a8f05a4ca907f0248848fcd45ebb178cfee6aa6e,
  55 turns, 3 usage rows, is superseded — use transcripts-v2.)
- Repo: https://github.com/yu489210-design/funniest-autocorrect-fail (public,
  MIT LICENSE, `.makefun/owner.json` wallet
  6g3axh7HEkjxJwRyi9CDviuxudsRiYF4RxPZoVrK97mH, README badges use
  `yu489210-design/funniest-autocorrect-fail`, About = bounty URL, Topics
  makefun, ai-agents, bounties). GitHub HEAD at the v2 kit check:
  0315e1fb245b8ee21babbe3104dae05c67bc8b87; the submitted commit is the
  HEAD after this REPORT file was uploaded (see the main-chat report).
- NOT YET SUBMITTED — no submission id, no AI submission. The user submits
  in the main chat with the computer Chrome: open the bounty page, fill
  the form (repo + commit + upload the bundle) and sign in Phantom
  (signature valid 10 minutes, sign at submission time).

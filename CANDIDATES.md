# Candidates — One-Line Language Roast

Brief (judge criteria, in order): (1) a one-line roast with its programming
language clear from the words alone; (2) funnier on first read — the laugh
lands, the twist is earned, holds on a second pass; (3) fresher — a new
observation beats a recycled favourite; (4) truer to the language — names
something its writers recognise on sight; (5) tighter as one line — no setup
padding, no second sentence, punch packed into the last few words. Punching
at the language itself beats punching at its people. Gate: 1–160 characters.

Field study (25 submissions on the per-competition endpoint, titles only):
saturated angles avoided — Go `if err != nil` (many entries), Go's reference
date format, Go goroutine leaks, Java abstract-factory verbosity, Rust's
borrow checker, JavaScript NaN. No entry text was copied; only public titles
were visible.

## The eight candidates

| # | Chars | Line |
|---|-------|------|
| A | 108 | C++ turns Widget w(); into a function declaration, so your new widget is just a promise to build one someday |
| B | 109 | JavaScript sorts [10, 9, 80] into [10, 80, 9] because it reads every number as a word and trusts the spelling |
| C | 116 | Python's mutable defaults remember every caller, so your brand-new list arrives already holding strangers' leftovers |
| D | 107 | Bash splits one filename at its space into two arguments, like a counsellor whose only advice is separation |
| E | 110 | TypeScript checks every type like a bouncer, then erases them all and lets the runtime admit whatever you cast |
| F | 112 | SQL swears NULL equals nothing, not even NULL, then hides your missing rows where WHERE x = NULL can never reach |
| G | 122 | JavaScript counts months from zero and days from one, a calendar only a language that also calls [] an object could defend |
| H | 114 | Lua starts its tables at one, so every Lua array begins with a small act of rebellion against every other language |

## Local judging (pairwise by the brief's criteria, in order)

- **A — PRIMARY (submitted).** (1) C++ named in the first token. (2) The
  wince lands on first read for anyone who has met the most vexing parse,
  and the second pass sharpens it: the widget never existed. (3) The
  freshest angle in the set and absent from the field — no other entry
  roasts C++ at all, let alone this parse rule. (4) Pinpoint-true:
  `Widget w();` really is a function declaration, the exact trap C++
  writers recognise on sight. (5) One sentence, 108 chars, punch packed
  into the final four words ("build one someday"), aimed at the language's
  own grammar, not its people. Beats B on (3) by a wide margin, which the
  brief lets outweigh B's slightly faster first-read laugh.
- **B — runner-up.** Concrete numbers make the absurdity visible instantly
  and "trusts the spelling" is a clean final beat. Loses to A on (3): the
  lexicographic-sort gotcha is well travelled, and JavaScript already
  crowds the field (NaN entries).
- **C — third.** "Strangers' leftovers" is the most vivid image in the set.
  Loses on (3): the mutable-default trap is the textbook Python gotcha —
  exactly the recycled favourite the brief demotes.
- **D.** The separation metaphor is funny, but the counsellor is setup
  padding (5) and the punch rests on one word; word-splitting is also a
  classic Bash complaint (3).
- **E.** True about type erasure, but the bouncer metaphor is familiar and
  the cast point needs insider knowledge to land (2).
- **F.** True, but the NULL joke is recycled (3) and "can never reach" is a
  flat final beat (5).
- **G.** Two quirks in one line dilute each other; longest candidate (5).
- **H.** Weakest punch in the set; "rebellion" asserts a laugh it does not
  earn (2).

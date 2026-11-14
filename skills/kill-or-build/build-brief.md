# Build brief: <business name>

Copy this file to `founder/build-brief.md` and fill it in from the founder
folder. It is the one file a builder gets. The builder may be a person, an
agency, or a build method such as Proofline
(https://github.com/peaknr35/Proofline), which reads this file as its intake.

Two rules for every line you fill in:

1. **Cite the claim.** A fact carries its ledger id and label, like
   `[c07 MEASURED]`. A line with no claim behind it is written as
   `[no claim]`, and the builder treats it as a guess.
2. **Do not fill a gap.** If the folder does not answer a line, write
   `NOT FOUND` and name the skill that would answer it.

## 1. The verdict decides what gets built

Date: · Verdict from `compile.py`: · Stage:

| verdict | what to build now |
| --- | --- |
| Incomplete | Nothing. Run `/burn-test` first. |
| Not yet | Nothing for sale. Fix the failing check, then run `/kill-or-build` again. |
| Unproven | Only the test from `/prove-it` step 1: the smallest thing a real person can pay, sign or book through. A pre-sale page with a real price, a pilot on the buyer's own numbers, a demo that takes a deposit. Not the product. |
| Profitable | Version 1 of what the real buyer bought: the one journey they paid for, and nothing the plan has not sold. |

**So this brief asks for:** <one sentence: the test asset, or version 1>

Building the product while the verdict is Unproven is the expensive way to
find out nobody wanted it. If the founder insists, write that here in their
words, and keep the verdict as it is.

## 2. What the builder needs to know

| line | answer | claim and label |
| --- | --- | --- |
| The idea in one sentence | | |
| Who uses it (from `customer.json`, real people from `evidence/`) | | |
| The one journey that must work, start to finish | | |
| Must be in this build | | |
| Explicitly not in this build | | |
| The price it shows or charges (from `pricing.md`) | | |
| The offer and the first yes (from `offer.md`) | | |
| The name and voice (from `brand.md`), and whether the name checks were run | | |
| Personal or payment data it will hold | | |
| Things that must always ask the founder first (send, charge, publish, delete) | | |
| Tools, hosting or budget limits (from `ops.md`, `cfo.md`) | | |
| Will it be sold or given to others, and to whom | | |

## 3. What "done" means

Take these from `launch.md`. They were logged before the test, so the build
cannot move them.

- **The success line:** <the result that means go> `[claim id]`
- **The kill line:** <the result that means stop> `[claim id]`
- **What the build must let you measure** to read those two lines: <for
  example, deposits taken, pilots signed, bookings made>

## 4. Words the product may say

Only claims that pass the public gate. Get the list from the ledger:

```bash
python3 skills/receipts/ledger.py gate public
```

| claim id | the words | label |
| --- | --- | --- |

Nothing else goes on a page, a screen or a message a customer can see. No
`SIMULATED` claim, no `PRIVATE` claim, and no promise written as a result.

## 5. What the builder must not treat as fact

| item | label | why it matters to the build |
| --- | --- | --- |
| <for example: the price came from the simulated panel> | SIMULATED | <make the price a setting, not a constant> |
| <for example: "set up in under a minute"> | PLANNED | <a goal to test, not a line of copy> |

A guess that the build depends on becomes a setting that can change, or an
open question for the founder. It never becomes a fixed part of the product.

## 6. Where things live

- The founder folder stays as it is. The builder reads it and does not write
  in it. Only `/receipts` writes the ledger.
- The product is built in its own folder beside `founder/`, not inside it.
- Files worth reading first: `summary.md`, `offer.md`, `launch.md`,
  `brand.md`, `evidence/claims.csv`.

## 7. What comes back after the build

The builder hands back a short list. The founder runs `/receipts` on it.

| what happened | how it is logged |
| --- | --- |
| A promise from `offer.md` that the product now keeps, shown by a check that ran | the promise's claim can move from `PLANNED` to `MEASURED`, kind `product`, with the test evidence file |
| A promise the build could not keep | logged as it is: a failure is evidence too (rule 8) |
| A real quote or invoice for hosting or tools | a cost claim, `MEASURED`, with the file |
| The product exists and its tests pass | kind `product`. **It is not a demand claim.** Built is not sold. |

Nothing the build produces can move the verdict to Profitable. Only a real
buyer does that. The next step after the build is `/prove-it` (run the test)
or `/handshake` (put it in front of the person who has to say yes).

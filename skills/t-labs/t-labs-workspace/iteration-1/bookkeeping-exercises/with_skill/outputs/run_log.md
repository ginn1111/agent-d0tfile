# Run log: bookkeeping-exercises (with skill)

Verification steps actually performed, in order.

1. **Read the skill.** Read `t-labs/SKILL.md` and `references/LAB_STRUCTURE.md` before writing anything. Did not read the eval's grader files.
2. **Scope.** Non-programming topic, so I wrote exercises with answer keys and no `check.py`. Slug `double-entry-bookkeeping`. Prior knowledge: everyday arithmetic, plus knowing what invoices, receipts and bank statements are. I ran `python3 --version` (3.12.3) for my own verification scripts only; the learner installs nothing. The output folder `.t-labs/` didn't exist yet (`ls` confirmed), so there was nothing to overwrite.
3. **Sources.** There were no context7 tools. Three `WebFetch` calls failed with "proxy refused the connection": IRS Pub 583, the OpenStax 3.3 page, and the IFRS Conceptual Framework page. A `curl` download of Pub 583 was denied by the permission classifier, and I did not try to work around it. Instead I ran five `WebSearch` queries and used their excerpts: IRS Pub 583 and the IRS recordkeeping FAQ (journal/ledger definitions), IFRS Conceptual Framework ch. 4 (element definitions, para 4.26), and OpenStax ch. 3 (expanded equation, the journal-entry rule, the trial balance definition). `SOURCES.md` records all of this, including the limitation.
4. **Arithmetic verification: script run before writing the READMEs.** An inline Python script encoded every journal and opening-balance set (Jan Ex 1.2, M01 MC + retry, Feb Ex 3.2, M03 MC + retry, May Ex 4.1, Ex 4.2b list, Ex 4.4 corrected TB, M04 MC + retry, Aug capstone, Sep retry). For each set it asserted that every entry has debits = credits and every account name is in the chart, then computed the ledger balances and the trial-balance totals and asserted them against the intended totals. All passed: Jan 6,200/6,200; M01 MC 5,900/5,900; M01 retry 6,200/6,200; Feb 3,200/3,200; M03 MC 4,370/4,370; M03 retry 1,810/1,810; May 9,145/9,145; Ex 4.2b 8,185/8,185; Ex 4.4 7,575/7,575; M04 MC 5,050/5,050; M04 retry 4,500/4,500; Aug 11,440/11,440 (revenue 2,850, expenses 470, profit 2,380, cash change +470); Sep 5,680/5,680. The answer keys were written from that script's output. Not covered by the script (checked by hand): the Module 01 equation running totals, Ex 1.3 missing numbers, Ex 2.3 T-account balances (Cr 600 / Dr 800 / Cr 3,800), and the Ex 4.4 wrong-column totals (7,530 / 7,620).
5. **Worked each exercise from its README alone (by hand).** For each module I checked that every account, rule and technique an exercise needs is taught in that module or an earlier one:
   - A/P and A/R are taught in 01.
   - Drawings being a debit is in 02.
   - The compound entry and invoice-vs-payment are taught in 03 before 3.2, 3.3 and the mastery check use them.
   - Halving and divide-by-9 are taught in 04 Part 3 before Ex 4.4 and MC (ii).
   - The capstone uses nothing new.
   
   One gap found and fixed: Ex 2.3 originally reused the Cash T-account that is also the worked example in the module text, so I replaced it with Design Revenue.
6. **Structure checks (shell).**
   - All 29 markdown files end with `_Updated: 2026-12-17_`. A loop over `tail -n1` printed no failures.
   - Every relative path in backticks in the non-solution files resolves. A loop printed no broken paths. The topic README links resolve, and the Module 04 part files exist.
   - Answer leak check: I grepped the non-solution files for key answer values (5,750, 5,855, 9,145, 8,185, 7,575, 5,050, 4,500, 11,440, 5,680, 2,380, …). The only hit inside a module is 3,440 in Module 02's worked example. That is the Ex 1.2 answer, which the learner has already finished by then. The other hit was a false positive: "$4,500" is a given in Ex 1.3a, not an answer.
7. **Not done / not applicable.**
   - No check scripts to run, since this is a paper-exercise topic. Lab 00 is a materials checklist with a self-check; there are no version commands.
   - I did not open the official pages directly (see step 3), so section wording is from search excerpts.
   - No tutoring session, as the user asked.

_Updated: 2026-12-17_

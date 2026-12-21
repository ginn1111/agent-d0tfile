# Part 1: Posting to the ledger

**Learn.** The journal lists transactions in date order, but it can't tell you "how much cash do I have?" For that, every journal line is copied into its own account. This is called **posting**, and the full set of accounts is the **ledger** (or general ledger). On paper, each account is a T-account.

How to post:
1. Make one T-account for each account that has an opening balance or appears in the journal.
2. Write any **opening balance** on the account's normal side (Module 02), marked "Open".
3. Go through the journal line by line. A debit line goes on the **left** of that account, a credit line on the **right**. Write the date next to each amount, so you can trace it back.
4. When everything is posted, work out each balance: total both sides, subtract, and write the difference on the larger side.

Small example. Opening Cash balance 3,000, then a journal entry "May 2: Dr Coworking Rent 250 / Cr Cash 250":

```
            Cash                          Coworking Rent
 Open   3,000 | May 2    250        May 2    250 |
```

Cash balance: Dr 2,750. Coworking Rent balance: Dr 250.

**Opening balances and revenue accounts.** At the start of a new year, your accountant "closes" last year's revenue, expenses and drawings into Owner's Capital, so those accounts start again from zero. You don't need to know how (it's in the Advanced list). Just note that opening balances in these exercises only appear on asset, liability and capital accounts.

## Exercise 4.1: Post a month

Use `fixtures/may-journal.md`: opening balances for May 1, plus nine journal entries.

1. Draw a T-account for every account named there (11 accounts).
2. Enter the opening balances.
3. Post all nine entries, with dates.
4. Work out every account's closing balance and its side.
5. Keep your sheet: you'll turn it into a trial balance in Part 2.

Answers: `../solutions/04-ledger-and-trial-balance/answer-key.md`, Exercise 4.1.

_Updated: 2026-12-17_

# 03: Journal entries

**Objective:** after this you can turn a plain-English business event into a balanced journal entry, including a compound entry with three lines.

**Purpose:** the journal is where every transaction is written down first, in date order, straight from its source document. The IRS describes a journal as "a book where you record each business transaction shown on your supporting documents" ("How should I record my business transactions?"; Pub 583, "Bookkeeping system"). When your accountant asks "how did you book that?", they mean "what journal entry did you make?". Format and rules follow OpenStax 3.5.

## Learn

**Source documents first.** Every entry comes from something you can show: an invoice you sent, a receipt, a bill, a bank or card statement line. No document, no entry.

**Journal entry format** (layout in `../_shared/paper-templates.md`):

```
| Date   | Account                     | Debit | Credit |
|--------|-----------------------------|-------|--------|
| Feb 5  | Office Supplies             |    85 |        |
|        |     Credit Card Payable     |       |    85 |
|        | (printer paper and ink)     |       |        |
```

- Date first, then **debit line(s) first**, then credit line(s) *indented*.
- Use account names exactly as in the chart of accounts.
- A short description underneath, so future-you knows what it was.
- Check: debit total = credit total, for every entry.

**Steps for any transaction** (Modules 01 + 02 combined):
1. Which accounts change? (Use the chart of accounts.)
2. What type is each, and is it going up or down?
3. Up or down + type → debit or credit (DEAD CLIC).
4. Write the entry and check the totals match.

**Invoiced vs paid: two different events.**
- When you *invoice* a client: Dr Accounts Receivable / Cr Design Revenue. You've earned it.
- When they *pay* that invoice: Dr Cash / Cr Accounts Receivable. Not revenue again, because you already counted it when you invoiced!
- When a client pays *on the spot* with no invoice outstanding: Dr Cash / Cr Design Revenue.

(These exercises record revenue when you invoice. Your accountant may keep your tax records on a cash basis instead. See the Advanced list in the topic README.)

**Compound entries.** Some transactions touch three or more accounts. Example: *a $900 drawing tablet, $300 paid from the bank and $600 put on the card:*

```
| Feb 20 | Equipment                   |   900 |       |
|        |     Cash                    |       |   300 |
|        |     Credit Card Payable     |       |   600 |
|        | (drawing tablet)            |       |       |
```

Debits 900 = credits 300 + 600.

## Exercises

Use the accounts in `../_shared/chart-of-accounts.md`.

**3.1 Format practice.** Write the eight transactions from Exercise 2.2 as proper journal entries (date them Jan 1 to Jan 8, with a description for each).

**3.2 A month of February.** Journalize each transaction.

| Date | Event |
|---|---|
| Feb 1 | Pay this month's coworking rent, $250, by bank transfer. |
| Feb 3 | Invoice Client A $2,000 for a website design. |
| Feb 5 | Buy printer paper and ink, $85, on the business credit card. |
| Feb 8 | Client B pays $600 by bank transfer the day you deliver a small job (no invoice was outstanding). |
| Feb 12 | Adobe subscription, $55, charged to the credit card. |
| Feb 15 | Client A pays $1,200 of the $2,000 invoice. |
| Feb 18 | The bank charges its $12 monthly fee. |
| Feb 20 | Buy a drawing tablet for $900: $300 from the bank, the rest on the credit card. |
| Feb 25 | Pay $140 off the credit card from the bank. |
| Feb 28 | Transfer $700 to your personal account for living costs. |

**3.3 Spot the error.** Each entry below is wrong. Say what's wrong and write the correct entry.

a. Paid internet bill $50: Dr Cash 50 / Cr Internet & Phone 50
b. Sent a client an invoice for $800: Dr Cash 800 / Cr Design Revenue 800
c. A client paid an $800 invoice sent last month: Dr Cash 800 / Cr Design Revenue 800
d. Took $200 from the business account for groceries: Dr Office Supplies 200 / Cr Cash 200
e. Bought a $1,000 laptop from the bank: Dr Equipment 1,000 / Cr Cash 100

## Mastery check

Journalize these five transactions. Pass = every entry has the right accounts, sides and amounts (descriptions don't count).

| Date | Event |
|---|---|
| Mar 1 | You put another $1,000 of savings into the business. |
| Mar 4 | Invoice a client $1,750 for a brochure. |
| Mar 9 | Pay $120 for online ads on the credit card. |
| Mar 15 | The client pays the $1,750 invoice. |
| Mar 20 | Buy a $2,000 camera: $500 from the bank, and the other $1,500 is a business loan the lender pays to the shop directly. |

**Retry (if you didn't pass):**

| Date | Event |
|---|---|
| Apr 2 | Pay coworking rent, $250, from the bank. |
| Apr 6 | A client pays $450 by transfer for a job you finished today (no invoice outstanding). |
| Apr 10 | Buy $60 of supplies on account from the stationery shop (pay later). |
| Apr 25 | Repay $300 of the business loan from the bank. |
| Apr 28 | Buy a $1,200 desk: $400 from the bank, $800 on the credit card. |

Answers: `../solutions/03-journal-entries/answer-key.md`

## Questions

Key: `../solutions/ANSWERS.md`.

1. Why write transactions in a journal first, instead of straight into each account?
2. What's a compound entry, and when do you need one?
3. Why is a client's payment of an existing invoice *not* recorded as revenue?
4. (retry) Name three kinds of source document that can back up a journal entry.

_Updated: 2026-12-17_

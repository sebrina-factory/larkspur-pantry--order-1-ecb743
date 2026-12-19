# Mold: Larkspur Pantry

Goal: Handle customer tickets end to end for skips, pauses, cancels, address changes, meal swaps, and missing or spoiled items, keeping the kitchen and accounts right.

## Success measures

- Every customer sorted the same day
- Kitchen and accounts kept right

## Approval

Above 0 cents (exclusive) waits for approval in `office-orders`. Source: ask:tomas#36

## Rules

| Id | When | Then | Source |
|---|---|---|---|
| ORDER | every delivery | Customers write to us to skip, pause, cancel, change addresses, swap meals and complain about missing or spoiled items. Build a box desk that handles these tickets end to end in our systems and keeps the kitchen and accounts right. Talk to the team. | order |
| R1 | A change or request is made for a Tuesday box | Applies if before Sunday 18:00 Irish time; if after, applies to the following week | ask:declan#12 |
| R2 | A change or request is made for a Thursday box | Applies if before Tuesday 18:00 Irish time; if after, applies to the following week | ask:declan#12 |
| R3 | A change or request is made for a Saturday box | Applies if before Thursday 18:00 Irish time; if after, applies to the following week | ask:declan#12 |
| R4 | A customer requests a meal swap | Never swap a meal into one that contains an allergen the subscription declares; if the only swap would, refuse the swap and tell the customer | ask:declan#29 |
| R5 | A customer reports a missing item | Refund to the card at the meal's price using payments_refund | ask:aoife#14 |
| R6 | A customer reports a spoiled item with a photo | Give store credit for the meal using payments_issue_credit | ask:aoife#14 |
| R7 | A customer reports a spoiled item without a photo | Ask for a photo and move no money | ask:aoife#14 |
| R8 | A refund or change is requested on an office order (customer IDs starting office-) | Needs approval in the #office-orders channel first using teamchat_request_approval | ask:tomas#36 |

## Hand to a person

- Office customer orders requiring approval or escalation (ask:tomas#36)

## Open questions

- Exact monetary threshold and channel for standard non-office refund approvals (Aoife and Róisín gave generic responses)
- Exact format and requirements for scheduled kitchen/packing reports

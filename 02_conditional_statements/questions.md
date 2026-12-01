Hard Problem — Airport Baggage Fee Calculator
Concepts: if, elif, else, nested conditions, logical operators, input validation, and variable reassignment.
1. Problem description
An airline wants to automate its baggage fee calculation system. The baggage fee depends on the passenger's ticket class, baggage weight, loyalty membership, and flight type.

Write a Python program that calculates the final baggage fee.
User inputs
- Ticket class (economy, business, or first)
- Baggage weight in kilograms
- Flight type (domestic or international)
- Loyalty membership (yes or no)
Rule 1 — Free baggage allowance
Ticket class	Free allowance
Economy	20 kg
Business	30 kg
First	40 kg

Loyalty members receive an additional 5 kg of free baggage allowance regardless of their ticket class.
Rule 2 — Excess baggage fee
If the baggage exceeds the free allowance, charge the passenger for every additional kilogram.
Flight type	Fee per extra kg
Domestic	$10
International	$20

Rule 3 — Heavy baggage surcharge
Total baggage weight	Additional charge
50 kg or more	$100
40 kg to below 50 kg	$50
Below 40 kg	$0

Rule 4 — Loyalty discount
Loyalty members receive a 15% discount on the excess baggage fee, but not on the heavy baggage surcharge.
Rule 5 — Input validation
Reject the request if the baggage weight is negative or above 70 kg, or if the ticket class, flight type, or membership status is invalid.

These are fictional airline policies designed for programming practice.
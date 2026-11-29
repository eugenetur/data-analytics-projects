# Relational shop session walkthrough

Start in an empty PostgreSQL database. The runnable script creates five tables and uses dummy contacts for its two customers.

| Customer | Phone | Email |
| --- | --- | --- |
| Customer A | +00 000 000 000 | customer-a@example.com |
| Customer B | +00 000 000 000 | customer-b@example.com |

## 1. Create the product and cart examples

1. Join product photos to products. The seeded photo rows resolve to the two sample product names.
2. Update both photo labels. Requery the photo table to compare the results with the initial joins.
3. Add a cart for Customer A containing the phone and watch. Customer B has no cart.

## 2. Query order totals

The left joins retain both customers. The first aggregate returns a null total for Customer B. Applying `COALESCE` displays a zero there.

| Customer | Total after COALESCE |
| --- | ---: |
| Customer A | 1500 |
| Customer B | 0 |

Sorting by total puts Customer A first. Using `HAVING` with a positive sum returns only Customer A. Ordering by name and applying `LIMIT 1` selects Customer A. Adding `OFFSET 1` selects Customer B.

# Relational shop in PostgreSQL

## What to inspect

Trace the product-photo and cart joins through the diagram, then compare the aggregate results with and without `COALESCE`.

**Setup and expected output.** In an empty PostgreSQL database, run `psql -v ON_ERROR_STOP=1 -d <database> -f relational-shop.sql` once. The script creates and seeds its own example tables. Customer A totals 1,500 and Customer B's missing order shows as NULL, then 0. The positive-total query returns Customer A, and the ordered pagination queries return A and B on separate pages.

The exercise models customers, products, product photos and carts with foreign keys. Its queries demonstrate joins, sums, `COALESCE`, `HAVING` and pagination.

![Entity relationship diagram for the PostgreSQL shop exercise](./erd-diagram.png)

Run the [SQL script](./relational-shop.sql) in an empty PostgreSQL database. It creates and seeds the example tables and runs the exercises in order. [Read the session walkthrough and expected results](./session-transcript.md).

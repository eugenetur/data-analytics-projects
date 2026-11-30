# Housing data cleaning in SQL Server

## What to inspect

Compare the parcel self-join for missing property addresses, the Y/N normalisation, and the `ROW_NUMBER` query that flags duplicate rows for review.

**Setup and expected output.** Inspect the original T-SQL or run selected statements in SQL Server against a disposable copy of `PortfolioProject.dbo.House` with the expected columns. The source data is absent from this repo. Successful runs populate converted dates and split address columns where the input permits, normalise flags, and return rows with `row_num > 1` for inspection. The final section drops columns.

The [original T-SQL exercise](./housing-data-cleaning.sql) standardises sale dates, fills missing property addresses with a parcel self-join, splits addresses and normalises the vacant-property flag. It expects the `House` table in the `PortfolioProject` database. The first line is a plain-text heading, so select the SQL statements when running the exercise.

The duplicate section identifies repeated rows with `ROW_NUMBER`. It does not delete them. The script updates the table and ends with an `ALTER TABLE … DROP COLUMN` statement. Run the exercise on a disposable copy of the data.

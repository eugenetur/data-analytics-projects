# Housing data cleaning in SQL Server

The [original T-SQL exercise](./housing-data-cleaning.sql) standardises sale dates, fills missing property addresses with a parcel self-join, splits addresses and normalises the vacant-property flag. It expects the `House` table in the `PortfolioProject` database. The first line is a plain-text heading, so select the SQL statements when running the exercise.

The duplicate section identifies repeated rows with `ROW_NUMBER`. It does not delete them. The script updates the table and ends with an `ALTER TABLE … DROP COLUMN` statement. Run the exercise on a disposable copy of the data.

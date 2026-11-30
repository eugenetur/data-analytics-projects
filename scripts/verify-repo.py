"""Read-only checks for the public workbook, documentation and SQL artefacts."""

from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from openpyxl import load_workbook
from sqlglot import exp, parse, parse_one


ROOT = Path(__file__).resolve().parents[1]


class HtmlLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attributes):
        target = dict(attributes).get({"a": "href", "img": "src"}.get(tag))
        if target:
            self.links.append(target)


def markdown_links(tokens):
    for token in tokens:
        target = token.attrGet({"link_open": "href", "image": "src"}.get(token.type, ""))
        if target:
            yield target
        if token.type in {"html_inline", "html_block"}:
            html = HtmlLinks()
            html.feed(token.content)
            yield from html.links
        yield from markdown_links(token.children or [])


def verify_links():
    markdown = MarkdownIt("commonmark").enable("table")
    bad_links = []
    count = 0
    for document in sorted(ROOT.rglob("*.md")):
        for link in markdown_links(markdown.parse(document.read_text(encoding="utf-8-sig"))):
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (document.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                bad_links.append(f"{document.relative_to(ROOT)}: {link}")
            count += 1
    if bad_links:
        raise ValueError("Broken relative paths:\n" + "\n".join(bad_links))
    print(f"Verified {count} relative Markdown links and embedded assets.")


def verify_workbooks():
    workbooks = sorted(ROOT.rglob("*.xlsx"))
    if len(workbooks) != 2:
        raise ValueError(f"Expected both published workbooks, found {len(workbooks)}.")
    for path in workbooks:
        book = load_workbook(path)
        try:
            if not book.worksheets or not any(sheet.max_row > 1 for sheet in book.worksheets):
                raise ValueError(f"Workbook has no populated sheets: {path.name}")
            print(f"Opened {path.name} ({len(book.worksheets)} worksheets).")
        finally:
            book.close()


def sql(relative):
    return (ROOT / relative).read_bytes().decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")


def parsed_statements(source, dialect):
    statements = [statement for statement in parse(source, read=dialect) if statement is not None]
    if not statements or any(isinstance(statement, exp.Command) for statement in statements):
        raise ValueError(f"Expected parsed {dialect} statements and no parser fallbacks.")
    return statements


def verify_sql():
    hotel = parsed_statements(sql("02-hotel-revenue-powerbi-sql/hotel-revenue-queries.sql"), "mysql")
    if len(hotel) != 3 or not all(isinstance(query, exp.Select) and query.find(exp.Union) for query in hotel):
        raise ValueError("Expected the three hotel SELECT queries and their year-table unions.")

    # The pinned archival file contains a prose title and unfinished batch separators.
    # Verify the whole text and parse the actual SELECT in the published excerpt.
    covid = sql("03-covid-19-mysql-analysis/covid19-data-analysis.sql")
    if sha256(covid.encode("utf-8")).hexdigest() != "d050762257fbdc83048a4bf678145724284b7b3a40839e59c81c1d30ae1509bc":
        raise ValueError("The pinned historical COVID SQL was changed.")
    excerpt = parse_one("\n".join(covid.splitlines()[99:112]), read="mysql")
    if not isinstance(excerpt, exp.Select) or not excerpt.find(exp.Join) or not excerpt.find(exp.Window):
        raise ValueError("The pinned COVID excerpt must contain its joined window aggregate.")

    housing = sql("05-sql-practice/sql-server-housing-cleaning/housing-data-cleaning.sql")
    title, _, housing = housing.partition("\n")
    if title.strip() != "Cleaning Data in SQL Queries":
        raise ValueError("Unexpected source heading in the original SQL Server exercise.")
    # Insert boundaries where the original separates un-terminated statements with a blank line.
    housing = re.sub(r"(?im)(\n[ \t]*\n)((?:select|update|alter|with)\b)", r"\1;\n\2", housing)
    # SQLGlot lacks SQL Server's comma-separated DROP COLUMN grammar. Check the
    # original clause and parse the equivalent single-column statements in memory.
    drop = re.search(r"(?im)^ALTER TABLE (PortfolioProject\.dbo\.House)\s*\nDROP COLUMN ([\w, ]+)\s*$", housing)
    if not drop:
        raise ValueError("The original multi-column DROP clause is missing or malformed.")
    table, columns = drop.groups()
    individual_drops = "\n".join(f"ALTER TABLE {table} DROP COLUMN {column.strip()};" for column in columns.split(","))
    housing = parsed_statements(housing[:drop.start()] + individual_drops + housing[drop.end():], "tsql")
    if not any(stmt.find(exp.Window) for stmt in housing) or not any(isinstance(stmt, exp.Update) for stmt in housing):
        raise ValueError("Missing SQL Server duplicate review or cleanup statements.")

    shop = parsed_statements(sql("05-sql-practice/postgresql-relational-shop/relational-shop.sql"), "postgres")
    if not isinstance(shop[0], exp.Transaction) or not isinstance(shop[-1], exp.Commit):
        raise ValueError("The PostgreSQL fixture must have an explicit transaction.")
    print("Verified MySQL report and pinned excerpt, T-SQL cleanup, and PostgreSQL fixture syntax.")


if __name__ == "__main__":
    verify_links()
    verify_workbooks()
    verify_sql()

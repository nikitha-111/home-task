import typer
import pandas as pd
from pubmed_papers.api import search_pubmed, fetch_details
from pubmed_papers.parser import parse_pubmed_xml

app = typer.Typer(help="Fetch PubMed papers with non-academic authors.")


@app.command()
def get_papers_list(
    query: str,
    file: str = typer.Option(None, "-f", "--file", help="Save output to CSV file"),
    debug: bool = typer.Option(False, "-d", "--debug", help="Print debug info"),
):
    """
    Fetch papers from PubMed based on a query and list those
    with at least one non-academic author.
    """
    ids = search_pubmed(query)
    if debug:
        typer.echo(f"Found PubMed IDs: {ids}")

    xml_text = fetch_details(ids)
    results = parse_pubmed_xml(xml_text)

    if not results:
        typer.echo("No results with non-academic authors found.")
        return

    df = pd.DataFrame(results)
    if file:
        df.to_csv(file, index=False)
        typer.echo(f"Results saved to {file}")
    else:
        typer.echo(df.to_string())


if __name__ == "__main__":
    app()

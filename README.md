# PubMed Papers CLI

Fetch PubMed papers and list those with non-academic (industry) authors.

## Setup

```bash
poetry install
```

## Usage

```bash
poetry run get-papers-list "cancer therapy" -f results.csv
```

Options:
- `-f FILE`: Save output to CSV file
- `-d`: Debug mode

## Tools Used
- [PubMed API](https://www.ncbi.nlm.nih.gov/home/develop/api/)
- [Typer](https://typer.tiangolo.com/)
- [Pandas](https://pandas.pydata.org/)

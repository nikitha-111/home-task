from typing import List
import requests

BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"


def search_pubmed(query: str, retmax: int = 20) -> List[str]:
    """
    Search PubMed for a query and return a list of PubMed IDs.
    """
    url = f"{BASE_URL}/esearch.fcgi"
    params = {"db": "pubmed", "term": query, "retmode": "json", "retmax": retmax}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    return data["esearchresult"]["idlist"]


def fetch_details(ids: List[str]) -> str:
    """
    Fetch details of PubMed articles for a list of IDs.
    Returns XML as a string.
    """
    if not ids:
        return ""
    url = f"{BASE_URL}/efetch.fcgi"
    params = {"db": "pubmed", "id": ",".join(ids), "retmode": "xml"}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.text

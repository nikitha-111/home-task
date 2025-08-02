from typing import List, Dict
import xml.etree.ElementTree as ET
import re

COMPANY_KEYWORDS = ["Inc", "Ltd", "Pharma", "Biotech", "Corporation"]
ACADEMIC_KEYWORDS = ["University", "College", "Institute"]


def is_non_academic(affiliation: str) -> bool:
    """
    Heuristic to determine if an affiliation is non-academic.
    """
    aff_upper = affiliation.upper()
    return (
        any(k.upper() in aff_upper for k in COMPANY_KEYWORDS)
        and not any(k.upper() in aff_upper for k in ACADEMIC_KEYWORDS)
    )


def parse_pubmed_xml(xml_text: str) -> List[Dict]:
    """
    Parse PubMed XML and return a list of paper info dicts.
    Filters for papers with at least one non-academic author.
    """
    if not xml_text:
        return []

    root = ET.fromstring(xml_text)
    results = []

    for article in root.findall(".//PubmedArticle"):
        pmid = article.findtext(".//PMID") or ""
        title = article.findtext(".//ArticleTitle") or ""
        year = article.findtext(".//PubDate/Year") or ""
        month = article.findtext(".//PubDate/Month") or ""
        date = f"{year}-{month}" if year and month else year

        non_academic_authors = []
        company_affiliations = []
        email = None

        for author in article.findall(".//Author"):
            fore = author.findtext("ForeName", "") or ""
            last = author.findtext("LastName", "") or ""
            name = f"{fore} {last}".strip()
            aff_list = author.findall(".//AffiliationInfo/Affiliation")
            for aff in aff_list:
                aff_text = aff.text or ""
                # Detect non-academic
                if is_non_academic(aff_text):
                    non_academic_authors.append(name)
                    company_affiliations.append(aff_text)
                # Detect email
                email_match = re.search(r"[\w\.-]+@[\w\.-]+", aff_text)
                if email_match:
                    email = email_match.group(0)

        if non_academic_authors:
            results.append({
                "PubmedID": pmid,
                "Title": title,
                "Publication Date": date,
                "Non-academic Author(s)": "; ".join(set(non_academic_authors)),
                "Company Affiliation(s)": "; ".join(set(company_affiliations)),
                "Corresponding Author Email": email or ""
            })
    return results

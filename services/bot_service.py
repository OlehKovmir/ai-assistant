from connectors.jira import get_jira_data
from connectors.sharepoint import get_sharepoint_data
from connectors.sap import get_sap_data

def route_query(message: str):
    msg = message.lower()

    sources = []
    details = {}

    if "jira" in msg or "zadanie" in msg:
        sources.append("Jira")
        details["jira"] = get_jira_data(msg)

    if "sharepoint" in msg or "dokument" in msg:
        sources.append("SharePoint")
        details["sharepoint"] = get_sharepoint_data(msg)

    if "sap" in msg or "finanse" in msg:
        sources.append("SAP")
        details["sap"] = get_sap_data(msg)

    if not sources:
        return ["unknown"], {"info": "Nie znalazłam danych"}

    return sources, details
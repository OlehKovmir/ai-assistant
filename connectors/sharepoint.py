def get_sharepoint_data(query: str):
    return {
        "system": "SharePoint",
        "data": f"Pobrałam dokumenty dla: {query}"
    }
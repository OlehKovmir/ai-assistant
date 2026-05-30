def get_servicenow_data(query: str):
    return {
        "system": "ServiceNow",
        "data": f"Znalazłam zgłoszenia dla: {query}"
    }
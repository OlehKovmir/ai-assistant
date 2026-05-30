def get_jira_data(query: str):
    return {
        "system": "Jira",
        "data": f"Znalazłam zadania związane z: {query}"
    }
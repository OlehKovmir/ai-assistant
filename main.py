from fastapi import FastAPI
from models import ChatRequest, ChatResponse
from services.bot_service import route_query
from settings import settings

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Bot działa!"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    sources, details = route_query(request.message)

    successful_sources = []
    failed_sources = []

    for source in sources:
        key = source.lower()
        if key in details and "data" in details[key]:
            successful_sources.append(source)
        else:
            failed_sources.append(source)

    if successful_sources:
        response = f"Sprawdziłam systemy: {', '.join(successful_sources)} i znalazłam informacje."
    else:
        response = "Nie udało mi się znaleźć danych w dostępnych systemach."

    if failed_sources:
        response += f" Nie udało mi się połączyć z: {', '.join(failed_sources)}."

    return ChatResponse(
        bot_name=settings.BOT_NAME,
        response=response,
        sources=sources,
        details=details
    )
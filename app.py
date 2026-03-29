from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.memory import ConversationBufferMemory
from retailnexus.router.lib_semantic_router import (
    SemanticRouter,
    PRODUCT_ROUTE_NAME,
    CHITCHAT_ROUTE_NAME
)
from retailnexus.chain import create_chitchat_chain
from retailnexus.agent import ShoppingAgent
import uvicorn

# ── Environment ────────────────────────────────────────────────────────────────
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# ── Core Components ────────────────────────────────────────────────────────────
LLM            = ChatGoogleGenerativeAI(temperature=0, model="gemini-1.5-flash")
SHARED_MEMORY  = ConversationBufferMemory(return_messages=True)
SEMANTIC_ROUTER = SemanticRouter()

app = FastAPI(
    title="RetailNexus AI Engine", 
    description="High-performance, asynchronous AI shopping assistant powered by FastAPI and Google Gemini."
)

templates = Jinja2Templates(directory="templates")

if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")
if os.path.exists("public"):
    app.mount("/public", StaticFiles(directory="public"), name="public")

async def handle_query(query: str) -> dict:
    """
    Route and process a user query asynchronously.
    """
    guided_route = SEMANTIC_ROUTER.guide(query)

    if guided_route == CHITCHAT_ROUTE_NAME:
        chain    = create_chitchat_chain(LLM, SHARED_MEMORY)
        response = await chain.ainvoke({"input": query})
    elif guided_route == PRODUCT_ROUTE_NAME:
        agent    = ShoppingAgent(LLM, SHARED_MEMORY)
        # Using ainvoke for async LangChain agent execution
        response = await agent.ainvoke(query)
    else:
        response = "I'm not sure how to help with that. Could you rephrase your question?"

    # Normalise response to a plain string
    content = (
        response.content if hasattr(response, "content")
        else response["output"] if isinstance(response, dict) and "output" in response
        else str(response)
    )

    # Persist turn in shared memory
    SHARED_MEMORY.chat_memory.add_user_message(query)
    SHARED_MEMORY.chat_memory.add_ai_message(content)

    return {"response": content, "type": guided_route}


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """
    Serve the front-end chat interface.
    """
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/get", response_class=JSONResponse)
async def get_bot_response(msg: str = ""):
    """
    API Endpoint to handle chat messages.
    """
    user_message = msg.strip()
    if not user_message:
        return JSONResponse({"response": "Please enter a message.", "type": "error"})
    
    response = await handle_query(user_message)
    return JSONResponse(response)


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=5000, reload=True)

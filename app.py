
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Dict
from dotenv import load_dotenv
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.agents.models import ListSortOrder

app = FastAPI(title="Azure AI Agent API")


load_dotenv()  # Load environment variables from .env file
endpoint = os.getenv("END_POINT")
agent_id = os.getenv("AGENT_ID")
# Pydantic model for incoming chat request
class ChatRequest(BaseModel):
    user_id: str       # Unique identifier for the user
    user_message: str  # Message from the user

# Initialize Azure AI Client
project = AIProjectClient(
    credential=DefaultAzureCredential(),
    endpoint=endpoint
)

# Fetch your agent
agent = project.agents.get_agent(agent_id)

# Dictionary to store user_id and thread_id
user_threads: Dict[str, str] = {}

# Endpoint to handle chat requests
@app.post("/chat")
def chat_with_agent(request: ChatRequest):
    try:
        user_id = request.user_id

        # 1. Check if user already has a thread, else create a new one
        if user_id in user_threads:
            thread_id = user_threads[user_id]
        else:
            thread = project.agents.threads.create()
            thread_id = thread.id
            user_threads[user_id] = thread_id

        # 2. Send user message to the thread
        project.agents.messages.create(
            thread_id=thread_id,
            role="user",
            content=request.user_message
        )

        # 3. Process the agent run
        run = project.agents.runs.create_and_process(
            thread_id=thread_id,
            agent_id=agent.id
        )

        if run.status == "failed":
            raise HTTPException(status_code=500, detail=f"Agent run failed: {run.last_error}")

        # 4. Get all messages from the thread
        messages = project.agents.messages.list(thread_id=thread_id, order=ListSortOrder.ASCENDING)

        # 5. Prepare response
        response_texts = []
        for msg in messages:
            if msg.text_messages:
                response_texts.append({
                    "role": msg.role,
                    "text": msg.text_messages[-1].text.value
                })

        return {"thread_id": thread_id, "messages": response_texts}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

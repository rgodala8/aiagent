"""
AI Agent built with LlamaIndex, Arcade, and Vapi
Under 100 lines of code following the guide
"""

from llama_index.core import Settings
from llama_index.llms.openai import OpenAI
from llama_index.core.tools import FunctionTool
from llama_index.core.agent import ReActAgent
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# 1. LLM Setup
Settings.llm = OpenAI(model="gpt-4o-mini", temperature=0.1)

# 2. Email Tool (Arcade Gmail)
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email through Arcade Gmail"""
    api_key = os.getenv("ARCADE_API_KEY")
    # Arcade API call - adjust endpoint as needed
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    data = {"to": to, "subject": subject, "body": body}
    # Note: Update this URL to match Arcade's actual API endpoint
    response = requests.post("https://api.arcade.chat/v1/gmail/send", headers=headers, json=data)
    if response.status_code == 200:
        return f"Email sent to {to}"
    else:
        return f"Failed to send email: {response.text}"

email_tool = FunctionTool.from_defaults(
    fn=send_email,
    name="send_email",
    description="Send an email through Arcade Gmail. Takes recipient email, subject, and body text."
)

# 3. Voice Tool (Vapi)
def make_voice_call(phone: str, script: str) -> str:
    """Place a phone call using Vapi"""
    api_key = os.getenv("VAPI_API_KEY")
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    data = {"phoneNumber": phone, "assistant": {"firstMessage": script}}
    # Note: Update this URL to match Vapi's actual API endpoint
    response = requests.post("https://api.vapi.ai/call", headers=headers, json=data)
    if response.status_code == 200:
        call_id = response.json().get("id", "unknown")
        return f"📞 Call started (id={call_id})"
    else:
        return f"Failed to start call: {response.text}"

call_tool = FunctionTool.from_defaults(
    fn=make_voice_call,
    name="make_voice_call",
    description="Place a phone call using Vapi. Takes phone number and script to read."
)

# 4. Agent Assembly
agent = ReActAgent(
    tools=[email_tool, call_tool],
    llm=Settings.llm,
    verbose=True,
    system_prompt=(
        "You are a helpful AI assistant with access to email and phone call capabilities. "
        "When given a task, break it down into steps and use the available tools. "
        "Be explicit about what actions you're taking."
    )
)

# Helper function for easier interaction
import asyncio

async def chat_async(message: str):
    """Chat with the agent (async)"""
    handler = agent.run(user_msg=message)
    result = await handler
    return result

def chat(message: str):
    """Chat with the agent (synchronous wrapper)"""
    return asyncio.run(chat_async(message))

# 5. Example Usage
if __name__ == "__main__":
    response = chat(
        "Call +14155550123 and read the appointment reminder, "
        "then email the transcript to alice@example.com"
    )
    print(response)


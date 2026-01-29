from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai

app = FastAPI()

# CORS Setup taake Frontend se baat ho sake
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. API KEY Yahan dalein
GEMINI_API_KEY = "YOUR_API_KEY_HERE"
genai.configure(api_key=GEMINI_API_KEY)

# 2. Latest 2026 Model
model = genai.GenerativeModel('gemini-1.5-flash')

# 3. Chat History initialize (Ye AI ko baatein yaad rakhne mein madad karega)
chat_session = model.start_chat(history=[])

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"status": "Blue AI is Online with History!"}

@app.post("/chat")
async def chat_with_ai(request: ChatRequest):
    try:
        # History ke saath message bhejna
        response = chat_session.send_message(request.message)
        
        # AI ka jawab wapas bhejna
        return {"reply": response.text}
        
    except Exception as e:
        print(f"Error: {e}")
        # Agar quota ya koi aur masla ho
        error_msg = str(e)
        if "429" in error_msg:
            return {"reply": "Wait karein! Limit khatam ho gayi hai. 1 minute baad try karein."}
        return {"reply": f"Technical Error: {error_msg}"}
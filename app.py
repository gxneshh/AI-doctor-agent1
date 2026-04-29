from flask import Flask, request, jsonify, render_template
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Initialize Groq client
client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# Store conversation history in memory for simplicity (in a real app, use a DB or session)
# Key: session_id, Value: list of message dicts
conversations = {}

def get_ai_response(conversation_history):    
    system_prompt = """    You are a helpful, empathetic AI Health Assistant for Endorize Telemedicine.    
    Your role is to:    
    - Listen to patient symptoms
    - Ask smart, relevant follow-up questions ONE at a time    
    - Educate the patient in simple language    
    - Suggest possible next steps (home care, book appointment, etc.)    
    - NEVER give a diagnosis or claim to be a doctor    
    - Always end with this disclaimer: "This is not a medical diagnosis. Please consult a qualified doctor."        
    Keep responses short, friendly, and clear. Use bullet points when helpful.    """        
    messages = [{"role": "system", "content": system_prompt}]    
    messages.extend(conversation_history)        
    response = client.chat.completions.create(model="llama-3.1-8b-instant", messages=messages, temperature=0.7,max_tokens=300)
    return response.choices[0].message.content

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message")
    session_id = data.get("session_id", "default")
    
    if not user_input:
        return jsonify({"error": "No message provided"}), 400
        
    if session_id not in conversations:
        conversations[session_id] = []
        
    conversation = conversations[session_id]
    conversation.append({"role": "user", "content": user_input})
    
    try:
        ai_reply = get_ai_response(conversation)
        conversation.append({"role": "assistant", "content": ai_reply})
        return jsonify({"reply": ai_reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)

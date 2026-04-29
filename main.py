from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)
def get_ai_response(conversation_history):    
    system_prompt = """    You are a helpful, empathetic AI Health Assistant for Endorize Telemedicine.    
    Your role is to:    - Listen to patient symptoms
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
# Simple conversation loop (for testing)
print("Endorize AI Health Assistant: Hi! How are you feeling today? Tell me about your symptoms.")
conversation = []
while True:    
    user_input = input("You: ")    
    if user_input.lower() in ["exit", "quit", "bye"]:       
        print("AI: Thank you! Stay healthy!")        
        break        
    conversation.append({"role": "user", "content": user_input})        
    ai_reply = get_ai_response(conversation)   
    print(f"AI Assistant: {ai_reply}")        
    conversation.append({"role": "assistant", "content": ai_reply})
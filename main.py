from a2wsgi import ASGIMiddleware
from fastapi import FastAPI, Depends, HTTPException, Header
import ollama
import os
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
from openai import OpenAI

load_dotenv()

API_KEYS_CREDITS = {os.getenv("API_KEY"): 500000}

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (or specify your frontend URL)
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (POST, GET, etc.)
    allow_headers=["*"],  # Allow all headers
)

wsgi_app = ASGIMiddleware(app)

def verify_api_key(x_api_key: str = Header(None)):
    if x_api_key is None or API_KEYS_CREDITS.get(x_api_key, 0) is None:
        raise HTTPException(status_code=401, detail="Invalid API KEY.")
    
    if API_KEYS_CREDITS[x_api_key] <= 0:
        raise HTTPException(status_code=403, detail="No credits left.")
    
    return x_api_key

@app.post("/generate")
def generate(prompts: str, x_api_key: str = Depends(verify_api_key)):
    API_KEYS_CREDITS[x_api_key] -= 1 
    # response = ollama.chat(
    # model="deepseek-r1:7b",
    # messages=[
    #     {"role": "system", "content": "You are an expert AI providing detailed and accurate answers."},
    #     {"role": "user", "content": prompts} 
    #     ]
    # )
    # content = response["message"]["content"]
    # if "</think>" in content:
    #     content = content.split("</think>")[1].strip()
    
    # return {"message": content.encode('utf-8')}

    #open oruter Dolphin3.0 Mistral 24B    #const prompt = document.getElementById('prompt').value.trim();

    

    client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="Your API KEY",
    )

    completion = client.chat.completions.create(
    extra_headers={
        "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
        "X-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
    },
    extra_body={},
    # model="deepseek/deepseek-chat:free",
    # model="deepseek/deepseek-r1-zero:free",
    model="meta-llama/llama-3.3-70b-instruct:free",
    messages=[
        {"role": "system", "content": "Give answer according to prompt"},
        # {"role": "system", "content": "You are an expert AI providing detailed and accurate answers."},
        {"role": "user", "content": prompts} 
        ]
    )

    return {"message":completion.choices[0].message.content}

    # GROQ_API_KEY = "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"

    # client = Groq(api_key=GROQ_API_KEY)
    # response = client.chat.completions.create(
    #     messages=[
    #             {"role": "system", "content": "You are a helpful assistant, If possible draw image based on data."},
    #             {"role": "user", "content": f"Question: {prompts}"}
    #         ],
    #         model="llama-3.3-70b-versatile"
    #     )
    
    # return {"message":response.choices[0].message.content}



@app.get("/")
def root():
    return {"message": "Welcome to Royal Capital LLM Service".encode('utf-8')}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="103.139.236.63", port=9000)

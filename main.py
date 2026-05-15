from fastapi import FastAPI

# 1. Initialize your API
app = FastAPI()

# 2. Create a "Get" endpoint
@app.get("/")
def home():
    return {"message": "Welcome to my 10th grade API project!"}

# 3. Create an endpoint that solves a problem (Greeting)
@app.get("/greet")
def greet_user(name: str):
    return {"reply": f"Hello {name}, your API is working perfectly!"}

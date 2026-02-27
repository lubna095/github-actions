from fastapi import fastapi

app =FastAPI()  # ! this is python fastapi code.

@app.get("/")  # ? this is app decorator
def home():
    return {"message":"api is deployed at Hagging Face Spaces."} 


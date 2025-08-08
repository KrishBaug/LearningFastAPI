from fastapi import FastAPI

# Create a FastAPI application
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI"}
    
     
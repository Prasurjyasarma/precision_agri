from fastapi import FastAPI

app = FastAPI(title="Precision Agriculture Weed net Gateway API")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Precision Agriculture Weed Detection API Gateway"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

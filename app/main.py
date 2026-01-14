from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Backend is running  GOOGOGOGGOGOGOGOO"}

@app.get("/api/health")
def health():
    return {"status": "okey"}

@app.get("/nhung/health")
def health():
    return{"status" : "hiii"}
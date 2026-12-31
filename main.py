from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def task_api():
    return {
        "name": "Task API",
        "version": "1.0" ,
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health_monitoring():
    return {"status": "ok"}
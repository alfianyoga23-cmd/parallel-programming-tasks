from fastapi import FastAPI
import asyncio

app = FastAPI(title="Async FastAPI Demo")

@app.get("/")
async def root():
    return {"message": "FastAPI async API is running"}

@app.get("/async-task")
async def async_task():
    # simulasi pekerjaan I/O non-blocking
    await asyncio.sleep(2)
    return {"result": "task finished asynchronously"}

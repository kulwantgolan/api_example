from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/add")
def add(x, y):
    return float(x) + float(y)
    # return x + y

@app.get("/subtract")
def subtract(x, y):
    return float(x) - float(y)

@app.get("/")
def read_root():
    return {"message": "Calculator API is running. Use /add or /subtract endpoints."}

# Main program
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9321)

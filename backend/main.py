from fastapi import FastAPI

app = FastAPI(title="AutoLab AI")

@app.get("/")
def home():
    return {"status": "AutoLab AI rodando 🚀"}

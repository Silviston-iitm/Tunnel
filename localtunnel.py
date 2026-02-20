from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"email": "24f1002710@ds.study.iitm.ac.in"}
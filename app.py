from fastapi import FastAPI

zeta_store = []

alpha_app = FastAPI()

@alpha_app.get("/")
def root():
    return {"msg": "notes api running"}

@alpha_app.post("/add/{note}")
def add(note: str):
    zeta_store.append(note)
    return {"notes": zeta_store}

@alpha_app.get("/all")
def all_notes():
    return {"notes": zeta_store}
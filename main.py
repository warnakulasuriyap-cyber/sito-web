from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Spieghiamo a FastAPI che i file dentro "static" sono accessibili
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    # Restituisce direttamente il file HTML
    return FileResponse('static/home.html')

from datetime import datetime

@app.get("/ora")
def dammi_ora():
    # Restituiamo un dizionario (JSON)
    return {"orario": datetime.now().strftime("%H:%M:%S")}

    # NUOVO: Endpoint con parametro di query
@app.get("/saluta")
def saluta_utente(nome: str):
    return {"messaggio": f"Ciao {nome}, benvenuto nel server di Terza!"}

@app.get("/somma")
def somma(a: float, b: float):
    return {"risultato": a + b}

@app.get("/calcola")
def calcola(a: float, b: float, op: str):
    if op == "somma":
        risultato = a + b
    elif op == "sottrazione":
        risultato = a - b
    elif op == "moltiplicazione":
        risultato = a * b
    elif op == "divisione":
        if b == 0:
            return {"errore": "Divisione per zero!"}
        risultato = a / b
    else:
        return {"errore": "Operazione non valida"}

    return {"risultato": risultato}
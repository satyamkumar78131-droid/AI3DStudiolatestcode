"""AI 3D Studio optional Python backend (Render).
Core app is unlimited/free/fast in browser; this backend only enhances prompt spec.
If it sleeps/quota ends, frontend local parser + procedural engine keeps working.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
app=FastAPI(title="AI 3D Studio Backend")
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_methods=["*"],allow_headers=["*"])
class SpecIn(BaseModel):
    prompt:str=""
@app.get("/health")
def health(): return {"status":"healthy","unlimited_free":True,"core_engine":"browser-procedural"}
@app.post("/spec")
def spec(data:SpecIn):
    p=data.prompt.lower()
    rules=[("Car",["car","gt40","gaadi"]),("Character",["character","sage","kurta","person"]),("Street",["street","avenue","road","sadak"]),("Building",["building","house","ghar","shop","dukaan","temple"]),("Tree",["tree","ped","neem"]),("Animal",["cow","gaay","dog","animal"]),("Props",["bench","streetlight","barrier"]),("Object",["robot","chair","table","lamp"])]
    cat=next((c for c,ws in rules if any(w in p for w in ws)),"Object")
    return {"category":cat,"prompt":data.prompt,"realism":"ultra","export":"glb","unlimited":True,"fully_free":True}

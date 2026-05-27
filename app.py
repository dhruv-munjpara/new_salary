from fastapi import FastAPI
import pickle
from fastapi.middleware.cors import CORSMiddleware

model=pickle.load(open("salary_pre_api.pkl","rb"))

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"msg":"API is working"}

@app.post("/predict")
def predict(data:dict):
    Experience=data["Experience"]
    Age=data["Age"]
    skill_level=data["Skill_Level"]
    Projects=data["Projects"]

    result=model.predict([[Experience,Age,skill_level,Projects]])

    return{"Experience":Experience,"Age":Age,"Skill_Level":skill_level,"Projects":Projects,
            "Predicted Salary":float(result[0])}
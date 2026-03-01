from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "垃圾分类API"}
@app.get("/classify")
def classify(item: str = "香蕉"):
    return {"item": item, "type": "湿垃圾"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

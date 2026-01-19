from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from src.common.settings import PORT
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


@app.get("/")
def greeting():
    data = {"greeting": "124"}
    return {"status": "ok", "message": "greetings", "data": jsonable_encoder(data)}


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=PORT)

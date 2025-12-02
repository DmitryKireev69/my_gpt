from contextlib import asynccontextmanager

from fastapi import FastAPI, Body, Request
from fastapi.middleware.cors import CORSMiddleware
from db import Base, engine, get_user_requests, add_request_data
from gemini_client import get_answer_from_gemini


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    print('Все таблицы созданны!')
    yield


app = FastAPI(lifespan=lifespan, title='My Gemini')

@app.get("/requests")
async def get_my_requests(request: Request):
    ip_address = request.client.host
    print('ip_address =' + ip_address)
    result = get_user_requests(ip_address)
    return result

@app.post("/requests", status_code=201)
async def send_message(request: Request, message: str = Body(embed=True)) -> dict:
    ip_address = request.client.host
    print('ip_address =' + ip_address)
    answer = get_answer_from_gemini(message)
    add_request_data(request.client.host,message, answer)
    return {'answer': answer}


app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5500'],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
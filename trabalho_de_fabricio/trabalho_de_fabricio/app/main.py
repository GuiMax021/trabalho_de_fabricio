from fastapi import FastAPI
from routers.aluno_router import router

app = FastAPI(title='CRUD de Alunos')

app.include_router(router)

@app.get('/')
def home():
    return {'message': 'FastAPI + MongoDB + Docker - CRUD de Alunos'}

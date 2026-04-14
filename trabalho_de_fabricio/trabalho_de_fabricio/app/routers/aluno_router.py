from fastapi import APIRouter
from schemas.aluno_schema import Aluno
from services.aluno_service import *

router = APIRouter(prefix='/alunos', tags=['Alunos'])


@router.get('')
def list_alunos():
    return get_all_alunos_service()


@router.post('')
def create_new_aluno(aluno: Aluno):
    return create_aluno_service(aluno)


@router.get('/{aluno_id}')
def get_aluno(aluno_id: str):
    return get_aluno_by_id_service(aluno_id)


@router.put('/{aluno_id}')
def update_existing_aluno(aluno_id: str, aluno: Aluno):
    return update_aluno_service(aluno_id, aluno)


@router.delete('/{aluno_id}')
def delete_existing_aluno(aluno_id: str):
    return delete_aluno_service(aluno_id)

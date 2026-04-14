from repositories.aluno_repository import *


def format_aluno(aluno):
    aluno['_id'] = str(aluno['_id'])
    return aluno


def create_aluno_service(aluno):
    result = create_aluno(aluno.model_dump())
    return {'message': 'Aluno criado com sucesso', 'id': str(result.inserted_id)}


def get_all_alunos_service():
    alunos = get_all_alunos()
    return [format_aluno(aluno) for aluno in alunos]


def get_aluno_by_id_service(aluno_id):
    try:
        aluno = get_aluno_by_id(aluno_id)
    except Exception:
        return {'error': 'ID inválido'}

    if not aluno:
        return {'error': 'Aluno não encontrado'}

    return format_aluno(aluno)


def update_aluno_service(aluno_id, aluno):
    try:
        result = update_aluno(aluno_id, aluno.model_dump())
    except Exception:
        return {'error': 'ID inválido'}

    if result.matched_count == 0:
        return {'error': 'Aluno não encontrado'}

    return {'message': 'Aluno atualizado com sucesso'}


def delete_aluno_service(aluno_id):
    try:
        result = delete_aluno(aluno_id)
    except Exception:
        return {'error': 'ID inválido'}

    if result.deleted_count == 0:
        return {'error': 'Aluno não encontrado'}

    return {'message': 'Aluno deletado com sucesso'}

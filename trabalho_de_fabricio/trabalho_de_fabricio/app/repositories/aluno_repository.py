from bson import ObjectId
from database import alunos_collection


def create_aluno(aluno_dict):
    return alunos_collection.insert_one(aluno_dict)


def get_all_alunos():
    return list(alunos_collection.find())


def get_aluno_by_id(aluno_id):
    return alunos_collection.find_one({'_id': ObjectId(aluno_id)})


def update_aluno(aluno_id, aluno_dict):
    return alunos_collection.update_one(
        {'_id': ObjectId(aluno_id)},
        {'$set': aluno_dict}
    )


def delete_aluno(aluno_id):
    return alunos_collection.delete_one({'_id': ObjectId(aluno_id)})

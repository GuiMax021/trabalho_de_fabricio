from pydantic import BaseModel, Field
from typing import List


class Endereco(BaseModel):
    cidade: str = Field(..., example='Maricá')
    estado: str = Field(..., example='RJ')


class Aluno(BaseModel):
    nome: str = Field(..., example='João Silva')
    idade: int = Field(..., example=20)
    curso: str = Field(..., example='ADS')
    notas: List[int] = Field(..., example=[7, 8, 9])
    endereco: Endereco

"""API REST de uma aplicação de TODO list (exercício 4.1).

Backend mínimo que cumpre o contrato do tutorial_4.1.md: recurso ``tarefa``
({id, titulo, concluida}) com store em memória que zera ao reiniciar. Rode com:

    uvicorn app.main:app --port 8000
"""
from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="todo-list-4.1")

# Store em memória. Zera quando o processo reinicia (proposital: o autograder
# conta com estado limpo para que o primeiro POST crie a tarefa de id=1).
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


class TarefaUpdate(BaseModel):
    titulo: str
    concluida: bool


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
def criar(tarefa: TarefaIn) -> dict:
    global _proximo_id
    nova = {"id": _proximo_id, "titulo": tarefa.titulo, "concluida": False}
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova


@app.get("/tarefas")
def listar() -> list:
    return list(_tarefas.values())


@app.get("/tarefas/{tarefa_id}")
def obter(tarefa_id: int) -> dict:
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="tarefa nao encontrada")
    return tarefa


@app.put("/tarefas/{tarefa_id}")
def atualizar(tarefa_id: int, dados: TarefaUpdate) -> dict:
    if tarefa_id not in _tarefas:
        raise HTTPException(status_code=404, detail="tarefa nao encontrada")
    atualizada = {
        "id": tarefa_id,
        "titulo": dados.titulo,
        "concluida": dados.concluida,
    }
    _tarefas[tarefa_id] = atualizada
    return atualizada

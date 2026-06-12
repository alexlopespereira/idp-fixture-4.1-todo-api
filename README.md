# TODO list API — exercício 4.1 (fixture de teste)

API REST de referência que cumpre o contrato do exercício 4.1 (recurso
`tarefa = {id, titulo, concluida}`, store em memória). Usada para validar o
autograder ponta a ponta.

## Rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

## Contrato

| Método | Rota | Resposta |
|--------|------|----------|
| GET    | `/health` | `{"status":"ok"}` |
| POST   | `/tarefas` | `201` `{"id","titulo","concluida":false}` |
| GET    | `/tarefas/{id}` | a tarefa, ou `404` |
| GET    | `/tarefas` | lista de tarefas |
| PUT    | `/tarefas/{id}` | a tarefa atualizada, ou `404` |

## Validar

Reinicie a API (store limpo) e, em outro terminal no repo:

```bash
autograde validar 4.1
```

## Notas

Reinicie a API antes de `autograde validar 4.1` para o store voltar vazio (id=1).

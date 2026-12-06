# LISTA DE TAREFAS
Este projeto trata-se de uma lista de tarefas simples que roda no terminal.
Para este projeto escolhi a utilização de um banco de dados com SQLite.
Possui testes automatizados para checagem de possíveis erros durante a construção do sistema.

## Funcionalidades
- Criar tarefa;
- Listar tarefas;
- Marcar tarefa como feita;
- Deletar tarefa.

## Tecnologias
- Python;
- SQLite;
- pytest.

## Como rodar
Pré-requisito: Python 3.10 ou superior

1. Clone o repositório:
```
git clone https://github.com/DimitriDomingo/lista-tarefas
```

2. Entre na pasta:
```
cd lista-tarefas
```

3. Execute o programa:
```
python main.py
```

Após isso o banco de dados será criado automaticamente como `tarefas.db`.

## Como rodar os testes

1. Instale o pytest:
```
python -m pip install pytest
```

2. Comando para rodar os testes:
```
python -m pytest
```

Se tiver feito tudo corretamente deverá aparecer em verde no terminal:
```
=============== 8 passed ===============
```

## Estrutura do projeto

- `database.py`: Arquivo que guarda a conexão com o banco de dados e as funções que fazem o CRUD;
- `main.py`: Menu interativo, é o arquivo que o usuário executa;
- `test_database.py`: Arquivo que guarda os testes automatizados;
- `.gitignore`: Impede que arquivos gerados, como o banco `tarefas.db` e as pastas de cache, sejam enviados para o GitHub.

## O que eu aprendi

- Proteção contra SQL injection, usando parâmetros `?` em vez de montar o SQL com f-string;
- `rowcount`, para descobrir quantas linhas foram alteradas e saber se o id existia;
- `tmp_path`, para criar um banco de dados temporário só para os testes;
- `capsys`, para capturar o que a função imprime na tela e conferir nos testes;
- Sabotagem de testes, quebrando o código de propósito para provar que os testes realmente detectam o erro;
- Separação entre buscar e exibir, para simplificar o código e evitar repetições desnecessárias.
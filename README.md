
# Gerenciador de Tarefas

Projeto desenvolvido em Python para gerenciar tarefas pelo terminal.

## Funcionalidades

- Adicionar tarefas
- Listar tarefas cadastradas
- Marcar tarefas como concluídas
- Excluir tarefas com confirmação
- Salvar tarefas automaticamente em arquivo JSON
- Carregar tarefas ao iniciar o programa
- Validar entradas do usuário
- Tratar erros de leitura e gravação de arquivos

## Tecnologias utilizadas

- Python
- JSON
- Unittest

## Como executar

1. Tenha o Python instalado.
2. Baixe ou clone este repositório.
3. Abra a pasta do projeto no terminal.
4. Execute o comando:

```bash
py main.py
```

## Como executar os testes

Para executar os testes automatizados, utilize:

```bash
py -m unittest test_main -v
```

O projeto possui 14 testes automatizados que verificam as funcionalidades e o tratamento de erros.

## Estrutura do projeto

```text
gerenciador-de-tarefas/
│
├── main.py
├── tarefas.json
├── test_main.py
└── README.md
```

## Autor

Desenvolvido como projeto de estudo em Python.

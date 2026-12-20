# 🏋️ Sistema para Academia

Sistema desktop simples para gerenciar alunos de uma academia, desenvolvido em Python como projeto de estudo.

## ✨ Funcionalidades

- Cadastrar alunos com nome, telefone (opcional), idade, peso e altura
- Calcular o IMC e mostrar sua classificação
- Listar todos os alunos cadastrados
- Consultar e buscar alunos pelo nome
- Modo administrador
- Salvar os dados em um banco de dados local

## 📸 Telas do sistema

![Menu](screenshots/01-menu.png)
![Cadastrar aluno](screenshots/02-cadastrar.png)
![Lista de alunos](screenshots/03-lista.png)
![Consultar aluno](screenshots/04-consultar.png)

## 🛠️ Tecnologias

- **Python**
- **CustomTkinter** — interface gráfica
- **SQLite** — banco de dados local

## ▶️ Como executar

1. Instale a dependência da interface:

```bash
pip install -r requirements.txt
```

2. Execute a interface:

```bash
python interface.py
```

O banco de dados `alunos.db` é criado automaticamente ao iniciar o sistema.

## 📁 Estrutura do projeto

```text
sistema-para-academia/
├── index.py       # Regras de negócio e acesso ao banco de dados
├── interface.py   # Telas e interação com o usuário
├── requirements.txt
├── screenshots/   # Prints das telas
├── .gitignore
└── README.md
```

## 📌 Status

Projeto de estudo em desenvolvimento. Novas funcionalidades e melhorias serão adicionadas conforme o aprendizado evoluir.

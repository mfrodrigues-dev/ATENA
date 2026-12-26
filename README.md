# 🌙 ATENA — Assistente Pessoal

**Uma assistente pessoal inteligente para organização de tarefas, produtividade e planejamento.**

A ATENA é um projeto desenvolvido em Python com o objetivo de criar uma assistente pessoal com identidade visual própria, funcionalidades de gerenciamento de tarefas e uma interface temática inspirada em um universo mágico.

O projeto combina desenvolvimento de software, organização de dados e experiência visual.

## ✨ Funcionalidades

- 📚 Cadastro de tarefas.
- 📝 Descrição e organização das atividades.
- 🔴 Definição de prioridades: alta, média e baixa.
- 📅 Definição de prazos.
- ⏳ Visualização de tarefas pendentes.
- ✅ Conclusão de tarefas.
- 🗑️ Exclusão de tarefas.
- 📊 Painel com resumo das atividades.
- 📖 Página dedicada à biblioteca da ATENA.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Streamlit | Interface da aplicação |
| SQLAlchemy | Mapeamento e gerenciamento do banco de dados |
| SQLite | Banco de dados |
| Git | Controle de versão |
| GitHub | Hospedagem do código |

## 🐈‍⬛ Identidade da ATENA

A ATENA possui uma identidade visual própria, representada por uma gatinha preta de olhos violetas luminosos.

Sua personalidade combina inteligência, organização, humor e um toque de sarcasmo.

A proposta é transformar uma ferramenta de produtividade em uma experiência mais agradável e personalizada.

## 📂 Estrutura do projeto

```text
ATENA/
│
├── assets/
│   └── biblioteca/
│       └── cenario.png
│
├── atena oficial/
│   └── atena.png.png
│
├── database/
│   ├── connection.py
│   ├── models.py
│   └── init_db.py
│
├── modules/
│   └── tasks/
│       └── repository.py
│
├── pages/
│   └── 1_biblioteca.py
│
├── app.py
└── README.md
```

## 🚀 Executando o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/mfrodrigues-dev/ATENA.git
```

### 2. Entre na pasta

```bash
cd ATENA
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Instale as dependências

```bash
pip install streamlit sqlalchemy
```

### 6. Execute a aplicação

```bash
streamlit run app.py
```

## ☁️ Publicação

O projeto está hospedado no GitHub e possui implantação no Streamlit Community Cloud.

**Repositório:** https://github.com/mfrodrigues-dev/ATENA

## 🎯 Objetivo do projeto

A ATENA é um projeto de aprendizado e desenvolvimento prático, criado para aprofundar conhecimentos em:

- Programação com Python.
- Desenvolvimento de aplicações.
- Banco de dados relacionais.
- Arquitetura e organização de código.
- Controle de versão com Git.
- Publicação de aplicações na nuvem.

## 🔮 Próximos passos

- Implementar animações próprias para a personagem.
- Desenvolver interações e respostas personalizadas da ATENA.
- Expandir as funcionalidades de gerenciamento de tarefas.
- Melhorar a persistência dos dados.
- Evoluir a interface e a experiência do usuário.
- Desenvolver novos módulos para a assistente.

---

**Desenvolvido com dedicação, Python e uma gatinha chamada ATENA. 🐈‍⬛🌙**

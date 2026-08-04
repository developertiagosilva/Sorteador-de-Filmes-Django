# 🎬 Sorteador de Filmes – Django

Um projeto desenvolvido com **Python e Django** que realiza o sorteio aleatório de filmes vencedores do Oscar e registra cada sorteio em um histórico armazenado no banco de dados SQLite.

## 📸 Demonstração

O sistema possui duas telas principais:

* **Sorteador de Filmes**: realiza um sorteio aleatório.
* **Histórico de Sorteios**: exibe todos os filmes sorteados anteriormente.

O layout foi desenvolvido com uma identidade visual inspirada no universo do cinema, utilizando uma paleta escura com detalhes dourados.

## 🚀 Tecnologias utilizadas

* Python 3
* Django 6
* SQLite3
* HTML5
* CSS3
* Google Fonts

## 📂 Estrutura do projeto

```
DJANGO_53/
│
├── app/
│   ├── migrations/
│   ├── templates/
│   │   └── app/
│   │       ├── sorteio.html
│   │       └── historico.html
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── projeto/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/sorteador-filmes-django.git
cd sorteador-filmes-django
```

### 2. Criar e ativar o ambiente virtual

#### Windows

```bash
python -m venv .venv
.venv\\Scripts\\activate
```

#### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Aplicar as migrações

```bash
python manage.py migrate
```

### 5. Executar o servidor

```bash
python manage.py runserver
```

Acesse no navegador:

```
http://127.0.0.1:8000/
```

## 🎲 Funcionalidades

* Sorteio aleatório de filmes.
* Registro automático do histórico.
* Exibição organizada dos sorteios realizados.
* Interface responsiva com tema cinematográfico.

## 📌 Próximas melhorias

* Adicionar mais filmes ao banco de dados.
* Cadastro de filmes via painel administrativo do Django.
* Filtro por ano ou diretor.
* Paginação do histórico.
* Integração com uma API de filmes (TMDb ou OMDb).

## 👨‍💻 Autor

**Tiago Carvalho**

Desenvolvido como projeto de estudo para prática de Django, templates, rotas, modelos e persistência de dados com SQLite.

---

⭐ Se este projeto foi útil para você, deixe uma estrela no repositório!

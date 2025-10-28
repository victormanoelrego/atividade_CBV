# 🎬 Catálogo de Filmes (Django)

Sistema web em Django para gerenciar um catálogo de filmes, com CRUD completo usando Class-Based Views.

## ⚙️ Tecnologias
- Python 3
- Django 5
- HTML/CSS (templates)

## 🧱 Funcionalidades
- Listar filmes
- Detalhar filme
- Criar novo filme
- Editar filme existente
- Excluir filme

## 🛣️ Rotas principais
| Rota | Descrição |
|------|------------|
| `/` | Lista todos os filmes |
| `/novo/` | Adiciona um novo filme |
| `/<id>/` | Detalhes de um filme |
| `/<id>/editar/` | Editar um filme |
| `/<id>/deletar/` | Excluir um filme |

## 📸 Prints
Adicione aqui as capturas de tela:
1. Tela de listagem
2. Formulário de novo filme
3. Página de detalhes
4. Confirmação de exclusão

---

## ▶️ Como rodar o projeto

```bash
git clone https://github.com/seuusuario/catalogo_filmes.git
cd catalogo_filmes
python -m venv venv
source venv/bin/activate  # ou venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py runserver

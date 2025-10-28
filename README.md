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
   <img width="1920" height="966" alt="image" src="https://github.com/user-attachments/assets/93f5b0ad-9d5c-4d97-9241-27e1c1f6926b" />
   
2. Formulário de novo filme
   <img width="1920" height="1001" alt="image" src="https://github.com/user-attachments/assets/2d417b44-5436-4788-8c1e-a1d416cc0a60" />
   
3. Página de detalhes
   <img width="766" height="318" alt="image" src="https://github.com/user-attachments/assets/2bbcd248-f88d-4a87-84c8-f7a76a2f9d1e" />
   
4. Confirmação de exclusão
   <img width="572" height="251" alt="image" src="https://github.com/user-attachments/assets/bf293c8b-018e-4221-9c19-b946d37b5704" />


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

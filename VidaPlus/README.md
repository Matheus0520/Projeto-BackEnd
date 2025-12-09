# VidaPlus SGHSS

Protótipo acadêmico de um Sistema de Gestão Hospitalar e Serviços de Saúde (SGHSS) em Django + Django REST Framework.

## Tecnologias
- Python / Django / Django REST Framework
- MySQL
- Bootstrap 5 (templates)

## Como rodar
1. Criar venv (opcional):
   ```bash
   python -m venv venv && source venv/bin/activate
   ```
2. Instalar dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Configurar `.env` a partir de `.env.example`.
4. Aplicar migrações:
   ```bash
   python manage.py migrate
   ```
5. Subir servidor:
   ```bash
   python manage.py runserver
   ```
6. (Opcional) Criar superusuário para /admin/:
   ```bash
   python manage.py createsuperuser
   ```

## Exemplo de `.env`
```
DEBUG=True
SECRET_KEY=defina-uma-chave
ALLOWED_HOSTS=127.0.0.1,localhost

MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DB=railway
MYSQL_USER=user
MYSQL_PASSWORD=senha
```

## Endpoints principais
- HTML:
  - `/pacientes/login/`, `/pacientes/area/`
  - `/profissionais/login/`, `/profissionais/area/`
  - `/admin-area/` (dashboard custom) e `/admin/` (admin Django)
- API Pacientes:
  - `GET/POST /api/pacientes/pacientes/`
  - `GET/PUT/DELETE /api/pacientes/pacientes/<id>/`
  - `GET/POST /api/pacientes/consultas/`
- API Profissionais:
  - `GET/POST /api/profissionais/profissionais/`
  - `GET/PUT/DELETE /api/profissionais/profissionais/<id>/`
  - `GET/POST /api/profissionais/receitas/`


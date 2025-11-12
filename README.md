# API - Global Solution 2025: O Futuro do Trabalho
## Plataforma de Upskilling/Reskilling 2030+

Esta é a API RESTful para a Global Solution 2025 (3ESPR), com o tema "O Futuro do Trabalho". A API serve como backend para uma plataforma de qualificação (Upskilling) e requalificação (Reskilling) de profissionais para as carreiras de 2030+.

A solução foi desenvolvida em **Python** com **FastAPI** e segue uma arquitetura em camadas (Controller, Service, Repository).

---

## 🛠️ Stack Tecnológica

* **Linguagem:** Python 3.11+
* **Framework:** FastAPI
* **Banco de Dados:** MySQL
* **ORM:** SQLAlchemy
* **Migrações:** Alembic (equivalente ao Flyway)
* **Validação:** Pydantic (equivalente ao Bean Validation)

---

## ⚙️ Como Executar o Projeto Localmente

Siga os passos abaixo para configurar e executar a aplicação.

### 1. Pré-requisitos

* Ter o [Python](https://www.python.org/downloads/) (versão 3.11 ou superior) instalado.
* Ter o [MySQL Server](https://dev.mysql.com/downloads/installer/) (versão 8.0+) instalado.

### 2. Configuração do Banco de Dados

1.  Abra o seu cliente MySQL (Workbench ou terminal).
2.  Crie um novo banco de dados (schema) com o nome:
    ```sql
    CREATE DATABASE soa_global_solution;
    ```
3.  **IMPORTANTE:** O projeto precisa da sua senha do MySQL. Você deve configurar a string de conexão em **dois** lugares:
    * No arquivo `alembic.ini` (linha 64, `sqlalchemy.url`):
        ```ini
        sqlalchemy.url = mysql+pymysql://root:sua_senha_aqui@localhost/soa_global_solution
        ```
    * No arquivo `app/database.py` (linha 7, `SQLALCHEMY_DATABASE_URL`):
        ```python
        SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:sua_senha_aqui@localhost/soa_global_solution"
        ```
    *(Troque `root` e `sua_senha_aqui` pela sua senha do MySQL).*

### 3. Instalação e Execução

1.  Clone este repositório:
    ```bash
    git clone https://github.com/EnzzoMont/Plataforma_Upskilling_Reskilling.git
    cd [NOME_DO_SEU_REPOSITORIO]
    ```

2.  Crie e ative um ambiente virtual:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  Instale todas as dependências:
    ```bash
    pip install -r requirements.txt
    ```

4.  Execute as migrações para criar as tabelas e inserir os dados iniciais (seeds):
    ```bash
    alembic upgrade head
    ```

5.  Inicie o servidor da API:
    ```bash
    uvicorn app.main:app --reload --reload-dir app
    ```

### 4. Testando a API

A API estará rodando em `http://127.0.0.1:8000`.

A documentação interativa (Swagger UI) está disponível em:
**[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

---

## 🚀 Exemplos de Requisições

Você pode testar todos os endpoints pela interface do `/docs`, mas aqui estão exemplos de JSON para as operações `POST` (Criar) e `PUT` (Atualizar).

### 👤 Usuários e Trilhas 

```json
{
  "nome": "Profissional do Futuro",
  "email": "futuro@fiap.com.br",
  "area_atuacao": "Inteligência Artificial",
  "nivel_carreira": "Em transição"
}

{
  "nome": "Profissional Atualizado",
  "email": "futuro.atualizado@fiap.com.br",
  "area_atuacao": "IA & Green Tech",
  "nivel_carreira": "Senior"
}

{
  "nome": "Nova Trilha de Cibersegurança",
  "descricao": "Foco em defesa digital e LGPD.",
  "nivel": "INTERMEDIARIO",
  "carga_horaria": 60,
  "foco_principal": "Segurança"
}

{
  "nome": "Trilha de Cibersegurança Avançada",
  "descricao": "Foco em defesa digital, LGPD e IA.",
  "nivel": "AVANCADO",
  "carga_horaria": 90,
  "foco_principal": "Segurança"
}
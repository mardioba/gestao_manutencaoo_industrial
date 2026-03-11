# Sistema de Gestão de Manutenção Industrial (MVP)

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-blue.svg)

Este projeto é um *Minimum Viable Product (MVP)* para digitalização de processos de Manutenção Industrial. O objetivo principal é substituir o controle frágil via planilhas (Excel/VBA) por uma aplicação robusta, com banco de dados relacional e APIs que fornecem indicadores chave de performance (KPIs) em tempo real.

## 🚀 Funcionalidades Principais

* **Gestão de Ativos:** Cadastro e acompanhamento de status operacional (Máquina Parada/Em Operação).
* **Ordens de Serviço (OS):** Fluxo simplificado para abertura, apontamento de homem-hora, uso de materiais e encerramento com registro de causa raiz.
* **Cálculo de KPIs Integrados (Tempo Real):**
  * **MTBF** (Mean Time Between Failures)
  * **MTTR** (Mean Time To Repair)
  * **Disponibilidade Física** (Availability Ratio)
  * **Backlog de Manutenção** (Baseado na capacidade técnica disponível vs horas estimadas)
  * **Apuração de Custos** (Por OS e por Ativo)
* **API RESTful:** Documentada automaticamente via Swagger UI (OpenAPI).

## 🛠️ Stack Tecnológica

* **Backend Framework:** FastAPI (Desempenho assíncrono e validação com Pydantic)
* **ORM:** SQLAlchemy 2.0+
* **Banco de Dados:** PostgreSQL (Para segurança transacional e integridade referencial em ambiente fabril)
* **Análise de Dados:** Pandas (Para migração/importação carga inicial)

## 📁 Estrutura do Projeto

A estrutura foi desenhada seguindo as melhores práticas do ecosistema FastAPI para facilitar a escalabilidade futura:

```
gestao_manutencaoo_industrial/
├── app/
│   ├── api/
│   │   └── endpoints/   # Controladores da API (Rotas)
│   ├── core/            # Configurações globais (Env, Database Setup)
│   ├── models/          # Entidades SQLAlchemy (Mapeamento Relacional)
│   ├── schemas/         # Validadores Pydantic (Input/Output API)
│   ├── services/        # Regras de Negócio Puras (e.g., Lógica de KPIs matemáticos)
│   ├── tests/           # Suíte de Testes Unitários com Pytest
│   └── main.py          # Ponto de entrada da aplicação
├── scripts/
│   ├── import_csv.py    # Utilitário para mock/migração de planilhas antigas
│   └── mock_data.csv    # Dados de exemplo estruturados
├── requirements.txt
└── README.md
```

## ⚙️ Instalação e Execução (Ambiente Debian/Linux)

### 1. Pré-requisitos
A aplicação foi validada em sistema *Debian 12 Bookworm*.
Instale o PostgreSQL e crie o banco de dados inicial:

```bash
sudo apt update
sudo apt install postgresql postgresql-contrib python3-venv python3-pip
sudo -u postgres psql -c "CREATE USER postgres WITH PASSWORD 'postgres';"
sudo -u postgres psql -c "CREATE DATABASE sgm_db OWNER postgres;"
```

### 2. Configurando o Ambiente Virtual
Clone ou acesse o diretório do projeto: `cd gestao_manutencaoo_industrial`
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Carga Inicial de Dados (Opcional)
Se você migrou planilhas antigas, utilize o script construído para popular o PostgreSQL rapidamente:
```bash
python scripts/import_csv.py scripts/mock_data.csv
```

### 4. Iniciando a API
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
A API estará disponível em `http://localhost:8000`.

## 📚 Documentação da API

Quando o servidor está rodando, a FastAPI provisiona automaticamente a documentação interativa:
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

O Swagger permite testar o fluxo de Abertura de OS e consultar o Dashboard de Máquinas via browser sem precisar do frontend configurado.

## 🎯 Próximos Passos (Roadmap)
- [] Autenticação e Perfis (Operador vs Gerente) usando OAuth2/JWT.
- [] Front-end visual rico (Vue/React) integrado ou Painel Rápido com Streamlit.
- [] Migrações estruturadas via Alembic.

---
*Este software foi idealizado para ambientes fabris reais, mantendo entrada de dados assíncrona focada em tablets/totens industriais do chão de fábrica.*

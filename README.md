# Desafio Blips - API de Gestão de Leads

API desenvolvida com **FastAPI** e **MongoDB** para gerenciamento de
leads, com integração a um serviço externo para enriquecimento de dados.

## Pré-requisitos

-   **Docker** e **Docker Compose** (Recomendado)\
-   Ou **Python 3.11+** e **MongoDB** rodando localmente

------------------------------------------------------------------------

## Como Rodar o Projeto

Você pode executar o projeto de duas formas: usando Docker (mais
simples) ou manualmente em sua máquina.

### Opção 1: Via Docker (Recomendado)

O projeto já possui configuração para subir a API e o banco de dados
simultaneamente.

1.  Na raiz do projeto, execute:

``` bash
docker-compose up --build
```

2.  Aguarde os logs indicarem que a aplicação subiu.

-   **API:** Disponível em http://localhost:8000\
-   **MongoDB:** Rodando internamente e exposto na porta **27017**

------------------------------------------------------------------------

### Opção 2: Execução Manual (Local)

Caso prefira rodar sem Docker:

1.  Inicie o MongoDB\
    Certifique-se de que o MongoDB está rodando na porta **27017**.

2.  Crie e ative o ambiente virtual:

``` bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

3.  Instale as dependências:

``` bash
pip install -r requirements.txt
```

Isso instalará pacotes como `fastapi`, `uvicorn` e `motor`.

4.  Inicie a aplicação:

``` bash
uvicorn app.main:app --reload
```

A API estará rodando em **http://127.0.0.1:8000**.

------------------------------------------------------------------------

## Como Testar Manualmente

A API possui documentação automática (Swagger UI) para facilitar os
testes.

Acesse:

http://localhost:8000/docs

Utilize os endpoints disponíveis:

### Endpoints Principais

#### POST `/leads` --- Criar Lead

Cria um novo lead e busca automaticamente a data de nascimento.

Exemplo de payload:

``` json
{
  "name": "João da Silva",
  "email": "joao@exemplo.com",
  "phone": "+55 11 99999-9999"
}
```

#### GET `/leads` --- Listar Leads

Retorna a lista de todos os leads cadastrados.

#### GET `/leads/{lead_id}` --- Buscar Lead por ID

Retorna os detalhes de um lead específico.

#### GET `/health` --- Health Check

Verifica se o serviço está online.

------------------------------------------------------------------------

## Arquitetura Adotada

O projeto segue uma arquitetura em camadas para organizar as
responsabilidades:

-   **Routes (`app/api`)**\
    Recebem as requisições HTTP e validam os dados de entrada usando
    esquemas Pydantic.

-   **Services (`app/services`)**\
    Contêm a lógica de negócio:

    -   `LeadService`: Gerencia a criação e busca de leads.\
    -   `ExternalAPIService`: Responsável pela comunicação com a API
        externa (`dummyjson.com`).

-   **Repositories (`app/repositories`)**\
    Gerenciam o acesso ao banco de dados MongoDB utilizando o driver
    assíncrono **Motor**.

-   **Core**\
    Configurações centralizadas e variáveis de ambiente.

------------------------------------------------------------------------

## Comportamento em Falha da API Externa

O sistema foi projetado para ser resiliente a falhas na integração
externa:

-   Ao criar um lead, o sistema tenta obter a data de nascimento via API
    externa.
-   Se a API externa falhar (timeout ou erro):
    -   O erro é logado\
    -   O processo de criação **não é interrompido**
-   O lead é salvo no banco de dados com o campo `birth_date` como
    `null`.

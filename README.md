# PNCP Dashboard

Dashboard web para consulta de contratações públicas via API do [Portal Nacional de Contratações Públicas (PNCP)](https://pncp.gov.br).

## Estrutura do projeto

```
pncp-dashboard/
├── backend/
│   └── proxy.py          # Servidor Flask que faz proxy para a API do PNCP
├── frontend/
│   └── dashboard.html    # Interface web para visualização dos dados
├── requirements.txt      # Dependências Python
└── README.md
```

## Pré-requisitos

- Python 3.8 ou superior
- pip

## Instalação

```bash
# 1. Entre na pasta do projeto
cd pncp-dashboard

# 2. (Opcional) Crie e ative um ambiente virtual
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt
```

## Como rodar

### 1. Inicie o backend (proxy Flask)

```bash
python backend/proxy.py
```

O servidor ficará disponível em `http://localhost:5000`.

### 2. Abra o frontend

Abra o arquivo `frontend/dashboard.html` diretamente no navegador:

```bash
# Windows
start frontend/dashboard.html

# Linux/macOS
open frontend/dashboard.html
```

## Como usar

1. Informe o **CNPJ do órgão** (14 dígitos, sem pontuação).
2. Selecione o **ano** e a **página** desejada.
3. Clique em **Buscar** para listar as contratações.

## Endpoints do proxy

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/<endpoint>` | Repassa a requisição para `https://pncp.gov.br/api/pncp/v1/<endpoint>` |

Exemplo:
```
GET http://localhost:5000/api/orgaos/00394494000101/contratacoes?ano=2024&pagina=1&tamanhoPagina=20
```

## Observações

- O proxy é necessário para evitar bloqueios de CORS ao acessar a API do PNCP diretamente pelo navegador.
- Em produção, configure variáveis de ambiente e desative o modo `debug` do Flask.

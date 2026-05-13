# Conversor de Moedas

> 🟢 Júnior — Conversor em tempo real via AwesomeAPI

## Diagrama

```mermaid
flowchart TD
    A([Início]) --> B[Ler moeda origem/destino]
    B --> C[Ler valor]
    C --> D[GET AwesomeAPI]
    D --> E{OK?}
    E -->|Não| F[Exibir erro] --> B
    E -->|Sim| G[Calcular e exibir]
    G --> H{Mais?}
    H -->|Sim| B
    H -->|Não| I([Fim])
```

## Tecnologias

- Python 3.11+
- requests
- AwesomeAPI

## Como usar

```bash
pip install -r requirements.txt
python main.py
```

## Estrutura

```
conversor-moedas-py/
├── main.py
└── requirements.txt
```

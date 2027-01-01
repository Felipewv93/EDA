# Análise Exploratória de Dados

Repositório com projetos práticos desenvolvidos durante a faculdade na disciplina de Análise Exploratória de Dados (EDA). Os projetos aplicam Python para preparar datasets, investigar padrões, criar visualizações e comunicar conclusões baseadas nos dados.

## Projetos

### [Auto MPG](auto_mpg/README.md)

Explora dados de veículos e investiga como peso, número de cilindros, potência, ano-modelo e origem se relacionam com a eficiência de combustível (`mpg`). O fluxo inclui conversão e limpeza de `horsepower`, estatísticas e agrupamentos, dispersão de peso versus MPG, boxplot por cilindros e matriz de correlação.

Para executar, a partir da pasta do projeto:

```bash
cd auto_mpg
pip install -r requirements.txt
python main.py
```

Os gráficos são salvos em `auto_mpg/assets/`.

### [Monitoramento de Infraestrutura de TI](monitoramento_ti/README.md)

Analisa métricas de servidores, incluindo latência, uso de CPU e memória, por tipo de serviço. O projeto verifica valores ausentes e duplicados, calcula estatísticas descritivas, compara distribuições com histogramas e boxplots e analisa a correlação entre CPU e latência.

Para executar, a partir da pasta do projeto:

```bash
cd monitoramento_ti
pip install -r requirements.txt
python main.py
```

Os gráficos são salvos em `monitoramento_ti/assets/`.

## Tecnologias

Os projetos usam Python e, conforme a análise, Pandas, NumPy, Matplotlib e Seaborn.

## Organização do repositório

```text
EDA/
├── auto_mpg/
│   ├── assets/
│   ├── data/
│   ├── src/
│   ├── main.py
│   └── README.md
├── monitoramento_ti/
│   ├── assets/
│   ├── data/
│   ├── src/
│   ├── main.py
│   └── README.md
└── README.md
```

## Observações

Este é um README provisório.

Novos projetos e exercícios serão adicionados a este índice conforme o desenvolvimento das atividades acadêmicas.

# Análise Exploratória de Dados: Auto MPG

## Objetivo

Este projeto analisa dados de veículos do dataset `auto-mpg.csv`, investigando relações entre eficiência de combustível (MPG), peso, número de cilindros, ano do modelo e origem.

## Estrutura do projeto

```text
auto_mpg/
├── assets/
├── data/
│   └── auto-mpg.csv
├── src/
│   ├── carregamento.py
│   ├── estatistica.py
│   ├── limpeza.py
│   └── visualizacao.py
├── main.py
├── EDA_Auto_MPG.ipynb
├── README.md
└── requirements.txt
```

## Requisitos e execução

Instale as dependências e execute o programa a partir da pasta `auto_mpg`:

```bash
pip install -r requirements.txt
python main.py
```

Os gráficos são salvos na pasta `assets/`.

## Etapas da análise

1. **Carregamento:** leitura do CSV localizado em `data/auto-mpg.csv`.
2. **Limpeza:** conversão de `horsepower` para tipo numérico e remoção de registros que não puderam ser convertidos. O dataset possui 6 valores inválidos nessa coluna; após a remoção, restam 392 veículos. A verificação inicial não encontrou valores ausentes declarados nem registros duplicados.
3. **Estatística e agrupamentos:** resumo estatístico das variáveis, média de MPG por número de cilindros e ano do modelo, além da média de peso por origem e para a origem 1.
4. **Visualizações:** dispersão de peso e MPG com distinção por cilindros e linha de tendência; boxplot de MPG por cilindros; matriz de correlação das variáveis numéricas.

## Storytelling dos resultados

Após a conversão de `horsepower` e a remoção dos seis registros inválidos, a análise foi realizada sobre 392 veículos. A eficiência média foi de 23,45 MPG. A correlação entre peso e MPG foi de aproximadamente -0,83, enquanto a correlação entre cilindros e MPG foi de -0,78. Na amostra, isso indica que veículos mais pesados e com mais cilindros tendem a apresentar menor eficiência; essas associações não demonstram, por si só, causalidade.

A comparação por cilindros reforça esse padrão: veículos com quatro cilindros apresentaram média de 29,28 MPG, enquanto os de oito cilindros tiveram média de 14,96 MPG. O gráfico de dispersão ajuda a observar a tendência entre peso e eficiência, e o boxplot mostra a distribuição de MPG em cada configuração de motor. Esses resultados podem apoiar comparações de consumo, mas devem ser considerados junto a características como potência e cilindrada.

Também foi observada uma tendência de aumento de eficiência ao longo dos anos-modelo disponíveis: a média foi de 17,69 MPG em 1970 e 32,00 MPG em 1982. A correlação entre ano-modelo e MPG foi de aproximadamente 0,58. Em conjunto, os resultados sugerem mudanças relevantes na eficiência dos veículos ao longo do período estudado, mas outras variáveis e o contexto histórico devem ser considerados antes de atribuir esse avanço a um único fator.

 # Análise Exploratória de Dados de Infraestrutura de TI

 ## 1. Objetivo

 Este projeto realiza uma Análise Exploratória de Dados (EDA) sobre o arquivo
 `data/monitoramento_ti_infra.csv`. O objetivo é investigar o comportamento dos
 servidores, identificar possíveis padrões de desempenho e comunicar os resultados
 por meio de uma narrativa técnica baseada nos dados.

 A análise foi desenvolvida em Python utilizando as bibliotecas Pandas, Matplotlib e Seaborn.

 ## 2. Estrutura do projeto

 ```text
 monitoramento_ti/
 ├── data/
 │   └── monitoramento_ti_infra.csv
 ├── assets/
 │   ├── boxplot_cpu.png
 │   ├── boxplot_memoria.png
 │   ├── heatmap_correlacao.png
 │   └── histograma_latencia.png
 ├── src/
 │   ├── carregamento.py
 │   ├── estatistica.py
 │   ├── verificacao.py
 │   └── visualizacao.py
 ├── main.py
 ├── README.md
 └── requirements.txt
 ```

 ## 3. Requisitos

 Instale as dependências do projeto com:

 ```bash
 pip install -r requirements.txt
 ```

 Bibliotecas utilizadas:

 - Pandas: carregamento, tratamento e análise dos dados;
 - Matplotlib: criação e salvamento dos gráficos;
 - Seaborn: visualizações estatísticas e mapa de calor.

 ## 4. Execução

 A partir da pasta `monitoramento_ti`, execute:

 ```bash
 python main.py
 ```

 O programa carrega o dataset, executa as verificações de qualidade, calcula as
 estatísticas solicitadas e salva os gráficos na pasta `assets/`.

 ## 5. Etapas da análise

 ### 5.1 Limpeza e preparação dos dados

 A função `verificar_dados`, localizada em `src/verificacao.py`, realiza as seguintes
 verificações:

 - quantidade de valores nulos em cada coluna;
 - quantidade de registros duplicados;
 - categorias disponíveis na coluna `metric_type`, que representa o tipo de serviço;
 - tipo de dado de cada coluna.

 O dataset contém 500 registros e 7 colunas:

 - `timestamp`: data e horário da medição;
 - `server_id`: identificador do servidor;
 - `metric_type`: tipo de serviço monitorado;
 - `latency_ms`: latência medida em milissegundos;
 - `cpu_usage_pct`: percentual de uso da CPU;
 - `memory_usage_gb`: uso de memória em gigabytes;
 - `status_code`: código retornado pelo serviço.

 Resultado da verificação:

 - valores nulos: nenhum valor ausente nas colunas analisadas;
 - duplicados: nenhum registro duplicado;
 - serviços encontrados: `web_server`, `api_gateway` e `database`;
 - tipos de dados observados: `str`, `float` e `int`.

 ### 5.2 Análise estatística descritiva

 A função `calcular_estatisticas`, em `src/estatistica.py`, calcula média, mediana,
 desvio padrão, mínimo e máximo para latência, CPU e memória.

 | Métrica | Média | Mediana | Desvio padrão | Mínimo | Máximo |
 | --- | ---: | ---: | ---: | ---: | ---: |
 | Latência (ms) | 49,75 | 50,81 | 14,87 | 0,53 | 90,65 |
 | CPU (%) | 49,98 | 50,46 | 25,15 | 5,06 | 94,88 |
 | Memória (GB) | 17,20 | 17,06 | 8,62 | 2,02 | 31,78 |

 A proximidade entre média e mediana da latência e da memória indica distribuições
 relativamente equilibradas. Já o desvio padrão da CPU mostra uma variação relevante
 no uso do processamento entre as medições.

 ### 5.3 Histogramas de latência

 O histograma de latência é gerado em `src/visualizacao.py` pela função
 `gerar_histograma`. O gráfico mostra a distribuição dos valores de `latency_ms`,
 incluindo uma curva de densidade para facilitar a identificação da concentração das
 observações.

 Arquivo gerado:

 - [Histograma de latência](assets/histograma_latencia.png)

 ### 5.4 Boxplots de CPU e memória por serviço

 A função `gerar_boxplot` cria dois boxplots agrupados por `metric_type`:

 - uso de CPU por tipo de serviço;
 - uso de memória por tipo de serviço.

 Os boxplots permitem comparar a dispersão entre `api_gateway`, `database` e
 `web_server`, além de indicar possíveis valores extremos por meio dos pontos fora
 dos limites da caixa.

 Arquivos gerados:

 - [Boxplot de CPU](assets/boxplot_cpu.png)
 - [Boxplot de memória](assets/boxplot_memoria.png)

 Médias por tipo de serviço:

 | Serviço | Latência média (ms) | CPU média (%) | Memória média (GB) |
 | --- | ---: | ---: | ---: |
 | `api_gateway` | 48,91 | 50,68 | 17,22 |
 | `database` | 49,98 | 47,30 | 18,02 |
 | `web_server` | 50,35 | 51,66 | 16,47 |

 ### 5.5 Correlação entre CPU e latência

 A função `gerar_heatmap` calcula a correlação entre `cpu_usage_pct` e `latency_ms`
 utilizando o método padrão de correlação do Pandas e apresenta o resultado em um
 mapa de calor.

 Arquivo gerado:

 - [Heatmap de correlação](assets/heatmap_correlacao.png)

 A correlação calculada foi de aproximadamente **-0,0016**, muito próxima de zero.
 Portanto, neste dataset específico, não existe evidência de uma relação linear
 relevante entre o uso de CPU e a latência. Isso indica que outros fatores, como
 tipo de serviço, comportamento da aplicação, rede ou banco de dados, podem explicar
 melhor as variações de latência.

 ## 6. Storytelling dos resultados

 O monitoramento analisou 500 medições distribuídas entre os serviços `web_server`,
 `api_gateway` e `database`. A latência média foi de 49,75 ms, com valor máximo de
 90,65 ms, enquanto o uso médio de CPU ficou próximo de 50% e a utilização de memória foi de 17,2 GB em média. Entre os serviços, o `web_server` apresentou a maior latência média, 50,35 ms, e também o maior uso médio de CPU, 51,66%. Apesar disso, a diferença para os demais serviços é pequena, o que sugere um comportamento geral relativamente homogêneo no período observado.

 Do ponto de vista operacional, foram encontrados códigos de status `404` e `500`
 além das respostas de sucesso `200` e `201`. Esses registros merecem investigação,
 pois podem representar falhas de rota, indisponibilidade ou erros internos da
 aplicação. Os boxplots devem ser utilizados para localizar períodos ou serviços com
 maior dispersão de CPU e memória, ajudando a priorizar a análise de outliers e a
 capacidade dos servidores.

 O heatmap mostrou correlação praticamente nula entre CPU e latência
 (`-0,0016`). Assim, não é adequado concluir que aumentar o uso de CPU, isoladamente,
 provoca aumento da latência neste conjunto de dados. A equipe de infraestrutura deve
 complementar essa investigação com informações de rede, tempo de resposta do banco
 de dados, quantidade de requisições e distribuição temporal dos códigos de erro antes
 de decidir por escalabilidade ou redimensionamento dos servidores.
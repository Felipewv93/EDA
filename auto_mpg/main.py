from src.carregamento import carregar_dados
from src.limpeza import limpar_dados
from src.estatistica import calcular_estatisticas
from src.visualizacao import gerar_graficos


df = carregar_dados()

df = limpar_dados(df)

calcular_estatisticas(df)
gerar_graficos(df)

from src.carregamento import carregar_dados
from src.verificacao import verificar_dados
from src.estatistica import calcular_estatisticas
from src.visualizacao import gerar_graficos

df = carregar_dados()

verificar_dados(df)

calcular_estatisticas(df)

gerar_graficos(df)

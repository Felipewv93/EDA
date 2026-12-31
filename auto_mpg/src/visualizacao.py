import matplotlib.pyplot as plt
import seaborn as sns


def gerar_graficos(df):
	
	print(f'\nGerando gráficos...')

	try:
		sns.scatterplot(data=df, x="weight", y="mpg", hue="cylinders")
		sns.regplot(data=df, x="weight", y="mpg", scatter=False)
		plt.title("Relação entre Peso e Eficiência")
		plt.xlabel("Peso")
		plt.ylabel("MPG")
		plt.tight_layout()
		plt.savefig("assets/dispersao_peso_mpg.png")
		plt.close()

		sns.boxplot(data=df, x="cylinders", y="mpg")
		plt.title("Distribuição de MPG por Número de Cilindros")
		plt.xlabel("Número de Cilindros")
		plt.ylabel("MPG")
		plt.tight_layout()
		plt.savefig("assets/boxplot_mpg.png")
		plt.close()

		correlacao = df.corr(numeric_only=True)
		sns.heatmap(correlacao, annot=True)
		plt.title("Matriz de Correlação")
		plt.xticks(rotation=45)
		plt.tight_layout()
		plt.savefig("assets/heatmap_correlacao.png")
		plt.close()

		print("Gráficos salvos na pasta assets.")

	except Exception as e:
		print("Erro na geração de gráficos: ", e)

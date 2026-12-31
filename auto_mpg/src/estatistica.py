def calcular_estatisticas(df):
	print(f'\nIniciando análise dos dados...')

	try:
		print("\nResumo estatístico:")
		print(df.describe().round(2))

		print("\nMédia de MPG por número de cilindros:")
		print(df.groupby("cylinders", as_index=False)["mpg"].mean().round(2))

		print("\nMédia de MPG por ano do modelo:")
		print(df.groupby("model year", as_index=False)["mpg"].mean().round(2))

		print("\nMédia de peso por origem:")
		print(df.groupby("origin", as_index=False)["weight"].mean().round(2))

	except Exception as e:
		print("Erro ao analisar dados: ", e)

import pandas as pd


def limpar_dados(df):
    print(f'\nIniciando verificação e limpeza dos dados...')

    try:
        print("\nValores nulos:")
        print(df.isnull().sum())

        print("\nDuplicados:")
        print(df.duplicated().sum())

        print("\nTipos de dados:")
        print(df.dtypes)

        print(f'\nTransformando os dados da coluna horsepower em tipo numérico, e convertendo em NaN os que não puderem ser transformados...')
        df["horsepower"] = pd.to_numeric(df["horsepower"], errors="coerce")
        print(f'\nRegistros NaN em horsepower: {df["horsepower"].isna().sum()}')

        print(f'\nExcluindo os dados NaN...')
        df = df.dropna(subset="horsepower")
        print(f'Registros após a limpeza: {len(df)}')

        return df

    except Exception as e:
        print("Erro na verificação dos dados: ", e)

import pandas as pd

class MineradorDados:

    def __init__(self, vendas, clientes, cursos):
        self.vendas = pd.read_csv(vendas)
        self.clientes = pd.read_csv(clientes)
        self.cursos = pd.read_csv(cursos)

    def tratar_dados(self):
        self.vendas = self.vendas.dropna()
        self.clientes = self.clientes.dropna()
        self.cursos = self.cursos.dropna()

    def integrar_dados(self):
        df = self.vendas.merge(self.clientes, on="id_cliente")
        df = df.merge(self.cursos, on="id_curso")
        self.df_final = df
        return df

    def gerar_metricas(self):
        df = self.df_final

        df["ticket_medio"] = df["valor"] / df["quantidade"]

        total_curso = df.groupby("nome_curso")["valor"].sum()
        total_cliente = df.groupby("nome_cliente")["valor"].sum()

        return {
            "dados": df,
            "total_curso": total_curso,
            "total_cliente": total_cliente
        }
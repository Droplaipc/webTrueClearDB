import pandas as pd
from src.methods.quali import NormalizacionTexto, EliminarDuplicados, CastearColumnas
from src.methods.quanti import ImputarNulosNum, ImputarNulosCondicional

class CleanManager:
    def __init__(self, dataframe: pd.DataFrame, config_tipos=None, config_condicional=None):
        self.df = dataframe.copy()
        self.config_tipos = config_tipos
        self.config_condicional = config_condicional

        self.metodos_disponibles = {
            "NormalizacionTexto": NormalizacionTexto,
            "EliminarDuplicados": EliminarDuplicados,
            "ImputarNulosMedia": lambda df: ImputarNulosNum(df, estrategia='mean'),
            "ImputarNulosMediana": lambda df: ImputarNulosNum(df, estrategia='median'),
            "CastearColumnas": lambda df: CastearColumnas(df, self.config_tipos),
            "ImputacionCondicional": lambda df: ImputarNulosCondicional(df, self.config_condicional)
        }

    def aplicar_pipeline(self, pasos: list):
        for paso in pasos:
            if paso in self.metodos_disponibles:
                print(f"Pipeline: Ejecutando '{paso}'...")
                self.df = self.metodos_disponibles[paso](self.df)
        return self.df
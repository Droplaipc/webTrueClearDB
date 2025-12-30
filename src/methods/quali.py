import pandas as pd
import unicodedata

def NormalizacionTexto(df):
    df_cleaned = df.copy()
    cols_quali = df_cleaned.select_dtypes(include=['object', 'category']).columns
    
    def limpiar_valor(texto):
        if pd.isna(texto) or not isinstance(texto, str):
            return texto
        texto_sin_acentos = (
            unicodedata.normalize('NFKD', texto)
            .encode('ascii', 'ignore')
            .decode('utf-8', 'ignore')
        )
        return texto_sin_acentos.lower().strip()

    for col in cols_quali:
        df_cleaned[col] = df_cleaned[col].apply(limpiar_valor)
    return df_cleaned

def EliminarDuplicados(df):
    df_cleaned = df.copy()
    antes = len(df_cleaned)
    df_cleaned = df_cleaned.drop_duplicates().reset_index(drop=True)
    despues = len(df_cleaned)
    print(f"   [EliminarDuplicados]: Se eliminaron {antes - despues} filas duplicadas.")
    return df_cleaned

def CastearColumnas(df, lista_tipos):
    df_cleaned = df.copy()
    columnas = df_cleaned.columns
    if lista_tipos is None:
        return df_cleaned
    
    for i, col in enumerate(columnas):
        if i < len(lista_tipos):
            tipo_destino = lista_tipos[i]
            try:
                if tipo_destino == "datetime":
                    df_cleaned[col] = pd.to_datetime(df_cleaned[col], errors='coerce')
                else:
                    df_cleaned[col] = df_cleaned[col].astype(tipo_destino)
            except Exception as e:
                print(f"   [Error Casteo]: {col} -> {e}")
    return df_cleaned
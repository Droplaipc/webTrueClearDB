import pandas as pd

def ImputarNulosNum(df, estrategia='median'):
    df_cleaned = df.copy()
    cols_num = df_cleaned.select_dtypes(include=['number']).columns
    
    for col in cols_num:
        total_nulos = df_cleaned[col].isnull().sum()
        if total_nulos > 0:
            val_sin_nulos = df_cleaned[col].dropna()
            es_discreta = pd.api.types.is_integer_dtype(df_cleaned[col]) or \
                          (val_sin_nulos % 1 == 0).all()
            
            if es_discreta:
                valor_imputacion = df_cleaned[col].median()
                valor_imputacion = int(round(valor_imputacion))
            else:
                valor_imputacion = df_cleaned[col].mean() if estrategia == 'mean' else df_cleaned[col].median()
            
            df_cleaned[col] = df_cleaned[col].fillna(valor_imputacion)
            print(f"   [ImputarNulosNum]: '{col}' -> {total_nulos} filas imputadas.")
    return df_cleaned

def ImputarNulosCondicional(df, mapeo_condicional, estrategia='mean'):
    df_cleaned = df.copy()
    if not mapeo_condicional:
        return df_cleaned

    for col_objetivo, col_guia in mapeo_condicional.items():
        if col_objetivo in df_cleaned.columns and col_guia in df_cleaned.columns:
            if df_cleaned[col_objetivo].isnull().any():
                stat = 'mean' if estrategia == 'mean' else 'median'
                valores_agrupados = df_cleaned.groupby(col_guia)[col_objetivo].transform(stat)
                df_cleaned[col_objetivo] = df_cleaned[col_objetivo].fillna(valores_agrupados)
                print(f"   [ImputacionCondicional]: '{col_objetivo}' limpia segun '{col_guia}'.")
    return df_cleaned
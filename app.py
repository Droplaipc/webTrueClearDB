import streamlit as st
import pandas as pd
from src.clean_manager import CleanManager
import io

# Configuración de página
st.set_page_config(page_title="TrueClearDB - Limpiador Inteligente", layout="wide")

st.title("🧼 TrueClearDB: Pipeline de Limpieza de Datos")
st.markdown("Carga tu archivo CSV y selecciona los métodos de limpieza que deseas aplicar.")

# 1. CARGA DE ARCHIVO
uploaded_file = st.file_uploader("Elige tu archivo CSV", type="csv")

if uploaded_file is not None:
    # Cargar DF inicial
    df_original = pd.read_csv(uploaded_file)
    st.subheader("Vista previa de datos originales")
    st.dataframe(df_original.head(10))

    # --- SIDEBAR DE CONFIGURACIÓN ---
    st.sidebar.header("Configuración del Pipeline")
    
    # Selección de métodos
    metodos_disponibles = [
        "CastearColumnas",
        "NormalizacionTexto",
        "EliminarDuplicados",
        "ImputacionCondicional",
        "ImputarNulosMediana",
        "ImputarNulosMedia"
    ]
    
    pasos_seleccionados = st.sidebar.multiselect(
        "Selecciona los métodos en orden:",
        metodos_disponibles,
        default=["NormalizacionTexto", "EliminarDuplicados"]
    )

    # Configuración dinámica para CastearColumnas
    config_tipos = None
    if "CastearColumnas" in pasos_seleccionados:
        st.sidebar.subheader("⚙️ Configuración de Tipos")
        st.sidebar.info("Ingresa los tipos separados por comas (uno por cada columna)")
        tipos_input = st.sidebar.text_area("Lista de tipos:", "int64, object, object...")
        config_tipos = [t.strip() for t in tipos_input.split(",")]

    # Configuración dinámica para ImputacionCondicional
    config_condicional = None
    if "ImputacionCondicional" in pasos_seleccionados:
        st.sidebar.subheader("⚙️ Configuración Condicional")
        st.sidebar.info("Formato JSON: {'col_a_rellenar': 'col_guia'}")
        cond_input = st.sidebar.text_input("Mapeo (Diccionario):", "{'rating_average': 'genre'}")
        try:
            config_condicional = eval(cond_input) # Convertir string a dict
        except:
            st.sidebar.error("Error en el formato del diccionario.")

    # 2. EJECUCIÓN DEL PIPELINE
    if st.button("🚀 Ejecutar Limpieza"):
        if "CastearColumnas" in pasos_seleccionados and len(config_tipos) != len(df_original.columns):
            st.error(f"La lista de tipos tiene {len(config_tipos)} elementos, pero el archivo tiene {len(df_original.columns)} columnas.")
        else:
            # Instanciar el manager con las configs de la UI
            manager = CleanManager(df_original, config_tipos=config_tipos, config_condicional=config_condicional)
            
            # Capturar logs (puedes redirigir prints o usar un buffer)
            with st.status("Procesando datos...", expanded=True) as status:
                df_final = manager.aplicar_pipeline(pasos_seleccionados)
                status.update(label="¡Limpieza completada!", state="complete", expanded=False)
            
            # 3. MOSTRAR RESULTADOS
            st.subheader("✅ Datos Limpios")
            st.dataframe(df_final.head(10))
            
            # Botón de descarga
            csv_buffer = io.StringIO()
            df_final.to_csv(csv_buffer, index=False)
            st.download_button(
                label="📥 Descargar CSV Limpio",
                data=csv_buffer.getvalue(),
                file_name="datos_limpios.csv",
                mime="text/csv"
            )
else:
    st.info("Esperando archivo CSV para comenzar...")
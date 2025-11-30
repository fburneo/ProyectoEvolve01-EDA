# IMPORTACIÓN DE LIBRERÍA
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pgeocode


# FUNCIONES PARA ANÁLISIS EXPLORATORIO
def resumen_categorica(df, columna, dropna=True, max_categorias=None):
    """
    Genera un resumen de frecuencias para una columna categórica.
    
    Parámetros:
    -----------
    df : pd.DataFrame
        DataFrame que contiene la columna.
    columna : str
        Nombre de la columna categórica a analizar.
    dropna : bool (default=True)
        Si True excluye los NaN, si False los incluye como categoría.
    max_categorias : int, opcional
        Muestra solo las top N categorías más frecuentes.
        
    Retorna:
    --------
    resumen_df : pd.DataFrame
        Tabla con columnas: Valor, Cantidad, Porcentaje
    """

    # Conteos
    counts = df[columna].value_counts(dropna=dropna)
    porcentaje = (counts / counts.sum() * 100).round(2)

    # Crear tabla resumen
    resumen_df = pd.DataFrame({
        'Valor': counts.index,
        'Cantidad': counts.values,
        'Porcentaje (%)': porcentaje.values
    })

    # Limitar a top N si se pide
    if max_categorias is not None:
        resumen_df = resumen_df.head(max_categorias)

    # Mostrar información general
    print(f"\n--- Resumen columna: '{columna}' ---")
    print(f"Categorías únicas: {df[columna].nunique(dropna=dropna)}")
    print(f"Total registros: {len(df)}\n")

    return resumen_df


# FUNCIONES PARA LIMPIEZA, NORMALIZACIÓN Y TRANSFORMACIÓN DE DATOS
_nom_india = pgeocode.Nominatim("IN")   # 'IN' = India


def obtener_ciudad_india_por_cp(codigo_postal: int):
    """
    Dado un código postal (PIN code) de India como entero, devuelve
    información de la ciudad asociada.

    Parámetros
    ----------
    codigo_postal : int
        Código postal de 6 dígitos de India (ej. 560001).

    Retorna
    -------
    dict | None
        Diccionario con información básica:
        {
            "postal_code": str,
            "ciudad": str,
            "estado": str,
            "latitud": float,
            "longitud": float
        }

        Devuelve None si el código no es válido o no se encuentra.
    """
    # Asegurar que es un entero y convertir a string
    try:
        cp_str = f"{int(codigo_postal):06d}"  # zero-pad a 6 dígitos por si acaso
    except (ValueError, TypeError):
        raise ValueError("El código postal debe ser convertible a int.")

    resultado = _nom_india.query_postal_code(cp_str)

    # Cuando el código no existe, pgeocode devuelve todo NaN
    if isinstance(resultado, pd.Series) and resultado.isnull().all():
        return None

    ciudad = resultado.get("place_name")
    estado = resultado.get("state_name")
    lat = resultado.get("latitude")
    lon = resultado.get("longitude")

    if pd.isna(ciudad):
        return None

    return {
        "postal_code": cp_str,
        "ciudad": None if pd.isna(ciudad) else str(ciudad),
        "estado": None if pd.isna(estado) else str(estado),
        "latitud": None if pd.isna(lat) else float(lat),
        "longitud": None if pd.isna(lon) else float(lon),
    }

def obtener_estado_desde_cp(cp):
    if pd.isna(cp):
        return np.nan
    
    try:
        info = obtener_ciudad_india_por_cp(int(cp))
    except Exception:
        return np.nan
    
    if info is None:
        return np.nan
    
    return info.get("estado", np.nan)

# VISUALIZACION DE DATOS POR GRÁFICOS
def analizar_montos(
    amounts,
    currency_symbol="₹",
    unidad="INR",
    titulo_base="Montos de Venta",
    bins=50,
    figsize=(14, 6),
    show_plot=True,
):
    """
    Genera histograma + boxplot y muestra estadísticas descriptivas
    para una serie de montos numéricos.
    
    Parámetros
    ----------
    amounts : array-like, pd.Series, list, etc.
        Colección de valores numéricos.
    currency_symbol : str, opcional
        Símbolo de moneda para mostrar en las etiquetas (por defecto '₹').
    unidad : str, opcional
        Unidad que aparecerá en los ejes (por defecto 'INR').
    titulo_base : str, opcional
        Texto base para los títulos de los gráficos.
    bins : int, opcional
        Número de bins para el histograma.
    figsize : tuple, opcional
        Tamaño de la figura (ancho, alto).
    show_plot : bool, opcional
        Si True, muestra los gráficos. Si False, solo calcula estadísticas.
    
    Retorna
    -------
    stats : dict
        Diccionario con estadísticas descriptivas.
    """

    # Convertir a Series de pandas y limpiar NaNs
    amounts_series = pd.Series(amounts).dropna()

    # Calcular estadísticas
    media = amounts_series.mean()
    mediana = amounts_series.median()
    std = amounts_series.std()
    minimo = amounts_series.min()
    maximo = amounts_series.max()
    q1 = amounts_series.quantile(0.25)
    q3 = amounts_series.quantile(0.75)

    if show_plot:
        plt.figure(figsize=figsize)

        # Histograma
        plt.subplot(1, 2, 1)
        plt.hist(amounts_series, bins=bins, color='skyblue', edgecolor='black', alpha=0.7)
        plt.xlabel(f'Monto ({unidad})', fontsize=12, fontweight='bold')
        plt.ylabel('Frecuencia', fontsize=12, fontweight='bold')
        plt.title(f'Distribución de {titulo_base}', fontsize=14, fontweight='bold')
        plt.grid(axis='y', alpha=0.3)

        # Líneas de media y mediana
        plt.axvline(media, color='red', linestyle='--', linewidth=2,
                    label=f'Media: {currency_symbol}{media:.2f}')
        plt.axvline(mediana, color='green', linestyle='--', linewidth=2,
                    label=f'Mediana: {currency_symbol}{mediana:.2f}')
        plt.legend()

        # Boxplot
        plt.subplot(1, 2, 2)
        plt.boxplot(amounts_series, vert=True)
        plt.ylabel(f'Monto ({unidad})', fontsize=12, fontweight='bold')
        plt.title(f'Boxplot de {titulo_base}', fontsize=14, fontweight='bold')
        plt.grid(axis='y', alpha=0.3)

        plt.tight_layout()
        plt.show()

    # Mostrar estadísticas en consola
    print("\nEstadísticas de Montos:")
    print(f"  Media: {currency_symbol}{media:.2f}")
    print(f"  Mediana: {currency_symbol}{mediana:.2f}")
    print(f"  Desv. Estándar: {currency_symbol}{std:.2f}")
    print(f"  Mínimo: {currency_symbol}{minimo:.2f}")
    print(f"  Máximo: {currency_symbol}{maximo:.2f}")
    print(f"  Q1 (25%): {currency_symbol}{q1:.2f}")
    print(f"  Q3 (75%): {currency_symbol}{q3:.2f}")

    # Devolver estadísticas por si quieres usarlas en el código
    stats = {
        "media": media,
        "mediana": mediana,
        "std": std,
        "min": minimo,
        "max": maximo,
        "q1": q1,
        "q3": q3,
    }

    return stats

def plot_top_categorias(
    df,
    col_categoria="Category",
    n_top=10,
    titulo="Top {n} Categorías de Productos más Vendidas",
    xlabel="Número de Pedidos",
    ylabel="Categoría",
    figsize=(14, 7),
    cmap="viridis",
    mostrar_porcentajes=True,
    show_plot=True,
):
    """
    Genera un gráfico de barras horizontal con el Top N de categorías
    y muestra la distribución en consola.

    Parámetros
    ----------
    df : pd.DataFrame
        DataFrame con los datos.
    col_categoria : str, opcional
        Nombre de la columna donde están las categorías.
    n_top : int, opcional
        Número de categorías a mostrar (Top N).
    titulo : str, opcional
        Título del gráfico. Puede incluir {n} para interpolar n_top.
    xlabel : str, opcional
        Etiqueta del eje X.
    ylabel : str, opcional
        Etiqueta del eje Y.
    figsize : tuple, opcional
        Tamaño de la figura.
    cmap : str, opcional
        Nombre del colormap de matplotlib a usar.
    mostrar_porcentajes : bool, opcional
        Si True, imprime la distribución con porcentajes en consola.
    show_plot : bool, opcional
        Si True, muestra el gráfico.

    Retorna
    -------
    top_df : pd.DataFrame
        DataFrame con categoría, conteo y porcentaje sobre el total del df.
    """

    # Verificar que la columna existe
    if col_categoria not in df.columns:
        print(f"La columna '{col_categoria}' no existe en el DataFrame.")
        return None

    # Top N categorías
    top_categories = df[col_categoria].value_counts().head(n_top)

    if top_categories.empty:
        print("No hay datos para mostrar en la columna de categorías.")
        return None

    total_registros = len(df)

    if show_plot:
        plt.figure(figsize=figsize)

        # Colores
        cmap_obj = plt.cm.get_cmap(cmap)
        colors = cmap_obj(np.linspace(0, 1, len(top_categories)))

        # Gráfico de barras horizontal
        y_pos = np.arange(len(top_categories))
        bars = plt.barh(y_pos, top_categories.values, color=colors, edgecolor='black')

        plt.yticks(y_pos, top_categories.index)
        plt.xlabel(xlabel, fontsize=12, fontweight='bold')
        plt.ylabel(ylabel, fontsize=12, fontweight='bold')
        plt.title(titulo.format(n=n_top), fontsize=14, fontweight='bold', pad=20)
        plt.grid(axis='x', alpha=0.3)

        # Añadir valores en las barras
        for i, (bar, value) in enumerate(zip(bars, top_categories.values)):
            plt.text(value, i, f' {value:,}', va='center', fontweight='bold', fontsize=10)

        plt.tight_layout()
        plt.show()

    # Mostrar porcentajes en consola
    if mostrar_porcentajes:
        print(f"\nDistribución de Top {len(top_categories)} Categorías ({col_categoria}):")
        for i, (cat, count) in enumerate(top_categories.items(), 1):
            pct = (count / total_registros) * 100
            print(f"{i:2d}. {cat:20s} - {count:6,} pedidos ({pct:5.2f}%)")

    # Devolver un DataFrame con los resultados
    top_df = pd.DataFrame({
        "categoria": top_categories.index,
        "conteo": top_categories.values,
    })
    top_df["porcentaje_sobre_df"] = top_df["conteo"] / total_registros * 100

    return top_df


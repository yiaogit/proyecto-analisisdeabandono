import pandas as pd
import numpy as np

# 1. Especificar la ruta del archivo .xls original
file_path = "Abandono_Grado_Univ.xls"

# Usar pd.read_excel para leer el archivo .xls nativo
# header=None indica que no se usará el encabezado original, ya que tiene celdas combinadas muy complejas; lo analizaremos manualmente con código
df_raw = pd.read_excel(file_path, header=None)

# 2. Extraer la información del encabezado: las filas 6, 7 y 8 (índices 6, 7 y 8 respectivamente) corresponden a Sexo, Indicador y Curso académico
# Usar ffill() para rellenar hacia adelante los valores NaN causados por las celdas combinadas
sex_row = pd.Series(df_raw.iloc[6, 1:].values).ffill().values
ind_row = pd.Series(df_raw.iloc[7, 1:].values).ffill().values
year_row = df_raw.iloc[8, 1:].values

# 3. Analizar los datos fila por fila y convertirlos en una estructura unidimensional
records = []
current_uni = "Desconocido" # Inicializar el nombre de la universidad

# Los datos reales comienzan en la fila 9 (índice 9)
for idx in range(9, len(df_raw)):
    row = df_raw.iloc[idx]
    first_col = str(row[0]).strip()
    
    # Saltar las filas de comentarios o filas vacías al final del archivo
    if first_col.startswith("Fuente:") or first_col.startswith("1)") or first_col == "nan" or first_col == "":
        continue
        
    # Determinar si la fila es "Nombre de la universidad" o "Ámbito de estudio"
    if pd.isna(row[1]) or str(row[1]).strip() == "":
        current_uni = first_col
    else:
        # La primera columna es "Ámbito de estudio (Ámbito)"
        ambito = first_col
        
        # Iterar sobre todas las columnas numéricas posteriores en esa fila (108 columnas en total)
        for i in range(108):
            val = str(row[i+1]).strip()
            
            # Filtrar los datos sin valor (puntos, cadenas vacías, etc.)
            if val not in ['.', '', 'nan', '..']:
                records.append({
                    'Universidad': current_uni,
                    'Ámbito': ambito,
                    'Sexo': str(sex_row[i]).strip(),
                    'Indicador': str(ind_row[i]).strip(),
                    'Curso': str(year_row[i]).strip(),
                    'Tasa': val
                })

# 4. Convertir a DataFrame (tabla de datos estructurada estándar)
df_tidy = pd.DataFrame(records)

# 5. Limpieza de datos y conversión de tipos: convertir la tasa de abandono (Tasa) a formato decimal
df_tidy['Tasa'] = pd.to_numeric(df_tidy['Tasa'], errors='coerce') / 100.0

# Eliminar los valores nulos que puedan haberse generado por fallos en la conversión
df_tidy.dropna(subset=['Tasa'], inplace=True)

# 6. Exportar al formato Excel más reciente (.xlsx)
output_filename = 'abandono_limpio_powerbi.xlsx'

# engine='openpyxl' es el motor para generar archivos xlsx modernos
df_tidy.to_excel(output_filename, index=False, engine='openpyxl')

print(f"✅ Limpieza de datos completada. Archivo Excel para PowerBI generado con éxito: {output_filename}")
print(f"Se procesaron un total de {len(df_tidy)} registros válidos.")
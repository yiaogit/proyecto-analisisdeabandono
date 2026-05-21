import pandas as pd
import numpy as np

# 1. Leer los datos que ya has limpiado previamente
# Nota: Reemplaza este nombre de archivo por el nombre real de tu archivo local (si lo guardaste como .xlsx, usa pd.read_excel)
file_path = "abandono_limpio_powerbi.xlsx" 
df = pd.read_excel(file_path) 

# 2. Crear un diccionario de clasificación de universidades (incluye las dimensiones: CCAA, Pública/Privada, Presencial/No Presencial)
uni_metadata = {
    # ------ Universidades Públicas Presenciales ------
    'A Coruña': {'CCAA': 'Galicia', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Alcalá': {'CCAA': 'Madrid', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Alicante': {'CCAA': 'Comunidad Valenciana', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Almería': {'CCAA': 'Andalucía', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Autónoma de Barcelona': {'CCAA': 'Cataluña', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Autónoma de Madrid': {'CCAA': 'Madrid', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Barcelona': {'CCAA': 'Cataluña', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Burgos': {'CCAA': 'Castilla y León', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Cádiz': {'CCAA': 'Andalucía', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Cantabria': {'CCAA': 'Cantabria', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Carlos III de Madrid': {'CCAA': 'Madrid', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Castilla-La Mancha': {'CCAA': 'Castilla-La Mancha', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Complutense de Madrid': {'CCAA': 'Madrid', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Córdoba': {'CCAA': 'Andalucía', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Extremadura': {'CCAA': 'Extremadura', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Girona': {'CCAA': 'Cataluña', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Granada': {'CCAA': 'Andalucía', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Huelva': {'CCAA': 'Andalucía', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Illes Balears (Les)': {'CCAA': 'Islas Baleares', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Jaén': {'CCAA': 'Andalucía', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Jaume I de Castellón': {'CCAA': 'Comunidad Valenciana', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'La Laguna': {'CCAA': 'Canarias', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'La Rioja': {'CCAA': 'La Rioja', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Las Palmas de Gran Canaria': {'CCAA': 'Canarias', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'León': {'CCAA': 'Castilla y León', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Lleida': {'CCAA': 'Cataluña', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Málaga': {'CCAA': 'Andalucía', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Miguel Hernández de Elche': {'CCAA': 'Comunidad Valenciana', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Murcia': {'CCAA': 'Región de Murcia', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Oviedo': {'CCAA': 'Asturias', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Pablo de Olavide': {'CCAA': 'Andalucía', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'País Vasco/Euskal Herriko Unibertsitatea': {'CCAA': 'País Vasco', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Politécnica de Cartagena': {'CCAA': 'Región de Murcia', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Politécnica de Catalunya': {'CCAA': 'Cataluña', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Politécnica de Madrid': {'CCAA': 'Madrid', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Politècnica de València': {'CCAA': 'Comunidad Valenciana', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Pompeu Fabra': {'CCAA': 'Cataluña', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Pública de Navarra': {'CCAA': 'Navarra', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Rey Juan Carlos': {'CCAA': 'Madrid', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Rovira i Virgili': {'CCAA': 'Cataluña', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Salamanca': {'CCAA': 'Castilla y León', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Santiago de Compostela': {'CCAA': 'Galicia', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Sevilla': {'CCAA': 'Andalucía', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'València (Estudi General)': {'CCAA': 'Comunidad Valenciana', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Valladolid': {'CCAA': 'Castilla y León', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Vigo': {'CCAA': 'Galicia', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    'Zaragoza': {'CCAA': 'Aragón', 'Tipo': 'Pública', 'Modalidad': 'Presencial'},
    
    # ------ Universidades Públicas No Presenciales (A distancia) ------
    'Nacional de Educación a Distancia': {'CCAA': 'Nacional', 'Tipo': 'Pública', 'Modalidad': 'No Presencial'},
    
    # ------ Universidades Privadas Presenciales ------
    'Abat Oliba CEU': {'CCAA': 'Cataluña', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Alfonso X El Sabio': {'CCAA': 'Madrid', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Antonio de Nebrija': {'CCAA': 'Madrid', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Atlántico Medio': {'CCAA': 'Canarias', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Camilo José Cela': {'CCAA': 'Madrid', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Cardenal Herrera-CEU': {'CCAA': 'Comunidad Valenciana', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Católica de Valencia San Vicente Mártir': {'CCAA': 'Comunidad Valenciana', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Católica San Antonio': {'CCAA': 'Región de Murcia', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Católica Santa Teresa de Jesús de Ávila': {'CCAA': 'Castilla y León', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Deusto': {'CCAA': 'País Vasco', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Europea de Canarias': {'CCAA': 'Canarias', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Europea del Atlántico': {'CCAA': 'Cantabria', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Europea de Madrid': {'CCAA': 'Madrid', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Europea de Valencia': {'CCAA': 'Comunidad Valenciana', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Europea Miguel de Cervantes': {'CCAA': 'Castilla y León', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Fernando Pessoa-Canarias (UFP-C)': {'CCAA': 'Canarias', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Francisco de Vitoria': {'CCAA': 'Madrid', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'IE Universidad': {'CCAA': 'Castilla y León', 'Tipo': 'Privada', 'Modalidad': 'Presencial'}, # Los campus están en Segovia y Madrid, pero está registrada en Castilla y León
    'Internacional de Catalunya': {'CCAA': 'Cataluña', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Loyola Andalucía': {'CCAA': 'Andalucía', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Mondragón Unibertsitatea': {'CCAA': 'País Vasco', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Navarra': {'CCAA': 'Navarra', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Pontificia Comillas': {'CCAA': 'Madrid', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Pontificia de Salamanca': {'CCAA': 'Castilla y León', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Ramón Llull': {'CCAA': 'Cataluña', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'San Jorge': {'CCAA': 'Aragón', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'San Pablo-CEU': {'CCAA': 'Madrid', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    'Vic-Central de Catalunya': {'CCAA': 'Cataluña', 'Tipo': 'Privada', 'Modalidad': 'Presencial'},
    
    # ------ Universidades Privadas No Presenciales (A distancia) ------
    'A Distancia de Madrid': {'CCAA': 'Madrid', 'Tipo': 'Privada', 'Modalidad': 'No Presencial'},
    'Internacional de La Rioja': {'CCAA': 'La Rioja', 'Tipo': 'Privada', 'Modalidad': 'No Presencial'},
    'Internacional Isabel I de Castilla': {'CCAA': 'Castilla y León', 'Tipo': 'Privada', 'Modalidad': 'No Presencial'},
    'Internacional Valenciana': {'CCAA': 'Comunidad Valenciana', 'Tipo': 'Privada', 'Modalidad': 'No Presencial'},
    'Oberta de Catalunya': {'CCAA': 'Cataluña', 'Tipo': 'Privada', 'Modalidad': 'No Presencial'}
}

# 3. Aplicar el mapeo a las tres nuevas columnas añadidas al DataFrame
# Usar la función map para coincidir con el diccionario. Si no hay coincidencia (es decir, las filas de resumen de datos), se rellena con "Agrupación / No Aplica"
df['Comunidad Autónoma (CCAA)'] = df['Universidad'].map(lambda x: uni_metadata.get(x, {}).get('CCAA', 'Agrupación / No Aplica'))
df['Tipo (Pública/Privada)'] = df['Universidad'].map(lambda x: uni_metadata.get(x, {}).get('Tipo', 'Agrupación / No Aplica'))
df['Modalidad (Presencial/No Presencial)'] = df['Universidad'].map(lambda x: uni_metadata.get(x, {}).get('Modalidad', 'Agrupación / No Aplica'))

# 4. Exportar como el Excel enriquecido final
output_filename = 'abandono_limpio_enriquecido.xlsx'
df.to_excel(output_filename, index=False, engine='openpyxl')

print(f"✅ Enriquecimiento de datos completado, ¡se ha generado {output_filename}!")
print("¡Ahora puedes usar el campo 'Comunidad Autónoma (CCAA)' para dibujar el mapa de España en PowerBI!")
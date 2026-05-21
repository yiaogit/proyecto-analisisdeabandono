# Análisis de Abandono Universitario en España

## Descripción del Proyecto
Este proyecto analiza en profundidad las tasas de abandono en las universidades españolas. Mediante un proceso de ingeniería de datos (ETL) automatizado con Python, se extraen, limpian y enriquecen los datos brutos proporcionados por fuentes oficiales. El objetivo final es consolidar esta información para su análisis visual e interactivo en plataformas de Business Intelligence, permitiendo identificar patrones sociodemográficos y académicos clave en la deserción universitaria.

**Contexto Académico:** Este proyecto ha sido desarrollado como caso práctico integral para la asignatura de **Sistemas de Información / Análisis de Datos** del Grado en Ciencia de Datos de la Universidad Europea de Valencia (UEV).

**Autores:** Yiao Tang, Juan Marques, Alba Blasco, Judith Morales, Silvia Garbayo (Grupo 4).

## 🚀 Acceso Directo al Dashboard Interactivo (Looker Studio)

El resultado principal y entregable visual de este proyecto se encuentra desplegado y disponible públicamente. Puedes explorar el cuadro de mando interactivo, aplicar filtros por curso académico, género, comunidad autónoma o tipo de institución a través del siguiente enlace:

🔗 **[Ver Informe Activo en Looker Studio](https://datastudio.google.com/s/pNVUK794UDQ)**

---

## Fuente de Datos Oficial
Los datos analizados provienen del **SIIU** (Sistema Integrado de Información Universitaria), perteneciente a la Secretaría General de Universidades del Gobierno de España.

* **Institución:** Ministerio de Ciencia, Innovación y Universidades.
* **Dataset:** Tasas de abandono del estudio (cohortes de nuevo ingreso en el estudio) por ámbito de estudio y sexo.
* **Portal web y descarga de datos:** 🔗 [Estadística de rendimiento académico (SIIU)](https://www.ciencia.gob.es/Ministerio/Estadisticas/SIIU/Rendimiento.html)

## Arquitectura del Pipeline de Datos

A continuación se muestra el flujo de procesamiento de los datos, desde el archivo original hasta su visualización final en la plataforma de BI:

```mermaid
graph TD
    A[Datos Brutos <br> Abandono_Grado_Univ.xls] -->|Limpieza y Transformación| B(organizador.py)
    B --> C[Datos Intermedios <br> abandono_limpio_powerbi.xlsx]
    C -->|Enriquecimiento CCAA, Tipo y Modalidad| D(anadir.py)
    D --> E[Datos Finales Enriquecidos <br> Excel]
    E -->|Importación| F[Looker Studio]
    F -->|Visualización y Análisis| G[Reportes y Dashboards]
```

## 🧠 Explicación Técnica de los Scripts ETL

El tratamiento de los datos oficiales, que suelen tener formatos orientados a la lectura humana (con celdas combinadas y cabeceras anidadas), requirió el desarrollo de dos scripts especializados en Python utilizando la librería `pandas`:

### 1. `organizador.py` (Aplanamiento y Limpieza Base)
* **El Problema:** El archivo `.xls` del ministerio presenta una estructura de "tabla ancha" (Wide Data) con tres niveles de cabeceras combinadas (Sexo, Indicador, Curso) y contiene notas al pie que rompen la lectura estándar.
* **La Solución:**
  * Se lee el archivo ignorando las cabeceras nativas (`header=None`).
  * Se utiliza la función `.ffill()` (Forward Fill) de Pandas para propagar correctamente los valores de las celdas combinadas en las filas de metadatos.
  * Mediante un recorrido iterativo (unpivot manual), se transforma la matriz de 108 columnas en un formato tabular unidimensional (Tidy Data / Long format).
  * **Casteo de tipos:** Se filtran los valores nulos o caracteres estadísticos (ej. `.`, `..`, `nan`) y se transforman las tasas porcentuales expresadas en texto a formato decimal numérico puro (`/ 100.0`), preparándolas para herramientas de BI.

### 2. `anadir.py` (Enriquecimiento e Inyección de Metadatos)
* **El Problema:** El dataset limpio contiene el nombre de las universidades, pero carece de categorización institucional y geográfica, limitando la capacidad de análisis.
* **La Solución:**
  * Se construye un diccionario de datos (Hash Map) en Python que actúa como una tabla de dimensiones, conteniendo la metadata de las 88 universidades españolas.
  * Se utiliza la función `.map()` con expresiones `lambda` para cruzar dinámicamente el nombre de cada universidad e inyectar tres nuevas dimensiones categóricas: `Comunidad Autónoma (CCAA)`, `Tipo (Pública / Privada)`, y `Modalidad (Presencial / No Presencial)`.
  * Se asigna un valor por defecto ("Agrupación / No Aplica") para las filas que corresponden a totales nacionales.

## 📊 Análisis Profundo y Resultados Clave (Insights del Dashboard)

A partir de la explotación visual de los datos en Looker Studio, hemos extraído métricas y patrones críticos que definen el panorama del abandono universitario en España (Tasa Media Global: **14.59%**).

### 1. El Impacto de la Modalidad: Presencial vs. No Presencial
Los datos demuestran de forma contundente que la educación a distancia sufre el mayor índice de deserción.
* **Top 3 Universidades con mayor abandono:** El ranking está liderado exclusivamente por instituciones a distancia:
  1. **Universidad Nacional de Educación a Distancia (UNED):** 35.72%
  2. **Universitat Oberta de Catalunya (UOC):** 28.78%
  3. **Universidad a Distancia de Madrid (UDIMA):** 27.47%
* En la distribución general, la modalidad No Presencial representa un **66.5%** frente al **33.5%** de la modalidad Presencial en las métricas de riesgo.

### 2. Top 5 Ámbitos de Estudio con Mayor Abandono (Foco en Primer Año)
Al analizar el comportamiento durante el primer año (el periodo más crítico), destacan tanto disciplinas STEM (por su dificultad técnica) como áreas de letras (posible desajuste de expectativas vocacionales):
1. **Humanidades:** 41.82%
2. **Informática:** 40.53%
3. **Matemáticas y Estadística:** 39.98%
4. **Agricultura, ganadería y pesca:** 37.91%

### 3. Disparidad Geográfica (Comunidades Autónomas)
Excluyendo las universidades de ámbito nacional (a distancia), se observan claras diferencias en las tasas de abandono entre las distintas Comunidades Autónomas, lo que indica posibles desigualdades territoriales que podrían deberse al apoyo al estudiante de nuevo ingreso. Las regiones presenciales con mayor abandono son:
* **Islas Baleares:** 19.47%
* **La Rioja:** 17.43%
* **Canarias:** 17.37%
* **Asturias:** 16.23%

### 4. Brecha de Género y Temporalidad
* **Factor Temporal:** El abandono alcanza su pico máximo durante el **primer año de grado**. Si el alumno logra superar este "filtro", la probabilidad de deserción disminuye drásticamente en el segundo y tercer año.
* **Brecha de Género:** En la evolución temporal y en la práctica totalidad de las disciplinas analizadas, los **hombres** presentan tasas de abandono sistemáticamente superiores a las de las mujeres.

## 📋 Requisitos del Sistema y Librerías

Para ejecutar los scripts de limpieza y transformación de datos, es necesario contar con un entorno de Python y las siguientes librerías instaladas:

* Python 3.8 o superior
* `pandas` (para la manipulación y análisis de datos)
* `numpy` (para operaciones numéricas)
* `openpyxl` (para la exportación a formato moderno de Excel)
* `xlrd` (para la lectura de archivos Excel antiguos `.xls`)

Puedes instalar todas las dependencias ejecutando:
```bash
pip install pandas numpy openpyxl xlrd
```

## 🚀 Instrucciones de Ejecución

Si deseas replicar el proceso ETL en tu máquina local, sigue estos pasos desde la raíz del proyecto:

1. **Paso 1: Limpieza y Aplanamiento**
   Ejecuta el primer script para transformar la matriz bruta en una tabla unidimensional limpia:
   ```bash
   python scripts/organizador.py
   ```
   *Esto generará el archivo `abandono_limpio_powerbi.xlsx` en la carpeta `data/processed/`.*

2. **Paso 2: Enriquecimiento de Datos**
   Ejecuta el segundo script para inyectar las variables geográficas y el tipo de institución:
   ```bash
   python scripts/anadir.py
   ```
   *Esto generará el archivo final `abandono_final_enriquecido.xlsx` en la carpeta `data/processed/`.*

## 🗂️ Estructura del Repositorio

```text
├── data/
│   ├── raw/
│   │   └── Abandono_Grado_Univ.xls          # Datos originales (Ministerio)
│   ├── processed/
│   │   ├── abandono_limpio_powerbi.xlsx     # Datos intermedios limpios
│   │   └── abandono_final_enriquecido.xlsx  # Dataset final listo para BI
├── scripts/
│   ├── organizador.py                       # Script ETL: Extracción y limpieza base
│   └── anadir.py                            # Script ETL: Mapeo de metadatos (CCAA, Tipo)
├── reports/
│   └── Proyecto_final.pdf                   # Informe final y gráficas de resultados
└── README.md                                # Documentación principal del repositorio
```

# Radar de Negocios Locales — EDA con datos oficiales del INEGI

> Proyecto 3 del Roadmap 2026 (EDA Dataset Público INEGI / PROFECO).
> Análisis exploratorio del mercado de negocios locales en Tlaxcala y estados vecinos usando el DENUE y la población por municipio del Censo.

---

## Información del proyecto

| Campo | Detalle |
|-------|---------|
| Categoría | Python / Análisis de datos |
| Dificultad | ⭐⭐ |
| Tiempo estimado | 2 semanas |
| Stack | Python · Pandas · Matplotlib · GeoPandas · Folium · Jupyter · Parquet (pyarrow) · Git / GitHub Pages |
| Entregables | Notebook limpio, mapa interactivo publicado en GitHub Pages, README con la historia, scripts de descarga y limpieza |

---

## Pregunta central

**¿Dónde hay más negocios locales pequeños, de qué tipo son y qué tan grande es el mercado de clientes alrededor?**

Es la misma pregunta que se hace alguien que vende software a negocios locales (tarjeta de lealtad, punto de venta, citas). El análisis sirve como portafolio y como estudio real de mercado.

Preguntas secundarias:

1. ¿Cuántas barberías, cafeterías, restaurantes y tiendas de abarrotes hay por municipio?
2. ¿Qué proporción son micronegocios? (definir el corte: 0 a 5 personas, o 0 a 10 según la estratificación oficial)
3. ¿Qué municipios tienen más negocios por cada 1,000 habitantes?
4. ¿Cómo se compara Tlaxcala con Puebla, Hidalgo y CDMX?

---

## Fuentes de datos

| Fuente | Qué aporta | Cómo se obtiene |
|--------|-----------|-----------------|
| DENUE | Directorio de establecimientos: nombre, actividad (SCIAN), tamaño, ubicación, coordenadas | Descarga masiva del INEGI (CSV por entidad) |
| Censo / Conteo de población | Habitantes por municipio para calcular tasas | Banco de Indicadores o API (requiere token gratuito) |
| Marco geoestadístico | Polígonos de municipios para el mapa | Descarga del INEGI |

La información puede ser descargada / actualizada desde aquí -> https://www.inegi.org.mx/app/descarga/?ti=6

**Importante:** verifica los nombres exactos de columnas en el diccionario de datos de cada descarga antes de codificar. Los nombres cambian entre versiones, sobre todo entre ediciones del DENUE y del Censo.

---

## Estructura del repositorio

```
radar-negocios-locales/
├── data/
│   ├── raw/                 # Descargas originales, sin tocar (en .gitignore si pesan)
│   ├── interim/             # Datos limpios intermedios
│   └── processed/           # Tablas finales para gráficas (en Parquet, conserva los tipos)
├── notebooks/
│   └── estudio_mercado.ipynb  # Análisis, gráficas y mapa
├── scripts/
│   ├── limpieza.py          # Lee y limpia el DENUE de todos los estados
│   ├── analisis.py          # Filtra los giros de interés
│   └── procesamiento.py     # Clasifica los negocios por tamaño
├── outputs/
│   └── figuras/             # Gráficas del README
├── docs/
│   └── index.html           # Mapa interactivo (GitHub Pages)
├── README.md                # La historia, con hallazgos y gráficas
└── requirements.txt
```

---

## Plan de trabajo

### Semana 1 — Datos y limpieza

- [*] Descargar DENUE de Tlaxcala y CDMX (Puebla e Hidalgo quedan para una siguiente versión)
- [*] Revisar tamaño, columnas, nulos y duplicados
- [*] Filtrar por giros con el catálogo SCIAN (peluquerías y salones de belleza, cafeterías, restaurantes, abarrotes y misceláneas, papelerías, etc.). Verifica cada código contra el catálogo SCIAN vigente
- [*] Normalizar el estrato de personal ocupado a categorías ordenadas
- [*] Definir el criterio de tamaño (micro / pequeño / mediano / grande) con una fuente oficial
- [*] Validar coordenadas (descartar fuera de rango) y municipios
- [*] Descargar población por municipio (Censo 2020, ITER)
- [ ] Descargar polígonos de municipios (Marco geoestadístico), para la coropleta
- [*] Guardar versión limpia en `data/processed` en formato Parquet

### Semana 2 — Análisis, mapa e historia

- [*] Conteo por giro y municipio, y tasa por 1,000 habitantes
- [*] Distribución por tamaño de negocio (gráficas con Matplotlib)
- [*] Comparativo entre estados
- [*] Presencia digital (teléfono, correo, sitio web) por giro
- [*] Mapa interactivo con Folium: puntos agrupados por giro
- [ ] Coropleta por densidad (requiere los polígonos de municipios y GeoPandas)
- [*] README con 4 o 5 hallazgos claros y una gráfica por hallazgo
- [*] Publicar en GitHub y subir el mapa a GitHub Pages
- [ ] Enlazar el repositorio y el mapa desde plicdreft.com

---

## Cómo contar la historia en el README

Estructura sugerida:

1. **Contexto:** por qué importa el negocio local en México
2. **Datos:** de dónde salen, con enlaces oficiales
3. **Hallazgos:** de 4 a 5, cada uno con su gráfica y una frase de interpretación
4. **Mapa:** captura y enlace al mapa en GitHub Pages
5. **Limitaciones:** lo que el análisis no puede decir
6. **Conclusión:** una recomendación accionable, por ejemplo qué municipios tienen mayor concentración de micronegocios

---

## Limitaciones que debes declarar (suman credibilidad)

- El DENUE es un directorio con fecha de corte. Puede omitir negocios informales o ambulantes y contener negocios que ya cerraron.
- Estrato de personal ocupado es un rango, no un número exacto.
- Densidad de negocios no equivale a demanda ni a oportunidad de venta por sí sola.

---

## Habilidades que demuestra

- Descarga y limpieza de datos oficiales a escala (cientos de miles de filas)
- Manejo de datos geoespaciales
- Visualización con mapa interactivo
- Contexto mexicano y comunicación de hallazgos, no solo código

---

## Extensión opcional

Solo después de terminar el EDA:

- **Contexto ENIGH 2024:** cuánto gastan los hogares de la entidad en alimentos fuera del hogar y cuidado personal. Es muestral: las cifras por entidad tienen error de muestreo y no se presentan como exactas.
- **Dashboard:** convertir el mapa en un mini dashboard (Streamlit o página estática) con filtro por giro y municipio.
- **Gráficas interactivas:** pasar las gráficas a Plotly si el dashboard lo necesita.

---

**Estado:** publicado (versión 1: CDMX y Tlaxcala)
**Responsable:** José Francisco Pérez Romero (Cisco)

# Radar de negocios locales: Ciudad de México y Tlaxcala

Estudio de mercado de negocios locales hecho con datos oficiales del INEGI. Responde dónde hay más negocios pequeños, de qué tipo son y qué tan grande es el mercado a su alrededor.

**[Ver el mapa interactivo](https://franciscoperezromero.github.io/EDA_Inegi/)** · [Notebook con el análisis](notebooks/estudio_mercado.ipynb)

## Contexto

Quien vende software a negocios locales (punto de venta, agenda de citas, tarjetas de lealtad) necesita saber dónde están sus clientes potenciales, qué tan pequeños son y qué tan digitalizados están. Este análisis responde esas preguntas para 10 giros comunes en la Ciudad de México y en Tlaxcala, con **145,248 negocios**.

Giros analizados: abarrotes y misceláneas, estéticas y peluquerías, papelerías, tiendas de ropa, cafeterías y neverías, consultorios dentales, comida para llevar, bebidas y hielo, panaderías y zapaterías.

## Datos

| Fuente | Qué aporta |
|---|---|
| [DENUE](https://www.inegi.org.mx/app/descarga/?ti=6), INEGI | Directorio de establecimientos: giro, personal ocupado, ubicación y datos de contacto |
| [Censo de Población y Vivienda 2020, ITER](https://www.inegi.org.mx/programas/ccpv/2020/), INEGI | Población por municipio, para calcular negocios por cada 1,000 habitantes |

## Hallazgos

### 1. Tlaxcala tiene 73% más negocios por habitante que la CDMX

Tlaxcala tiene **21.8 negocios por cada 1,000 habitantes**, contra **12.6** en la Ciudad de México. La mayor diferencia está en las tiendas de abarrotes: 10.1 contra 4.2 por cada 1,000 habitantes. La CDMX solo queda por encima en cafeterías y consultorios dentales.

![Negocios por cada 1,000 habitantes, por giro](outputs/figuras/01_densidad_por_giro.png)

### 2. El 98.6% son micronegocios

Casi todos los negocios tienen **10 personas o menos**, y la gran mayoría tiene **5 o menos**: el 95.1% en la CDMX y el 98.3% en Tlaxcala. El cliente típico es un negocio familiar, no una cadena.

![Distribución por personal ocupado](outputs/figuras/02_tamano.png)

### 3. Los negocios se concentran en pocos municipios, y algunos pueblos se especializan

- **En volumen**, Iztapalapa es el mercado más grande: tiene **24,255 negocios**, 1.7 veces más que la segunda alcaldía (Gustavo A. Madero, con 13,990).
- **En densidad**, Cuauhtémoc encabeza la CDMX con 23.8 negocios por cada 1,000 habitantes. Es una alcaldía céntrica: probablemente atiende a mucha gente que llega a trabajar o a comprar, no solo a sus residentes.
- **San Juan Huactzinco** (Tlaxcala) tiene **85.2 negocios por cada 1,000 habitantes**, casi tres veces más que el siguiente municipio. Ahí se registran **519 panaderías** para 7,688 habitantes: es un pueblo panadero.

![Municipios con más negocios por habitante](outputs/figuras/03_municipios.png)

### 4. Solo el 3.5% tiene sitio web y el 57.7% no registra ningún medio de contacto

El 36.5% registra teléfono, el 10.6% correo y apenas el 3.5% sitio web. El **57.7% no registra ninguno de los tres**. Los consultorios dentales y las estéticas son los que más registran teléfono (56% y 49%). Las tiendas de abarrotes son las menos digitales: el 0.2% tiene sitio web. En Tlaxcala, la presencia en línea es todavía menor: el 0.5% tiene sitio web, contra el 4.2% en la CDMX.

![Presencia digital por giro](outputs/figuras/04_presencia_digital.png)

## Mapa

El [mapa interactivo](https://franciscoperezromero.github.io/EDA_Inegi/) muestra cada negocio, agrupado en círculos que se separan al acercarse. Cada giro es una capa que se puede prender o apagar.

## Limitaciones

- **El DENUE es un directorio con fecha de corte.** Puede omitir negocios informales o ambulantes y contener negocios que ya cerraron.
- **El personal ocupado es un rango**, no un número exacto. El tamaño se clasificó solo por personal ocupado, porque el DENUE no trae ventas.
- **La población es del Censo 2020**, y los negocios son de una edición más reciente del DENUE.
- **No registrar un teléfono, correo o sitio web no significa que el negocio no lo tenga**, solo que no lo dio al INEGI.
- **Densidad no es demanda.** Muchos negocios por habitante también puede significar más competencia.

## Conclusión

El mercado está formado casi por completo por micronegocios con poca presencia digital. Para alguien que vende software a negocios locales:

- **Iztapalapa y Gustavo A. Madero** concentran el mayor número de clientes potenciales en la CDMX.
- **Estéticas y consultorios dentales** son el mejor punto de entrada: son de los giros más numerosos, ya usan el teléfono para atender clientes y una agenda de citas resuelve un problema directo.
- **Tlaxcala** tiene más negocios por habitante y casi ninguno tiene presencia en línea. Es una oportunidad, pero requiere una oferta más simple y barata.

## Cómo reproducirlo

1. Instala las dependencias: `pip install -r requirements.txt`
2. Descarga del INEGI y guarda en `data/raw/`:
   - DENUE de la CDMX (09) y de Tlaxcala (29) en CSV. Pon los CSV en `data/raw/csv/`.
   - ITER del Censo 2020 de los mismos estados. Descomprímelos en `data/raw/censo/`.
3. Corre en orden los scripts de `scripts/`:
   1. `limpieza.py`: lee todos los estados con la codificación correcta, conserva las claves como texto, quita espacios y descarta coordenadas fuera de México.
   2. `analisis.py`: filtra los 10 giros.
   3. `procesamiento.py`: clasifica cada negocio por tamaño.
4. Ejecuta `notebooks/estudio_mercado.ipynb`. Genera las gráficas en `outputs/figuras/` y el mapa en `docs/index.html`.

**Stack:** Python · Pandas · Matplotlib · Folium · Jupyter · Parquet (pyarrow) · GitHub Pages

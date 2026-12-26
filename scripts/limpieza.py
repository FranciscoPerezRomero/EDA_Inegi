import pandas as pd
from pathlib import Path
#* El archivo del DENUE viene en Latin-1 (ISO-8859-1), no en UTF-8.
#* Los códigos se leen como texto para conservar los ceros a la izquierda.
#* Se limpian todos los estados que haya en data/raw/csv y se juntan en un solo archivo.
#* La columna ENTIDAD indica de qué estado es cada registro.
raw_path = Path('/home/plicdfresa/Projects/EDA_Inegi/data/raw/csv')
estados = []
for file_path in sorted(raw_path.glob('denue_inegi_*_.csv')):
    print('Leyendo', file_path.name)
    estados.append(pd.read_csv(
        file_path,
        encoding='latin-1',
        low_memory=False,
        dtype={
            'CODIGO_ACT': str,
            'COD_POSTAL': str,
            'CVE_ENT': str,
            'CVE_MUN': str,
            'CVE_LOC': str,
            'CVE_MZA': str,
            'TELEFONO': str,
        },
    ))
dataFrame = pd.concat(estados, ignore_index=True)
#*Limpieza de espacios extras
string_columns = dataFrame.select_dtypes(include=['str'])
dataFrame[string_columns.columns] = string_columns.apply(lambda x : x.str.strip())
#*Limpieza de coordenadas erroneas
mask_latitude = dataFrame['LATITUD'].between(14.5,32.8)
mask_longitude = dataFrame['LONGITUD'].between(-118.5,-86.7)
dataFrame = dataFrame[mask_latitude & mask_longitude]
#*TELEFONO se queda como texto: los negocios sin teléfono quedan como NaN (se cuentan con isna())
#*Guardamos el dataFrame tratado en Parquet para conservar los tipos
dataFrame.to_parquet('/home/plicdfresa/Projects/EDA_Inegi/data/interim/denue_limpio.parquet',engine='pyarrow',index=False)

import pandas as pd
dataFrame = pd.read_parquet('/home/plicdfresa/Projects/EDA_Inegi/data/processed/targets.parquet')
#*Tipos de negocio
tipo_negocios = {'0 a 5 personas':'Micro','6 a 10 personas':'Micro','11 a 30 personas':'Pequeña','31 a 50 personas':'Pequeña','51 a 100 personas':'Mediana','101 a 250 personas':'Mediana','251 y más personas':'Grande'}
#*Asignación de tipo de negocio
dataFrame['TIPO_ESTAB'] = dataFrame['PER_OCU'].map(tipo_negocios)
#*Se guardan los datos en un parquet
dataFrame.to_parquet('/home/plicdfresa/Projects/EDA_Inegi/data/processed/dataFrame.parquet',engine='pyarrow',index=False)
import pandas as pd
name_targets = ['Comercio al por menor en tiendas de abarrotes, ultramarinos y misceláneas',
                'Salones y clínicas de belleza y peluquerías',
                'Comercio al por menor de artículos de papelería',
                'Comercio al por menor de ropa, excepto de bebé y lencería',
                'Cafeterías, fuentes de sodas, neverías, refresquerías y similares',
                'Consultorios dentales del sector privado',
                'Restaurantes con servicio de preparación de pizzas, hamburguesas, hot dogs y pollos rostizados para llevar',
                'Comercio al por menor de bebidas no alcohólicas y hielo',
                'Panificación tradicional',
                'Comercio al por menor de calzado'
                ]
dataFrame = pd.read_parquet('/home/plicdfresa/Projects/EDA_Inegi/data/interim/denue_limpio.parquet')
dataFrame.info()
info_targets = dataFrame.loc[dataFrame['NOMBRE_ACT'].isin(name_targets),('ID','NOM_ESTAB','CVE_ENT','CVE_MUN','NOMBRE_ACT','PER_OCU','ENTIDAD','MUNICIPIO','LOCALIDAD','TELEFONO','LATITUD','LONGITUD')]
info_targets.to_parquet('/home/plicdfresa/Projects/EDA_Inegi/data/processed/targets.parquet',engine='pyarrow',index=False)
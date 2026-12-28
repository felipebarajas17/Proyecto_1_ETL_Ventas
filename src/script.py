import pandas as pd
pd.set_option('display.max_columns', None)  # Muestra TODAS las columnas
##1 Primer paso: extraer el archivo .csv  
def Extraer(archivo):
    df = pd.read_csv(archivo)
    return df


tabla = Extraer(r"data\raw\ventas_sucias.csv")
##2 Segundo paso:Transformar la tabla
def Transformar(df):
    df = df.copy()
    df = df.dropna(how='all')
    df = df.drop_duplicates()
    df.columns = df.columns.str.upper()
##AQUI EMPEZAMOS A ARREGLAR LOS DATOS POR COLUMNAS, EN ESTE CASO LA DE PRECIO_UNITARIO JUNTO CON CANTIDAD
    df["PRECIO_UNITARIO"] = (df["PRECIO_UNITARIO"]
                             .str.replace("$","",regex = False)
                             .str.replace("COP","",regex = False)
                             .str.strip()
                             .str.replace(r"\.00","",regex=False)
                             .str.replace(".","",regex = False)
                             .str.replace(",","",regex = False)
                             
    )    
    df["PRECIO_UNITARIO"] = pd.to_numeric(df["PRECIO_UNITARIO"], errors="coerce")
    df["CANTIDAD"] = pd.to_numeric(df["CANTIDAD"], errors="coerce")
    
    df= df[
        (df["PRECIO_UNITARIO"] > 0 ) &
        (df["CANTIDAD"] > 0 ) &
        (df["CANTIDAD"] < 1000 )
        ]
## AQUI EMPEZAMOS A ARREGLER OTRA COLUMNA, AHORA VAMOS CON FECHA, VAMOS A NORMAILIZAR Y VALIDAR
    df["FECHA"] = pd.to_datetime(df["FECHA"],format="mixed",errors="coerce")
    df = df[df["FECHA"] <= pd.Timestamp.today()]
## TRANSFORMACERMOS LAS COLUMNAS DE CANTIDAD, ID VENTA Y TOTAL VENTA A TIPO INT 
    df["CANTIDAD"] = df["CANTIDAD"].astype(int)
    df["ID_VENTA"] = df["ID_VENTA"].astype(int)
## CREAMOS UNA COLUMNA CALCULADA 
    df["TOTAL_VENTA"] = df["CANTIDAD"] * df["PRECIO_UNITARIO"]
## CONVERTITR LA COLUMNA DE CIUDAD EN MAYUSCULA
    df["CIUDAD"] = df["CIUDAD"].str.upper()



    return df

tabla_limpia = Transformar(tabla)

def cargar(df, ruta_salida):
    df.to_csv(ruta_salida, index= False)
    print(f"archivo guradado en ruta de salida:{ruta_salida}")

cargar(tabla_limpia, r"data\processed\RESULTADO_PROYECTO1.csv")

##print(tabla.head(10))

##print(tabla_limpia.head(10))
##print("quedaron:", len(tabla_limpia))
##print(tabla_limpia.dtypes)
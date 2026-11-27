import json  #    para crear archivos json
import os   #  Este es para crear archivos 
archivo = "datossss.json"

datos = {
    'nombre' : 'Juan',
    'edad' : 50,
    'domicilio' : 'Hidalgo #120'
}

if not os.path.exists(archivo):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

with open(archivo, "r", encoding="utf-8") as f:
    datos = json.load(f)

if isinstance(datos, dict):
    datos = [datos]

if len(datos) == 0:
    print('El archivo esta vacio')
else:
    for i, d in enumerate(datos, start=1):
        print("Numero de registros: ", i)
        print("Nombre: ",d['nombre'],"\n" )
        print("Edad: ",d['edad'],"\n")
        print("Domicilio: ",d['domicilio'],"\n")
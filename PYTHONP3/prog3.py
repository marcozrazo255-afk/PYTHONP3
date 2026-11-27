
from tkinter import messagebox
import json
import os

archivo ="Datos.json"

class Principal():
    def __init__(self):
        if not os.path.exists(archivo): # Si el archivo no existe todavía, lo creamos
            # Lo abre en modo escritura ('w') con soporte para acentos y la 'ñ'
            with open(archivo, "w",encoding="utf-8") as f:
                # Guarda una lista vacía [] con buen formato para usarla después
                json.dump([], f, indent=4,ensure_ascii=False)
        else:
            messagebox.showinfo("Mensaje","El Archivo ya existe")


    def ingresar(self):
        with open(archivo, "r",encoding="utf-8") as f:
            datos = json.load(f)
        if isinstance(datos,dict):
            datos = [datos]
        if len(datos) == 0:
            messagebox.showinfo("Mensaje","El Archivo esta vacio")
        else:
            for i, d in enumerate(datos,start=1):
                print(f"Nombre: {d['Nombre']}")
                print(f"Edad: {d['Edad']}")
                print(f"Telefono: {d['telefono']}")
                print(" \n")

        res = input("Deseas Agregar otro Elemento \n")
        if res == "s" or res == "si" or res == "Si" or res  == "SI":
            nombre =  input("Escribe el Nombre: \n")
            edad = input("Escribe la Edad: \n")
            telefono = input("Escribe el Telefono: \n")

            estructura = {
                "Nombre" : nombre,
                "Edad" : edad,
                "Telefono" : telefono
            }
            datos.append(estructura)
            with open(archivo, "w",encoding="utf-8") as f:
                json.dump(datos, f, indent=4,ensure_ascii=False)
            messagebox.showinfo("Mensaje","Los datos fueron Guardados")

        re = input("Deseas Salir del programa o volverlo a correr")
        if re == "s" or re == "si" or re == "Si" or re  == "SI":
            print("Fin")
        else:
            return self.agregar()
    

if __name__=='__main__':
    app = Principal()
    app.ingresar()


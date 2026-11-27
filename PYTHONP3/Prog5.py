


from tkinter import messagebox
import json
import os

archivo ="otrodato.json"

class Principal():
    def __init__(self):
        if not os.path.exists(archivo): # Si el archivo no existe todavía, lo creamos
            # Lo abre en modo escritura ('w') con soporte para acentos y la 'ñ'
            with open(archivo, "w",encoding="utf-8") as f:
                # Guarda una lista vacía [] con buen formato para usarla después
                json.dump([], f, indent=4,ensure_ascii=False)
        else:
            messagebox.showinfo("Mensaje","El Archivo ya existe")
            self.op = 0
            self.datos = []
            self.precargardatos()
            self.menu()

    def menu(self):
        print(f"El archivo tiene {len(self.datos)} elemento/s ")
        print("1: Agregar")
        print("2: Mostrar")
        print("3: Eliminar")
        print("4: Salir")
        self.op = int(input("Escribe una Opcion: \n"))
        if self.op == 1:
            nombre = input("Escribe Un Nombre: \n")
            edad = input("Escribe Una Edad: \n")
            estruc = {
                "nombre": nombre,
                "edad": edad
            }
            self.datos.append(estruc)
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump(self.datos, f, ensure_ascii=False)
            print("Datos Guardados")
            self.menu()
                
        elif self.op == 2:
                if len(self.datos) == 0:
                    print("Vacio")
                else:
                    for i, d in enumerate(self.datos, start=1):
                        print(f"{i}. Nombre: {d['nombre']}  Edad: {d['edad']}")
                self.menu()
        elif self.op == 3:
            pass
        elif self.op == 4:
            print("Fin")
        else:
            print(f"Error, Introduce Una Opcion Valida")
            self.menu()

    def precargardatos(self):
        with open(archivo, "r",encoding="utf-8") as f:
            datos = json.load(f)
        if isinstance(datos,dict):
            self.datos = [datos]
        if len(self.datos) == 0:
            print("Vacio")
        else:
            for i, d in enumerate(datos,start=1):
                print(f"nombre: {d['nombre']}")
                print(f"edad: {d['edad']}")

if __name__=='__main__':
    Principal()
  
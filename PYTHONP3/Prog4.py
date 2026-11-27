from tkinter import *
from tkinter import messagebox
import re   
import os
import json

archivo = "Agenda.json"

class Principal():
    def __init__(self):
       if not os.path.exists(archivo): # Si el archivo no existe todavía, lo creamos
            # Lo abre en modo escritura ('w') con soporte para acentos y la 'ñ'
             with open(archivo, "w",encoding="utf-8") as f:
                # Guarda una lista vacía [] con buen formato para usarla después
              json.dump([], f, indent=4,ensure_ascii=False)
       else:
            messagebox.showinfo("Mensaje","El Archivo ya existe") 

       self.ventana = Tk()
       self.ventana.title("Programa 1 Parcial 3")
       self.ventana.geometry("600x300")
        
       Label(self.ventana, text="Practica 4 del tercer parcial",
              font=("Arial",16,"bold")).place(x=155,y=5)
       Label(self.ventana, text="Escribe el Nombre: ",
              font=("Arial",9,"bold")).place(x=120,y=40)
       Label(self.ventana, text="Escribe el Edad: ",
              font=("Arial",9,"bold")).place(x=120,y=70)
       Label(self.ventana, text="Escribe el Telefono: ",
              font=("Arial",9,"bold")).place(x=120,y=100)
       self.nombre = Entry(self.ventana)
       self.nombre.place(x=235,y=40)
       self.edad = Entry(self.ventana)
       self.edad.place(x=220,y=70)
       self.telefono = Entry(self.ventana)
       self.telefono.place(x=240,y=100)
       self.lista = Listbox(
       self.ventana,
       width=75,
       height=10,
       font=("consolas",10)
       )
       self.lista.place(x=40,y=120)
       Button(self.ventana, text="Agregar",width=10,command=self.agregar).place(x=390,y=65)
        

    def agregar(self):
       nombre = self.nombre.get()
       edad = self.edad.get()
       telefono = self.telefono.get()

       if len(nombre) == 0 or len(edad) == 0 or len(telefono) == 0:
           messagebox.showerror("Error","Faltan Datos")
       else:
           with open(archivo, "w", encoding="utf-8") as ar:
               informacion = json.load(ar)
           if isinstance(informacion, dict):
               informacion = [informacion]
           estructura = {
                   "Nombre":nombre,
                   "Edad":edad,
                   "Telefono":telefono
               }
                   
               
              
           
    
    
    def mostrar(self):
        self.lista.delete(0,END)
        titulos = (
        f"{'ID':<8}{'Nombre':<25}{'Edad':<15}{'Telefono:'}"
    )
        self.lista.insert(END,titulos)
        separador = ("_"*100)
        self.lista.insert(END, separador)
        self.ventana.mainloop()

if __name__=='__main__':
    app = Principal()
    app.mostrar()
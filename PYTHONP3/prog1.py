
from tkinter import *
from tkinter import messagebox
import re   


class Principal():
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("Programa 1 Parcial 3")
        self.ventana.geometry("400x300")
        self.validar_nombre = (
            self.ventana.register(self.validarletrasyespacios),"%P"
        )
        self.validar_edad = (
            self.ventana.register(self.validarnumeros),"%P"
        )
        
    def validarletrasyespacios(self, valor):
        return all(
            caracter.isalpha() or caracter.isspace()
            for caracter in valor
        )
    def validarnumeros(self, valor):
        return all(
            caracter.isnumeric() or caracter.isspace()
            for caracter in valor
        )
    
    def agregar(self):
        nombre = self.nombre.get()
        edad = self.edad.get()
        if len(nombre) == 0 or len(edad) == 0:
            messagebox.showerror("Error","ingresa los datos")
        else:
            self.lista.insert(
                END,
                nombre+""
            )


    def disenio(self):
        Label(self.ventana, text="Practicas del 3 parcial").place(x=150,y=5)
        Label(self.ventana, text="Escribe un nombre").place(x=60,y=50)
        self.nombre = Entry(self.ventana, validate="key", width=25,validatecommand=self.validar_nombre)
        self.nombre.place(x=50,y=70)
        Label(self.ventana, text="Escribe la edad").place(x=50,y=90)
        self.edad = Entry(self.ventana, validate="key", width=25,validatecommand=self.validar_edad)
        self.edad.place(x=50,y=115)
        self.lista = Listbox(self.ventana, height=8, width=25, activestyle="dotbox")
        self.lista.place(x=230,y=50)
        Button(self.ventana, text="Agregar",command=self.agregar).place(x=50,y=140)


        self.lista.insert(
            END,f"{'Nombre':<25}{'Edad':<5}"
        )
        self.lista.insert(
            END,
            "*" * 30
        )

        self.ventana.mainloop()

if __name__=='__main__':
    app = Principal()
    app.disenio()
    
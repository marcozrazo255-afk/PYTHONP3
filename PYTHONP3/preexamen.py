
from tkinter import *
from tkinter import messagebox
import random


class Principal():
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("PreeExamen")
        self.ventana.geometry("400x600")
        self.ventana.configure(bg="#00FFFF")

    def agregar(self):
        numero1 = random.randint(1, 20)
        numero2 = random.randint(20, 50)
        numero3 = random.randint(50, 100)

        # Como los títulos y las líneas ya ocupan 2 espacios en la lista (size = 2), 
        # el límite para que entren exactamente 3 números es 5.
        if self.lista1.size() < 5:
            self.lista1.insert(END, numero1)
            self.lista2.insert(END, numero2)
            self.lista3.insert(END, numero3)
            print(f"Nombre: {numero1}, Numero: {numero2}, Telefono: {numero3}")
        else:
            messagebox.showinfo("Aviso","Maximo se pueden agregar 3 numeros")
       

    def disenio(self):
        self.lista1 = Listbox(self.ventana, height=8, width=15, activestyle="dotbox",bg="#D0CACA")
        self.lista1.place(x=40,y=50)
        self.lista2 = Listbox(self.ventana, height=8, width=15, activestyle="dotbox",bg="#D0CACA")
        self.lista2.place(x=40,y=200)
        self.lista3 = Listbox(self.ventana, height=8, width=15, activestyle="dotbox",bg="#D0CACA")
        self.lista3.place(x=40,y=350)
        Button(self.ventana, text="Generar",bg="#D0CACA", width=10,height=3, command=self.agregar).place(x=170,y=250)
        self.lista1.insert(
            END,f"{'Nombre':<25}{'Edad':<5}"
        )
        self.lista1.insert(
            END,
            "-" * 17
        )
        self.lista2.insert(
            END,f"{'Edad':<25}{'Edad':<5}"
        )
        self.lista2.insert(
            END,
            "-" * 17
        )
        self.lista3.insert(
            END,f"{'Telefono':<25}{'Edad':<5}"
        )
        self.lista3.insert(
            END,
            "-" * 17
        )
        self.ventana.mainloop()


if __name__=='__main__':
    app = Principal()
    app.disenio()
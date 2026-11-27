import tkinter as tk
from tkinter import messagebox
from tkinter import *
import sqlite3
import os

bd = 'Agenda.db'


class Principal():
    def __init__(self, master):
        if not os.path.exists(bd):
            messagebox.showinfo("Ventana","BD Ya esta Creada")
        else:
            self.BaseDatos()
        self.ventana = Tk()
        self.ventana.geometry("320x300")
        self.ventana.title("Programa 2 Con BD")
        Label(self.ventana, text="LOGIN", font=("Times New Roman", 18, "bold")).place(x=130, y=5)
        Label(self.ventana, text="Escribe el Usuario", font=("Times New Roman", 12, "bold")).place(x=20, y=50)
        self.usuario = Entry(self.ventana)
        self.usuario.place(x=20,y=70)
        Label(self.ventana, text="Escribe el Password", font=("Times New Roman", 12, "bold")).place(x=20, y=100)
        self.password = Entry(self.ventana)
        self.password.place(x=20,y=120)
        Button(self.ventana, text="Agregar").place(x=20,y=150)
        Button(self.ventana, text="Salir").place(x=80,y=150)
        self.ventana.mainloop() 
  

    def BaseDatos(self):
        con = sqlite3.connect(bd)
        cursor =  con.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT NOT NULL,
                tipo TEXT NOT NULL,
                password TEXT NOT NULL
            )
        """)
        cursor.execute("""CREATE TABLE IF NOT EXISTS datos(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                Nombre TEXT NOT NULL,
                Telefono TEXT NOT NULL,
                Correo TEXT NOT NULL,
                id_usuario INTEGER,
                FOREIGN KEY(id_usuario) REFERENCES usuario(id)
            )
        """)
        cursor.execute("INSERT INTO usuarios(usuario,password) VALUES(?,?)",("admin","1234"))
        con.commit()
        con.close()
        messagebox.showinfo("Ventaa","El usuario y la BD fueron creadas correctamente")
    def login(self):
        us = self.usuario.get()
        pas = self.password.get()
        if len(us) == 0 or len(pas) == 0:
            messagebox.showerror("ERROR","Faltan datos")
        else:
            con = sqlite3.connect(bd)
            cursor =  con.cursor()
            cursor.execute("SELECT * FROM usuarios WHERE usuario = ? and password",(us,pas ))
            res = cursor.fetchone()
            if not res:
                messagebox.showerror("ERROR","El usuario no existe")
                self.usuario.delete(0,END)
                self.password.delete(0,END)
            else:
                messagebox.showinfo("VENTANA","si existe")
                self.ventana.withdraw()
                otra = Toplevel(self.ventana)
                secundario(otra,self.ventana)
                

class secundario():
    def __init__(self,master,ventana):
        self.ventaados = master
        self.ventaados.title("Ventana Dos")
        self.ventaados.geometry("600x400")
        self.menu = tk.Menu()
        self.ventaados.mainloop()

if __name__=='__main__':
    master = Tk()
    app = Principal(master)
    #app.login()
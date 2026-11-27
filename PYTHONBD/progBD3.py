import tkinter as tk
from tkinter import messagebox
from tkinter import *
import sqlite3
import os
from tkinter import ttk

bd = "Agendas.db"
class Principal():
    def __init__(self,master):
        if not os.path.exists(bd):
            self.BaseDatos()
        self.ventana = master
        self.ventana.geometry("400x200")
        self.ventana.title("LOGIN")
        Label(self.ventana, text="LOGIN").place(x=50, y=5)
        Label(self.ventana, text="Escribe el usuario").place(x=20, y=50)
        self.usuario = Entry(self.ventana)
        self.usuario.place(x=170, y=50)
        Label(self.ventana, text="Escribe el password").place(x=20, y=90)
        self.password = Entry(self.ventana)
        self.password.place(x=170, y=90)
        Button(self.ventana, text="Aceptar", width=10, font=("Time New Roman", 12), command=self.Login).place(x=50, y=130)
        Button(self.ventana, text="salir", width=10, font=("Time New Roman", 12), command=self.salir).place(x=170, y=130)
        self.ventana.mainloop()


    def BaseDatos(self):
        con = sqlite3.connect(bd)
        cursor = con.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios(id INTEGER PRIMARY KEY AUTOINCREMENT,usuario TEXT NOT NULL, tipo TEXT NOT NULL, password TEXT NOT NULL)""")
        cursor.execute("""CREATE TABLE IF NOT EXISTS contactos(id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, telefono TEXT NOT NULL, correo TEXT NOT NULL,id_usuario INTEGER NOT NULL, FOREIGN KEY(id_usuario) REFERENCES usuarios(id))""")

        cursor.execute("INSERT INTO usuarios(usuario,tipo,password) VALUES(?,?,?)",('admin','administrador','12345'))
        con.commit()
        con.close()
        #messagebox.showinfo("Ventana","El usuario y la base de datos fueron creados correctamente")

    def salir(self):
        self.ventana.destroy()

    def Login(self):
        us = self.usuario.get()
        pas = self.password.get()
        if len(us) == 0 or len(pas) == 0:
            messagebox.showerror("Error", "Faltan datos")
        else:
            con = sqlite3.connect(bd)
            cursor = con.cursor()
            cursor.execute("SELECT * FROM usuarios WHERE usuario=? AND password=?", (us, pas))
            res = cursor.fetchone()
            if not res:
                messagebox.showerror("Error", "Usuario no Existe")
                self.usuario.delete(0, END)
                self.password.delete(0, END)
            else:
                messagebox.showinfo("Ventana", "Bienvenido al sistema")
                self.ventana.withdraw()
                otra = Toplevel(self.ventana)
                Segundaria(otra, self.ventana)



class Segundaria():  
    def __init__(self, master, ventana):
        self.ventana = ventana
        self.ventanados = master
        self.ventanados.geometry("600x400")
        self.ventanados.title("Segundaria")
        self.menu = tk.Menu(self.ventanados)
        self.ventanados.config(menu=self.menu)
        self.archivo = tk.Menu(self.menu, tearoff=0)
        self.archivo.add_command(label="Salir", command=self.salir)
        self.menu.add_cascade(label="Archivo", menu=self.archivo)
        Label(self.ventanados, text="Mostrar Datos de Usuario").place(x=50, y=5)
        #Label(self.ventanados, text="Datos de los Usuarios").place(x=20, y=50)
        Label(self.ventanados, text="Escribe el usuario").place(x=20, y=50)
        self.usuario = Entry(self.ventanados)
        self.usuario.place(x=160, y=50)
        Label(self.ventanados, text="Escribe el password").place(x=20, y=90)
        self.password = Entry(self.ventanados)
        self.password.place(x=160, y=90)
        Label(self.ventanados, text="Escribe el tipo").place(x=20, y=130)
        self.tipo = ttk.Combobox(self.ventanados, values=["Administrador","Jefe de Area","Supervisor","Empleado"])
        self.tipo.place(x=130, y=130)
        Label(self.ventanados, text="Escribe el NOMBRE").place(x=300, y=50)
        self.nombre = Entry(self.ventanados)
        self.nombre.place(x=430, y=50)
        Label(self.ventanados, text="Escribe el Telefono").place(x=300, y=90)
        self.telefono = Entry(self.ventanados)
        self.telefono.place(x=430, y=90)
        Label(self.ventanados, text="Escribe el correo").place(x=300, y=130)
        self.correo = Entry(self.ventanados)
        self.correo.place(x=430, y=130)
        Button(self.ventanados, text="Agregar", width=10, font=("Time New Roman", 12),command= self.agregar).place(x=50, y=170)
        Button(self.ventanados, text="Eliminar", width=10, font=("Time New Roman", 12)).place(x=150, y=170)
        Button(self.ventanados, text="Modificar", width=10, font=("Time New Roman", 12), command=self.modificar).place(x=250, y=170)
        columns = ["ID","Usuario","Tipo","Password","ID DATOS","Nombre","Telefono","Correo"]
        self.tabla = ttk.Treeview(self.ventanados, columns=columns, show="headings")
        self.tabla.place(x=30, y=210, width=560, height=160)
        for col in columns:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=50)
            scroll = ttk.Scrollbar(self.ventanados, orient="horizontal", command=self.tabla.xview)
            self.tabla.configure(yscroll=scroll.set)
            scroll.place(x=30, y=370, height=20, width=560)
        self.tabla.bind("<<TreeviewSelect>>", self.elegirFila)
        self.Mostrar()
        self.fila = 0
        self.id = 0
        self.id_usuario = 0
        self.id_datos = 0
        self.agregarpersona = False
        self.ventanados.mainloop()

    def modificar(self):
        if self.fila == 0:
            messagebox.showerror("error","Primero elige un usuario")
        else:
            u = self.usuario.get()
            p = self.password.get()
            t = self.tipo.get()
            n = self.nombre.get()
            tel = self.telefono.get()
            c = self.correo.get()
            if len(u) == 0 or len(p) == 0 or len(t) == 0 or len(n) == 0 or len(tel) == 0 or len(c) == 0:
                messagebox.showerror("Error", "Faltan Datos")
            else:
                con = sqlite3.connect(bd)
                cursor = con.cursor()
                cursor.execute("UPDATE usuarios SET usuario=?, tipo=?, password=? WHERE id=?", (u, t, p, self.id))
                cursor.execute("UPDATE contactos SET nombre=?, telefono=?, correo=? WHERE id_usuario=?", (n, tel, c, self.id_usuario))
                con.commit()
                con.close()
                messagebox.showinfo("Ventana", "El usuario se ha modificado correctamente")
                self.actualizar()
                self.borrarCajas()
                self.fila = 0

    def eliminar(self):
        if self.fila ==0:
            messagebox.showerror("error","Primero elige un usuario")
        else:
            print("Eliminar")
            con = sqlite3.connect(bd)
            cursor = con.cursor() 
            cursor.execute("DELETE FROM usuarios WHERE id = ?", (self.id,))
            cursor.execute("DELETE FROM datos WHERE id = ?" ,(self.id_usuario,))
            con.commit()
            con.close()
            messagebox.showinfo ("Ventana", "El usuario se ha eliminado")
            self.actualizar()
            self.fila = 0
            self.agregarpersona = False


    def agregar(self):
        u = self.usuario.get()
        p = self.password.get()
        t = self.tipo.get()
        n = self.nombre.get()
        tel = self.telefono.get()
        c = self.correo.get()
        if len(u) == 0 or len(p) == 0 or len(t) == 0 or len(n) == 0 or len(tel) == 0 or len(c) == 0:
            messagebox.showerror("Error", "Faltan Datos")
        else:
            con = sqlite3.connect(bd)
            cursor = con.cursor()
            cursor.execute("INSERT INTO usuarios(usuario,tipo,password) VALUES(?,?,?)",(u,t,p))
            id_usuario = cursor.lastrowid
            cursor.execute("INSERT INTO contactos(nombre,telefono,correo,id_usuario) VALUES(?,?,?,?)",(n,tel,c,id_usuario))
            con.commit()
            con.close()
            messagebox.showinfo("Ventana","El usuario fue agregado correctamente")
            self.borrarCajas()
            self.actualizar()
            

    def actualizar(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        self.Mostrar()

    def elegirFila(self, event):
        try:
            fila = self.tabla.selection()[0]
        except:
            return
        print(f'fila seleccionada: {fila}')
        datosfila = self.tabla.item(self.fila, "values")
        self.id = datosfila[0]
        self.usuario.insert(0, datosfila[1])
        self.password.insert(0, datosfila[3])
        self.id = datosfila[4]
        self.nombre.insert(0, datosfila[5])
        self.telefono.insert(0, datosfila[6])
        self.correo.insert(0, datosfila[7])
        self.id_usuario = datosfila[8]

    def Mostrar(self):
        con = sqlite3.connect(bd)
        cursor = con.cursor()
        cursor.execute("""SELECT usuarios.id, usuarios.usuario, usuarios.tipo, usuarios.password, contactos.nombre, contactos.telefono, contactos.correo FROM usuarios INNER JOIN contactos ON usuarios.id = contactos.id_usuario""")
        elementos = cursor.fetchall()
        if not elementos:
            messagebox.showerror("Ventana","La tabla de usuarios esta vacia")
            return
        print(elementos)
        for fila in elementos:
            print(fila)
            self.tabla.insert("", END, values=fila)
        con.close()

    def borrarCajas(self):
        self.usuario.delete(0, END)
        self.password.delete(0, END)
        self.nombre.delete(0, END)
        self.telefono.delete(0, END)
        self.correo.delete(0, END)
        self.tipo.delete(0, END)

    #def Mostrar (self):
     #   con = sqlite3.connect(bd)
      #  cursor = con.cursor()
       # cursor.execute("SELECT * FROM usuarios")
        #res = cursor.fetchall()
        #if not res:
         #   messagebox.showerror("Ventana","La tabla de usuarios esta vacia")
        #else:
         #   for fila in res:
          #      self.tabla.insert("", END, values=fila)
           #     con.close()

    def salir(self):
        self.ventanados.destroy()
        self.ventana.destroy()


if __name__=='__main__':

    master = Tk()
    app = Principal(master)
    #app.Login()
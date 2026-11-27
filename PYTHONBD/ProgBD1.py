from tkinter import messagebox
import sqlite3
import os

bd = 'Personas.db'

class Principal():
    def __init__(self):
        if os.path.exists(bd):
            messagebox.showinfo("Ventana","BD Ya esta Creada")
        else:
            con = sqlite3.connect(bd)
            cursor =  con.cursor()
            cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario TEXT NOT NULL, 
                    password TEXT NOT NULL
                )
            """)
            cursor.execute("INSERT INTO usuarios(usuario,password) VALUES(?,?)",("admin","1234"))
            con.commit()
            con.close()
            messagebox.showinfo("Ventaa","El usuario y la BD fueron creadas correctamente")

    def modificar(self):
        usuario = input("Escribe el usuario a modificar\n")
        con = sqlite3.connect(bd)
        cursor = con.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE usuario=?",(usuario,))
        usuarionencontrado = cursor.fetchone()
        if not usuarionencontrado:
            print("El usuario a modificar no existe")
        else:
            nusuario = input("Escribe el nuevo usuario\n")
            npassword = input("Escribe el nuevo password\n")
            cursor.execute("UPDATE usuarios SET usuarios=?, password =? WHERE id=?",(usuarionencontrado, nusuario, npassword, id))
            con.commit()
            con.close()
            print("El usuario se ha modificado")


    def login(self):
        u = input("Escribe el Usuario: \n")
        p = input("Escribe el password: \n")
        con = sqlite3.connect(bd)
        cursor =  con.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE usuario=? and password=?",(u,p))
        usuarioencontrado = cursor.fetchone()
        cursor.close()
        if usuarioencontrado:
            messagebox.showinfo("Ventana","El Usuario y el Password son correctos")
        else:
            messagebox.showinfo("Ventana","El usuario y el Passowrd no son correctos")
            self.login()
    def menu(self):
        pass
    def agregar(self):
        pass
    def eliminar(self):
        pass    
    def modificar(self):

        self.modificar()
        self.menu()

    def mostrar(self):
        pass
    def salir(self):
        pass
       
        
if __name__=='__main__':
    app = Principal()
    app.login()
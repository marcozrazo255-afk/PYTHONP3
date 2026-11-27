import tkinter as tk
from tkinter import messagebox
from tkinter import *
import sqlite3
import os
from tkinter import ttk


class Principal():
    def __init__(self,master):

        self.ventana = master
        self.ventana.geometry("400x300")
        self.ventana.title("LOGIN")
        Label(self.ventana, text="LOGIN").place(x=50, y=5)
        Label(self.ventana, text="LOGIN").place(x=150, y=5)
        Label(self.ventana, text="LOGIN").place(x=250, y=5)

        self.ventana.mainloop()




if __name__=='__main__':
    master = Tk()
    app = Principal(master)
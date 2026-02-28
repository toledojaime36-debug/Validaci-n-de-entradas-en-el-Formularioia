
import re
import tkinter as tk
from tkinter import ttk, messagebox


def es_nombre_valido(nombre: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ ]{2,50}", nombre.strip()))


def es_email_valido(email: str) -> bool:
    # Validación básica de correo
    return bool(re.fullmatch(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", email.strip()))


def es_edad_valida(edad: str) -> bool:
    if not edad.strip().isdigit():
        return False
    v = int(edad)
    return 0 < v <= 120


def es_telefono_valido(telefono: str) -> bool:
    # Permitir 7-15 dígitos (sin guiones ni espacios)
    return bool(re.fullmatch(r"\d{7,15}", telefono.strip()))


class FormValidacion(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Validación de entradas")
        self.resizable(False, False)

        self.vars = {
            "nombre": tk.StringVar(),
            "email": tk.StringVar(),
            "edad": tk.StringVar(),
            "telefono": tk.StringVar(),
        }

        frm = ttk.Frame(self, padding=12)
        frm.grid(row=0, column=0, sticky="NSEW")

        # Nombre
        ttk.Label(frm, text="Nombre:").grid(row=0, column=0, sticky="W", pady=4)
        self.e_nombre = ttk.Entry(frm, textvariable=self.vars["nombre"], width=30)
        self.e_nombre.grid(row=0, column=1, pady=4)

        # Email
        ttk.Label(frm, text="Correo:").grid(row=1, column=0, sticky="W", pady=4)
        self.e_email = ttk.Entry(frm, textvariable=self.vars["email"], width=30)
        self.e_email.grid(row=1, column=1, pady=4)

        # Edad
        ttk.Label(frm, text="Edad:").grid(row=2, column=0, sticky="W", pady=4)
        self.e_edad = ttk.Entry(frm, textvariable=self.vars["edad"], width=10)
        self.e_edad.grid(row=2, column=1, sticky="W", pady=4)

        # Teléfono
        ttk.Label(frm, text="Teléfono:").grid(row=3, column=0, sticky="W", pady=4)
        self.e_telefono = ttk.Entry(frm, textvariable=self.vars["telefono"], width=20)
        self.e_telefono.grid(row=3, column=1, sticky="W", pady=4)

        # Botones
        btn_frame = ttk.Frame(frm)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=(10, 0))

        ttk.Button(btn_frame, text="Validar", command=self.validar).grid(row=0, column=0, padx=6)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar).grid(row=0, column=1, padx=6)

        # Bindings para limpiar estilos
        for v in self.vars.values():
            v.trace_add('write', lambda *_: self._limpiar_estilos())

    def _marcar_invalido(self, widget: ttk.Entry):
        widget.configure(style="Error.TEntry")

    def _marcar_valido(self, widget: ttk.Entry):
        widget.configure(style="TEntry")

    def _limpiar_estilos(self):
        for w in (self.e_nombre, self.e_email, self.e_edad, self.e_telefono):
            self._marcar_valido(w)

    def validar(self):
        errores = []
        nombre = self.vars["nombre"].get()
        email = self.vars["email"].get()
        edad = self.vars["edad"].get()
        telefono = self.vars["telefono"].get()

        if not es_nombre_valido(nombre):
            errores.append("Nombre inválido: sólo letras y espacios (2-50).")
            self._marcar_invalido(self.e_nombre)
        else:
            self._marcar_valido(self.e_nombre)

        if not es_email_valido(email):
            errores.append("Correo inválido.")
            self._marcar_invalido(self.e_email)
        else:
            self._marcar_valido(self.e_email)

        if not es_edad_valida(edad):
            errores.append("Edad inválida: ingrese un número entre 1 y 120.")
            self._marcar_invalido(self.e_edad)
        else:
            self._marcar_valido(self.e_edad)

        if not es_telefono_valido(telefono):
            errores.append("Teléfono inválido: sólo dígitos, 7-15 caracteres.")
            self._marcar_invalido(self.e_telefono)
        else:
            self._marcar_valido(self.e_telefono)

        if errores:
            messagebox.showerror("Errores de validación", "\n".join(errores))
            return False

        messagebox.showinfo("OK", "Todos los datos son válidos.")
        return True

    def limpiar(self):
        for v in self.vars.values():
            v.set("")
        self._limpiar_estilos()


def crear_estilos(root: tk.Tk):
    style = ttk.Style(root)
    # Estilo para entrada con error
    style.configure("Error.TEntry", foreground="black")
    style.map("Error.TEntry", fieldbackground=[('!disabled', '#FFD6D6')])


if __name__ == '__main__':
    app = FormValidacion()
    crear_estilos(app)
    app.mainloop()


import tkinter as tk
from tkinter import simpledialog, messagebox
from conexion import conectar
from interfaz import AplicacionEscolar


def main():
    ventana = tk.Tk()
    ventana.withdraw()
    conexion = None
    aplicacion = None
    try:
        contrasena = simpledialog.askstring(
            "Conexion con Oracle", "Introduce la contraseña de BDD_ESCOLAR:",
            show="*", parent=ventana
        )
        if not contrasena:
            ventana.destroy()
            return
        conexion = conectar(contrasena)
        aplicacion = AplicacionEscolar(ventana, conexion, contrasena)
        ventana.deiconify()

        def cerrar():
            try:
                if aplicacion.visor is not None and aplicacion.visor.winfo_exists():
                    aplicacion.visor.cerrar_visor()
                conexion.close()
            finally:
                ventana.destroy()

        ventana.protocol("WM_DELETE_WINDOW", cerrar)
        ventana.mainloop()
    except Exception as error:
        messagebox.showerror("Error de la aplicacion", str(error), parent=ventana)
        if conexion is not None:
            try:
                conexion.close()
            except Exception:
                pass
        ventana.destroy()


if __name__ == "__main__":
    main()

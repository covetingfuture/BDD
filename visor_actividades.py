"""Visor de solo lectura: Windows -> NODO 2 -> LINK_NODO1 -> NODO 1."""
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import oracledb

DSN = '100.121.31.110:1521/FREEPDB1'
USUARIO = 'BDD_ESCOLAR'
ACTIVIDADES = {
    '1. Alumnos': ('U4_ALUMNOS', 'IDALUMNO'),
    '2. Clasificación por edad': ('U4_PERSONAS', 'IDPERSONA'),
    '3. Becas': ('U4_ALUMNOSBECAS', 'IDBECA'),
    '4. Depósitos': ('U4_DEPOSITOS', 'IDDEPOSITO'),
    '5. Inventario': ('U4_PRODUCTOS', 'IDPRODUCTO'),
}

def consultar(clave, actividad):
    tabla, orden = ACTIVIDADES[actividad]
    # Los identificadores provienen exclusivamente de la lista fija anterior.
    with oracledb.connect(user=USUARIO, password=clave, dsn=DSN,
                          tcp_connect_timeout=8) as conn:
        conn.call_timeout = 20000
        with conn.cursor() as cur:
            cur.execute(f'SELECT * FROM {tabla}@LINK_NODO1 ORDER BY {orden}')
            return [col[0] for col in cur.description], cur.fetchall()


def abrir_visor(parent=None, clave=None):
    ventana = tk.Toplevel(parent) if parent is not None else tk.Tk()
    ventana.title('BDD Escolar | Actividades Java - Unidad 4')
    ventana.geometry('1050x630')
    ventana.minsize(700, 420)
    if clave is None:
        clave = simpledialog.askstring('Oracle', 'Contraseña de BDD_ESCOLAR:',
                                       show='*', parent=ventana)
    if clave is None:
        ventana.destroy()
        return
    executor = ThreadPoolExecutor(max_workers=1)
    cerrado = False
    futuro = None
    header = tk.Frame(ventana, bg='#14253c', padx=20, pady=16)
    header.pack(fill='x')
    tk.Label(header, text='BDD ESCOLAR  /  UNIDAD 4', bg='#14253c', fg='white',
             font=('Segoe UI', 18, 'bold')).pack(anchor='w')
    tk.Label(header, text='Python → Oracle NODO 2 → LINK_NODO1 → Oracle NODO 1',
             bg='#14253c', fg='#cbd5e1', font=('Segoe UI', 11)).pack(anchor='w')
    barra = ttk.Frame(ventana, padding=12)
    barra.pack(fill='x')
    ttk.Label(barra, text='Actividad:').pack(side='left')
    seleccion = tk.StringVar(value=next(iter(ACTIVIDADES)))
    combo = ttk.Combobox(barra, textvariable=seleccion, values=list(ACTIVIDADES),
                        state='readonly', width=28)
    combo.pack(side='left', padx=8)
    estado = tk.StringVar(value='Sin consultar')
    origen = tk.StringVar(value='')
    ttk.Label(ventana, textvariable=origen, padding=(12, 0)).pack(anchor='w')
    marco = ttk.Frame(ventana, padding=12)
    marco.pack(fill='both', expand=True)
    marco.rowconfigure(0, weight=1)
    marco.columnconfigure(0, weight=1)
    tabla = ttk.Treeview(marco, show='headings')
    tabla.grid(row=0, column=0, sticky='nsew')
    scroll_y = ttk.Scrollbar(marco, orient='vertical', command=tabla.yview)
    scroll_x = ttk.Scrollbar(marco, orient='horizontal', command=tabla.xview)
    scroll_y.grid(row=0, column=1, sticky='ns')
    scroll_x.grid(row=1, column=0, sticky='ew')
    tabla.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
    tabla.tag_configure('par', background='#eaf0f6')
    ttk.Label(ventana, textvariable=estado, padding=12).pack(fill='x')

    def revisar():
        if cerrado:
            return
        if not futuro.done():
            ventana.after(100, revisar)
            return
        try:
            columnas, filas = futuro.result()
            tabla.configure(columns=columnas)
            for col in columnas:
                tabla.heading(col, text=col)
                tabla.column(col, width=160, minwidth=90)
            for i, fila in enumerate(filas):
                tabla.insert('', 'end', values=['' if v is None else str(v) for v in fila],
                             tags=('par',) if i % 2 == 0 else ())
            estado.set(f'{len(filas)} registros | Actualizado: {datetime.now():%H:%M:%S}')
        except Exception as exc:
            estado.set('No fue posible consultar el NODO 1. No se muestran datos anteriores.')
            messagebox.showerror('Consulta remota', str(exc), parent=ventana)
        finally:
            if not cerrado:
                boton.configure(state='normal')
                combo.configure(state='readonly')

    def actualizar(event=None):
        nonlocal futuro
        if futuro is not None and not futuro.done():
            return
        actividad = seleccion.get()
        tabla.delete(*tabla.get_children())
        tabla.configure(columns=())
        origen.set(f'Origen: {ACTIVIDADES[actividad][0]}@LINK_NODO1  |  Solo lectura')
        estado.set('Consultando servidor remoto…')
        boton.configure(state='disabled')
        combo.configure(state='disabled')
        futuro = executor.submit(consultar, clave, actividad)
        ventana.after(100, revisar)

    def cerrar():
        nonlocal cerrado
        cerrado = True
        executor.shutdown(wait=False, cancel_futures=True)
        ventana.destroy()

    boton = ttk.Button(barra, text='Actualizar', command=actualizar)
    boton.pack(side='left', padx=8)
    combo.bind('<<ComboboxSelected>>', actualizar)
    ventana.cerrar_visor = cerrar
    ventana.protocol('WM_DELETE_WINDOW', cerrar)
    actualizar()
    if parent is None:
        ventana.mainloop()
    return ventana

if __name__ == '__main__':
    abrir_visor()

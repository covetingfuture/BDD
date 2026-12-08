
import tkinter as tk
from tkinter import ttk, messagebox
import operaciones as op
from visor_actividades import abrir_visor


class AplicacionEscolar:

    def __init__(self, ventana, conexion, contrasena=None):
        self.ventana = ventana
        self.conexion = conexion
        self.contrasena = contrasena
        self.visor = None
        self.alumnos = []
        self.id_seleccionado = None

        ventana.title("BDD Escolar | Oracle Database 26ai")
        ventana.geometry("1350x800")
        ventana.minsize(1000, 650)
        ventana.configure(bg="#eef2f7")

        self.configurar_estilos()
        self.crear_encabezado()
        self.crear_indicadores()
        self.crear_formulario()
        self.crear_tabla()
        self.cargar_alumnos()

    def configurar_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "Treeview",
            background="white",
            foreground="#1e293b",
            rowheight=30,
            fieldbackground="white",
            font=("Segoe UI", 10)
        )

        estilo.configure(
            "Treeview.Heading",
            background="#1e3a5f",
            foreground="white",
            font=("Segoe UI", 10, "bold")
        )

        estilo.map(
            "Treeview",
            background=[("selected", "#2563eb")],
            foreground=[("selected", "white")]
        )

    def crear_encabezado(self):
        encabezado = tk.Frame(
            self.ventana, bg="#14243e", height=85
        )
        encabezado.pack(fill="x")

        tk.Button(
            encabezado, text="Actividades Java - Unidad 4",
            command=self.abrir_actividades, bg="#2563eb", fg="white",
            font=("Segoe UI", 10, "bold"), relief="flat",
            cursor="hand2", padx=15, pady=8
        ).pack(side="right", padx=25, pady=15)

        tk.Label(
            encabezado,
            text="SISTEMA ESCOLAR DISTRIBUIDO",
            font=("Segoe UI", 22, "bold"),
            bg="#14243e",
            fg="white"
        ).pack(anchor="w", padx=25, pady=(12, 0))

        tk.Label(
            encabezado,
            text="Oracle Database 26ai | PL/SQL | Database Links",
            font=("Segoe UI", 11),
            bg="#14243e",
            fg="#93c5fd"
        ).pack(anchor="w", padx=25, pady=(0, 12))

    def abrir_actividades(self):
        if self.visor is not None and self.visor.winfo_exists():
            self.visor.lift()
            self.visor.focus_set()
            return
        self.visor = abrir_visor(self.ventana, self.contrasena)

    def crear_indicadores(self):
        panel = tk.Frame(self.ventana, bg="#eef2f7")
        panel.pack(fill="x", padx=20, pady=12)

        self.total_var = tk.StringVar(value="0")
        self.nodo1_var = tk.StringVar(value="0")
        self.nodo2_var = tk.StringVar(value="0")

        indicadores = [
            ("TOTAL DE ALUMNOS", self.total_var, "#1e3a5f"),
            ("NODO 1 | EDAD < 22", self.nodo1_var, "#15803d"),
            ("NODO 2 | EDAD >= 22", self.nodo2_var, "#2563eb")
        ]

        for titulo, variable, color in indicadores:
            tarjeta = tk.Frame(panel, bg=color)
            tarjeta.pack(
                side="left", expand=True,
                fill="both", padx=5
            )

            tk.Label(
                tarjeta,
                text=titulo,
                bg=color,
                fg="white",
                font=("Segoe UI", 10, "bold")
            ).pack(pady=(10, 0))

            tk.Label(
                tarjeta,
                textvariable=variable,
                bg=color,
                fg="white",
                font=("Segoe UI", 26, "bold")
            ).pack(pady=(0, 10))

    def crear_formulario(self):
        formulario = tk.LabelFrame(
            self.ventana,
            text=" Administracion de alumnos ",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            padx=15,
            pady=10
        )
        formulario.pack(fill="x", padx=25, pady=5)

        self.nombre = tk.StringVar()
        self.edad = tk.StringVar()
        self.sexo = tk.StringVar()
        self.universidad = tk.StringVar()
        self.calificacion = tk.StringVar()
        self.id_var = tk.StringVar(value="Nuevo alumno")

        campos = [
            ("Nombre", self.nombre),
            ("Edad", self.edad),
            ("Sexo", self.sexo),
            ("Universidad", self.universidad),
            ("Calificacion", self.calificacion)
        ]

        for i, (titulo, variable) in enumerate(campos):
            columna = i % 3
            fila = (i // 3) * 2

            formulario.columnconfigure(columna, weight=1)

            tk.Label(
                formulario,
                text=titulo,
                bg="white",
                font=("Segoe UI", 10)
            ).grid(
                row=fila, column=columna,
                sticky="w", padx=8
            )

            if titulo == "Sexo":
                entrada = ttk.Combobox(
                    formulario,
                    textvariable=variable,
                    values=["Masculino", "Femenino", "Otro"]
                )
            else:
                entrada = ttk.Entry(
                    formulario,
                    textvariable=variable
                )

            entrada.grid(
                row=fila + 1, column=columna,
                sticky="ew", padx=8, pady=(0, 8)
            )

        tk.Label(
            formulario,
            text="Alumno seleccionado",
            bg="white"
        ).grid(row=2, column=2, sticky="w", padx=8)

        tk.Label(
            formulario,
            textvariable=self.id_var,
            bg="white",
            fg="#2563eb",
            font=("Segoe UI", 11, "bold")
        ).grid(row=3, column=2, sticky="w", padx=8)

        botones = tk.Frame(formulario, bg="white")
        botones.grid(
            row=4, column=0,
            columnspan=3, sticky="ew", pady=5
        )

        acciones = [
            ("Registrar", self.registrar, "#15803d"),
            ("Modificar", self.modificar, "#2563eb"),
            ("Calificar", self.calificar, "#7c3aed"),
            ("Eliminar", self.eliminar, "#dc2626"),
            ("Limpiar", self.limpiar, "#64748b"),
            ("Actualizar", self.cargar_alumnos, "#1e3a5f")
        ]

        for texto, comando, color in acciones:
            tk.Button(
                botones,
                text=texto,
                command=comando,
                bg=color,
                fg="white",
                activeforeground="white",
                activebackground=color,
                font=("Segoe UI", 10, "bold"),
                relief="flat",
                cursor="hand2",
                padx=15,
                pady=8
            ).pack(
                side="left", expand=True,
                fill="x", padx=4
            )

    def crear_tabla(self):
        buscador = tk.Frame(
            self.ventana, bg="#eef2f7"
        )
        buscador.pack(fill="x", padx=25, pady=10)

        tk.Label(
            buscador,
            text="Buscar alumno:",
            bg="#eef2f7",
            font=("Segoe UI", 10, "bold")
        ).pack(side="left")

        self.busqueda = tk.StringVar()

        ttk.Entry(
            buscador,
            textvariable=self.busqueda,
            width=40
        ).pack(side="left", padx=10)

        self.busqueda.trace_add(
            "write", lambda *_: self.filtrar()
        )

        self.estado_var = tk.StringVar(value="Conectado")

        tk.Label(
            buscador,
            textvariable=self.estado_var,
            bg="#eef2f7",
            fg="#15803d"
        ).pack(side="right")

        contenedor = tk.Frame(
            self.ventana, bg="white"
        )
        contenedor.pack(
            expand=True, fill="both",
            padx=25, pady=(0, 15)
        )

        columnas = (
            "id", "nombre", "edad", "sexo",
            "universidad", "calificacion",
            "estado", "clasificacion", "beca"
        )

        self.tabla = ttk.Treeview(
            contenedor,
            columns=columnas,
            show="headings",
            selectmode="browse"
        )

        encabezados = [
            ("id", "ID", 55),
            ("nombre", "Nombre", 200),
            ("edad", "Edad", 55),
            ("sexo", "Sexo", 100),
            ("universidad", "Universidad", 200),
            ("calificacion", "Cal.", 70),
            ("estado", "Estado", 110),
            ("clasificacion", "Grupo de edad", 120),
            ("beca", "Beca", 145)
        ]

        for columna, titulo, ancho in encabezados:
            self.tabla.heading(columna, text=titulo)
            self.tabla.column(
                columna,
                width=ancho,
                minwidth=45,
                anchor="center"
            )

        vertical = ttk.Scrollbar(
            contenedor,
            orient="vertical",
            command=self.tabla.yview
        )

        horizontal = ttk.Scrollbar(
            contenedor,
            orient="horizontal",
            command=self.tabla.xview
        )

        self.tabla.configure(
            yscrollcommand=vertical.set,
            xscrollcommand=horizontal.set
        )

        contenedor.rowconfigure(0, weight=1)
        contenedor.columnconfigure(0, weight=1)

        self.tabla.grid(row=0, column=0, sticky="nsew")
        vertical.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")

        self.tabla.tag_configure("par", background="#f1f5f9")
        self.tabla.tag_configure("impar", background="white")

        self.tabla.bind(
            "<<TreeviewSelect>>", self.seleccionar
        )

    def cargar_alumnos(self):
        try:
            self.alumnos = op.consultar_alumnos(self.conexion)

            total, nodo1, nodo2 = op.consultar_distribucion(
                self.conexion
            )

            self.total_var.set(str(total))
            self.nodo1_var.set(str(nodo1))
            self.nodo2_var.set(str(nodo2))

            self.limpiar()
            self.filtrar()

        except Exception as error:
            self.estado_var.set("Error de consulta")
            messagebox.showerror("Error de Oracle", str(error))

    def filtrar(self):
        texto = self.busqueda.get().strip().lower()

        resultados = [
            alumno for alumno in self.alumnos
            if texto in " ".join(
                str(valor) for valor in alumno
                if valor is not None
            ).lower()
        ]

        self.tabla.delete(*self.tabla.get_children())

        for i, alumno in enumerate(resultados):
            valores = [
                "" if valor is None else valor
                for valor in alumno
            ]

            self.tabla.insert(
                "", "end",
                values=valores,
                tags=("par" if i % 2 == 0 else "impar",)
            )

        self.estado_var.set(
            f"Registros visibles: {len(resultados)}"
        )

    def seleccionar(self, evento=None):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")

        self.id_seleccionado = int(valores[0])
        self.id_var.set(f"ID: {self.id_seleccionado}")

        self.nombre.set(valores[1])
        self.edad.set(valores[2])
        self.sexo.set(valores[3])
        self.universidad.set(valores[4])
        self.calificacion.set(valores[5])

    def obtener_datos(self):
        nombre = self.nombre.get().strip()
        sexo = self.sexo.get().strip()
        universidad = self.universidad.get().strip()

        if not nombre or not sexo or not universidad:
            raise ValueError(
                "Completa nombre, sexo y universidad."
            )

        try:
            edad = int(self.edad.get())
        except ValueError:
            raise ValueError("Introduce una edad entera.")

        return nombre, edad, sexo, universidad

    def obtener_calificacion(self):
        valor = self.calificacion.get().strip()

        if not valor:
            return None

        try:
            return float(valor.replace(",", "."))
        except ValueError:
            raise ValueError("Calificacion numerica invalida.")

    def comprobar_seleccion(self):
        if self.id_seleccionado is None:
            messagebox.showwarning(
                "Seleccion requerida",
                "Selecciona primero un alumno de la tabla."
            )
            return False
        return True

    def registrar(self):
        try:
            nombre, edad, sexo, universidad = self.obtener_datos()
            calificacion = self.obtener_calificacion()

            op.registrar_alumno(
                self.conexion,
                nombre,
                edad,
                sexo,
                universidad,
                calificacion
            )

            messagebox.showinfo(
                "Registro exitoso",
                "Alumno registrado correctamente en Oracle."
            )

            self.limpiar()
            self.cargar_alumnos()

        except Exception as error:
            messagebox.showerror("Error de registro", str(error))

    def modificar(self):
        if not self.comprobar_seleccion():
            return

        try:
            nombre, edad, sexo, universidad = self.obtener_datos()

            op.modificar_alumno(
                self.conexion,
                self.id_seleccionado,
                nombre,
                edad,
                sexo,
                universidad
            )

            messagebox.showinfo(
                "Modificacion exitosa",
                "Datos personales actualizados correctamente."
            )

            self.limpiar()
            self.cargar_alumnos()

        except Exception as error:
            messagebox.showerror("Error de modificacion", str(error))

    def calificar(self):
        if not self.comprobar_seleccion():
            return

        try:
            calificacion = self.obtener_calificacion()

            op.actualizar_calificacion(
                self.conexion,
                self.id_seleccionado,
                calificacion
            )

            messagebox.showinfo(
                "Calificacion actualizada",
                "Oracle ha calculado el estado academico."
            )

            self.limpiar()
            self.cargar_alumnos()

        except Exception as error:
            messagebox.showerror("Error de calificacion", str(error))

    def eliminar(self):
        if not self.comprobar_seleccion():
            return

        confirmar = messagebox.askyesno(
            "Confirmar eliminacion",
            f"Eliminar al alumno {self.id_seleccionado}?"
        )

        if not confirmar:
            return

        try:
            op.eliminar_alumno(
                self.conexion,
                self.id_seleccionado
            )

            messagebox.showinfo(
                "Eliminacion exitosa",
                "Alumno eliminado de la base distribuida."
            )

            self.limpiar()
            self.cargar_alumnos()

        except Exception as error:
            messagebox.showerror("Error de eliminacion", str(error))

    def limpiar(self):
        self.id_seleccionado = None
        self.id_var.set("Nuevo alumno")
        self.nombre.set("")
        self.edad.set("")
        self.sexo.set("")
        self.universidad.set("")
        self.calificacion.set("")

        for elemento in self.tabla.selection():
            self.tabla.selection_remove(elemento)


def consultar_alumnos(conexion):
    with conexion.cursor() as cursor:
        cursor.execute("""
            SELECT ID_ALUMNO, NOMBRE, EDAD, SEXO,
                   UNIVERSIDAD, CALIFICACION, ESTADO,
                   FN_CLASIFICAR_EDAD(EDAD),
                   FN_BECA(CALIFICACION)
            FROM V_ALUMNOS_GLOBAL
            ORDER BY ID_ALUMNO
        """)
        return cursor.fetchall()


def registrar_alumno(conexion, nombre, edad, sexo,
                     universidad, calificacion):
    with conexion.cursor() as cursor:
        cursor.callproc("SP_INSERTAR_ALUMNO", [
            nombre, edad, sexo, universidad, calificacion
        ])


def modificar_alumno(conexion, id_alumno, nombre,
                     edad, sexo, universidad):
    with conexion.cursor() as cursor:
        cursor.callproc("SP_MODIFICAR_ALUMNO", [
            id_alumno, nombre, edad, sexo, universidad
        ])


def actualizar_calificacion(conexion, id_alumno, calificacion):
    with conexion.cursor() as cursor:
        cursor.callproc("SP_ACTUALIZAR_CALIFICACION", [
            id_alumno, calificacion
        ])


def eliminar_alumno(conexion, id_alumno):
    with conexion.cursor() as cursor:
        cursor.callproc("SP_ELIMINAR_ALUMNO", [id_alumno])


def consultar_distribucion(conexion):
    with conexion.cursor() as cursor:
        cursor.execute("""
            SELECT
                (SELECT COUNT(*) FROM V_ALUMNOS_GLOBAL),
                (SELECT COUNT(*) FROM ALUMNOS_JOVENES@LINK_NODO1),
                (SELECT COUNT(*) FROM ALUMNOS_ADULTOS)
            FROM DUAL
        """)
        return cursor.fetchone()

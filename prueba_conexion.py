import oracledb
from getpass import getpass

try:
    conexion = oracledb.connect(
        user="BDD_ESCOLAR",
        password=getpass("Contraseña de Oracle: "),
        dsn="100.121.31.110:1521/FREEPDB1"
    )

    print("¡Conexion exitosa con Oracle!")

    cursor = conexion.cursor()
    cursor.execute("SELECT COUNT(*) FROM V_ALUMNOS_GLOBAL")

    total = cursor.fetchone()[0]

    print("Total de alumnos:", total)

    cursor.close()
    conexion.close()

except oracledb.Error as error:
    print("Error de conexion:", error)
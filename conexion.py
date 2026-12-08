import oracledb

HOST = "100.121.31.110"
PORT = 1521
SERVICE = "FREEPDB1"
USER = "BDD_ESCOLAR"


def conectar(contrasena):
    conexion = oracledb.connect(
        user=USER, password=contrasena,
        dsn=f"{HOST}:{PORT}/{SERVICE}", tcp_connect_timeout=8
    )
    conexion.call_timeout = 30000
    return conexion

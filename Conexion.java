import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.util.Arrays;

public class Conexion {

    // Datos de conexión al servidor Oracle NODO 1.
    private static final String URL =
        "jdbc:oracle:thin:@//100.88.88.122:1521/FREEPDB1";

    private static final String USUARIO = "BDD_ESCOLAR";

    public static Connection conectar() throws SQLException {

        // Solicitar contraseña sin mostrarla en pantalla.
        if (System.console() == null) {
            throw new SQLException("Ejecutar desde la terminal.");
        }

        char[] clave = System.console().readPassword(
            "Contraseña de Oracle: "
        );

        if (clave == null) {
            throw new SQLException("Lectura de contraseña cancelada.");
        }

        try {
            return DriverManager.getConnection(
                URL, USUARIO, new String(clave)
            );
        } finally {
            Arrays.fill(clave, '\0');
        }
    }
}

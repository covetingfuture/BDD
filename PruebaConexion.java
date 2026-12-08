import java.sql.Connection;
import java.sql.Statement;
import java.sql.ResultSet;
import java.sql.SQLException;

public class PruebaConexion {

    public static void main(String[] args) {

        try (
            Connection conexion = Conexion.conectar();
            Statement sentencia = conexion.createStatement()
        ) {

            System.out.println("================================");
            System.out.println("CONEXION EXITOSA CON ORACLE");
            System.out.println("================================");

            // Consultar el fragmento local de alumnos jóvenes.
            try (ResultSet resultado = sentencia.executeQuery(
                "SELECT COUNT(*) FROM ALUMNOS_JOVENES"
            )) {
                if (resultado.next()) {
                    System.out.println(
                        "Alumnos jovenes: " + resultado.getInt(1)
                    );
                }
            }

            // Consultar las calificaciones del servidor remoto.
            try (ResultSet resultado = sentencia.executeQuery(
                "SELECT COUNT(*) FROM ALUMNOS_CALIFICACIONES@LINK_NODO2"
            )) {
                if (resultado.next()) {
                    System.out.println(
                        "Calificaciones remotas: " + resultado.getInt(1)
                    );
                }
            }

            System.out.println("================================");
            System.out.println("BASE DISTRIBUIDA OPERATIVA");
            System.out.println("================================");

        } catch (SQLException error) {

            System.out.println("Error: " + error.getMessage());

        }
    }
}

-- ACTIVIDAD 1. CLASIFICACION POR EDAD


-- 1. CREAR Y SELECCIONAR BASE DE DATOS

-- Crear la base de datos si todavía no existe.
CREATE DATABASE IF NOT EXISTS Actividad2;

-- Seleccionar la base de datos que vamos a utilizar.
USE Actividad2;


-- 2. CREAR TABLA PERSONAS

-- Eliminar la tabla anterior para reiniciar el ejercicio.
-- IMPORTANTE: Esto elimina todos sus registros.
DROP TABLE IF EXISTS Personas;

-- Crear la tabla donde almacenaremos las personas y su clasificación.
CREATE TABLE Personas (

    -- Identificador único y autoincrementable.
    IdPersona INT AUTO_INCREMENT PRIMARY KEY,

    -- Nombre completo de la persona.
    Nombre VARCHAR(100) NOT NULL,

    -- Edad de la persona.
    Edad INT NOT NULL,

    -- Clasificación según la edad.
    Clasificacion VARCHAR(30) NOT NULL

);


-- 3. PROCEDIMIENTO PARA CLASIFICAR POR EDAD

-- Eliminar el procedimiento si ya existe para permitir re-ejecutar el script.
DROP PROCEDURE IF EXISTS ClasificarPorEdad;

-- Cambiar el delimitador para permitir escribir
-- varias instrucciones dentro del procedimiento.
DELIMITER //

CREATE PROCEDURE ClasificarPorEdad(

    -- Parámetros que recibirá el procedimiento.
    IN p_nombre VARCHAR(100),
    IN p_edad INT

)
BEGIN

    -- Variable local para almacenar la clasificación por edad.
    DECLARE v_clasificacion VARCHAR(30);

    -- Validar que el nombre no sea nulo ni esté vacío.
    IF p_nombre IS NULL OR TRIM(p_nombre) = '' THEN

        -- Generar un error personalizado.
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El nombre no puede estar vacio';

    -- Validar que la edad sea mayor que cero.
    ELSEIF p_edad IS NULL OR p_edad <= 0 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La edad debe ser mayor que cero';

    ELSE

        -- Primera condición: menor de 18 años.
        IF p_edad < 18 THEN

            SET v_clasificacion = 'Menor de edad';

        -- Segunda condición: entre 18 y 59 años.
        ELSEIF p_edad <= 59 THEN

            SET v_clasificacion = 'Adulto';

        -- Tercera condición: 60 años o más.
        ELSE

            SET v_clasificacion = 'Adulto mayor';

        END IF;

        -- Si todos los datos son correctos,
        -- insertar el registro en la tabla.
        INSERT INTO Personas (
            Nombre,
            Edad,
            Clasificacion
        )

        VALUES (
            p_nombre,
            p_edad,
            v_clasificacion
        );

    END IF;

END //

DELIMITER ;


-- 4. PROCEDIMIENTO PARA CONSULTAR LAS CLASIFICACIONES

DROP PROCEDURE IF EXISTS ConsultarPersonas;

DELIMITER //

CREATE PROCEDURE ConsultarPersonas()

BEGIN

    -- Mostrar todos los registros ordenados por identificador.
    SELECT
        IdPersona,
        Nombre,
        Edad,
        Clasificacion

    FROM Personas

    ORDER BY IdPersona ASC;

END //

DELIMITER ;


-- 5. EJECUTAR EL PROCEDIMIENTO

-- Probar con menores de edad
CALL ClasificarPorEdad('José', 16);
CALL ClasificarPorEdad('Fernando', 17);

-- Probar con adultos 
CALL ClasificarPorEdad('Aldo', 18);
CALL ClasificarPorEdad('Yamil', 35);
CALL ClasificarPorEdad('Karina', 59);

-- Probar con adultos mayores
CALL ClasificarPorEdad('Jose', 67);
CALL ClasificarPorEdad('Guillermo', 76);


-- 6. CONSULTAR LOS REGISTROS

-- Ejecutar el procedimiento de consulta.
CALL ConsultarPersonas();

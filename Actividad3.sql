-- ACTIVIDAD 2. SISTEMA DE BECAS


-- 1. CREAR Y SELECCIONAR BASE DE DATOS

-- Crear la base de datos si todavía no existe.
CREATE DATABASE IF NOT EXISTS Actividad3;

-- Seleccionar la base de datos que vamos a utilizar.
USE Actividad3;


-- 2. CREAR TABLA ALUMNOSBECAS

-- Eliminar la tabla anterior para reiniciar el ejercicio.
-- IMPORTANTE: Esto elimina todos sus registros.
DROP TABLE IF EXISTS AlumnosBecas;

-- Crear la tabla donde almacenaremos los alumnos y su beca asignada.
CREATE TABLE AlumnosBecas (

    -- Identificador único y autoincrementable.
    IdBeca INT AUTO_INCREMENT PRIMARY KEY,

    -- Nombre completo del alumno.
    Nombre VARCHAR(100) NOT NULL,

    -- Calificación obtenida.
    -- DECIMAL permite almacenar valores con decimales.
    Calificacion DECIMAL(5,2) NOT NULL,

    -- Tipo de beca asignada al alumno.
    TipoBeca VARCHAR(30) NOT NULL

);


-- 3. PROCEDIMIENTO PARA DETERMINAR SI UN ALUMNO OBTIENE BECA

-- Eliminar el procedimiento si ya existe para permitir re-ejecutar el script.
DROP PROCEDURE IF EXISTS DeterminarBeca;

-- Cambiar el delimitador para permitir escribir
-- varias instrucciones dentro del procedimiento.
DELIMITER //

CREATE PROCEDURE DeterminarBeca(

    -- Parámetros que recibirá el procedimiento.
    IN p_nombre VARCHAR(100),
    IN p_calificacion DECIMAL(5,2)

)
BEGIN

    -- Variable local para almacenar el tipo de beca.
    DECLARE v_beca VARCHAR(30);

    -- Validar que el nombre no sea nulo ni esté vacío.
    IF p_nombre IS NULL OR TRIM(p_nombre) = '' THEN

        -- Generar un error personalizado.
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El nombre no puede estar vacio';

    -- Validar que la calificación esté entre 0 y 100.
    ELSEIF p_calificacion IS NULL
        OR p_calificacion < 0
        OR p_calificacion > 100 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Calificacion fuera de rango';

    ELSE

        -- Primera condición: calificación de 95 a 100.
        IF p_calificacion >= 95 THEN

            SET v_beca = 'Beca completa';

        -- Segunda condición: calificación de 90 a 94.99.
        ELSEIF p_calificacion >= 90 THEN

            SET v_beca = 'Media beca';

        -- Tercera condición: calificación menor de 90.
        ELSE

            SET v_beca = 'Sin beca';

        END IF;

        -- Si todos los datos son correctos,
        -- insertar el registro en la tabla.
        INSERT INTO AlumnosBecas (
            Nombre,
            Calificacion,
            TipoBeca
        )

        VALUES (
            p_nombre,
            p_calificacion,
            v_beca
        );

    END IF;

END //

DELIMITER ;


-- 4. PROCEDIMIENTO PARA CONSULTAR LAS BECAS

DROP PROCEDURE IF EXISTS ConsultarBecas;

DELIMITER //

CREATE PROCEDURE ConsultarBecas()

BEGIN

    -- Mostrar todos los registros ordenados por identificador.
    SELECT
        IdBeca,
        Nombre,
        Calificacion,
        TipoBeca

    FROM AlumnosBecas

    ORDER BY IdBeca ASC;

END //

DELIMITER ;


-- 5. EJECUTAR EL PROCEDIMIENTO

-- Probar con calificación para beca completa (95 a 100).
CALL DeterminarBeca('José', 100);
CALL DeterminarBeca('Fernando', 95);

-- Probar con calificación para media beca (90 a 94.99).
CALL DeterminarBeca('Aldo', 94.99);
CALL DeterminarBeca('Yamil', 90);

-- Probar con calificación sin beca (menor de 90).
CALL DeterminarBeca('Jose', 89.99);
CALL DeterminarBeca('Guillermo', 75);


-- 6. CONSULTAR LOS REGISTROS

-- Ejecutar el procedimiento de consulta.
CALL ConsultarBecas();

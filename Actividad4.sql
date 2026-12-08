-- ACTIVIDAD 4. RANGO DE DEPOSITOS DE BANCO


-- 1. CREAR Y SELECCIONAR BASE DE DATOS

-- Crear la base de datos si todavía no existe.
CREATE DATABASE IF NOT EXISTS Actividad4;

-- Seleccionar la base de datos que vamos a utilizar.
USE PruebaTecnica_U4;


-- 2. CREAR TABLA DEPOSITOS

-- Eliminar la tabla anterior para reiniciar el ejercicio.
-- IMPORTANTE: Esto elimina todos sus registros.
DROP TABLE IF EXISTS Depositos;

-- Crear la tabla donde almacenaremos los depósitos bancarios.
CREATE TABLE Depositos (

    -- Identificador único y autoincrementable.
    IdDeposito INT AUTO_INCREMENT PRIMARY KEY,

    -- Nombre completo del cliente.
    Cliente VARCHAR(100) NOT NULL,

    -- Tipo de cuenta bancaria (Ahorro, Nomina o Inversion).
    TipoCuenta VARCHAR(20) NOT NULL,

    -- Monto del depósito realizado.
    -- DECIMAL permite almacenar valores monetarios con decimales.
    Monto DECIMAL(12,2) NOT NULL,

    -- Estado del depósito registrado.
    Estado VARCHAR(30) NOT NULL

);


-- 3. PROCEDIMIENTO PARA REGISTRAR DEPOSITOS

-- Eliminar el procedimiento si ya existe para permitir re-ejecutar el script.
DROP PROCEDURE IF EXISTS RegistrarDeposito;

-- Cambiar el delimitador para permitir escribir
-- varias instrucciones dentro del procedimiento.
DELIMITER //

CREATE PROCEDURE RegistrarDeposito(

    -- Parámetros que recibirá el procedimiento.
    IN p_cliente VARCHAR(100),
    IN p_tipo VARCHAR(20),
    IN p_monto DECIMAL(12,2)

)
BEGIN

    -- Variable local para almacenar el estado del depósito.
    DECLARE v_estado VARCHAR(30);

    -- Validar que el nombre del cliente no sea nulo ni esté vacío.
    IF p_cliente IS NULL OR TRIM(p_cliente) = '' THEN

        -- Generar un error personalizado.
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El nombre del cliente no puede estar vacio';

    -- Validar que el tipo de cuenta no sea nulo ni esté vacío.
    ELSEIF p_tipo IS NULL OR TRIM(p_tipo) = '' THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El tipo de cuenta no puede estar vacio';

    -- Validar que el monto sea mayor que cero.
    ELSEIF p_monto IS NULL OR p_monto <= 0 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Monto invalido';

    ELSE

        -- Primera condición: cuenta de ahorro (máximo 20,000 pesos).
        IF p_tipo = 'Ahorro' THEN

            IF p_monto <= 20000 THEN

                SET v_estado = 'Aceptado';

            ELSE

                SIGNAL SQLSTATE '45000'
                SET MESSAGE_TEXT = 'Ahorro: el deposito no puede pasar de 20,000';

            END IF;

        -- Segunda condición: cuenta de nómina (mayor a 20,000 pesos).
        ELSEIF p_tipo = 'Nomina' THEN

            IF p_monto > 20000 THEN

                SET v_estado = 'Aceptado';

            ELSE

                SIGNAL SQLSTATE '45000'
                SET MESSAGE_TEXT = 'Nomina: el deposito debe ser mayor a 20,000';

            END IF;

        -- Tercera condición: cuenta de inversión (de 20,000 a 200,000 pesos).
        ELSEIF p_tipo = 'Inversion' THEN

            IF p_monto >= 20000 AND p_monto <= 200000 THEN

                SET v_estado = 'Aceptado';

            ELSE

                SIGNAL SQLSTATE '45000'
                SET MESSAGE_TEXT = 'Inversion: el deposito debe ser de 20,000 a 200,000';

            END IF;

        -- Si el tipo de cuenta no coincide con ninguno válido.
        ELSE

            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Tipo de cuenta no valido';

        END IF;

        -- Si todos los datos y rangos son correctos,
        -- insertar el registro en la tabla.
        INSERT INTO Depositos (
            Cliente,
            TipoCuenta,
            Monto,
            Estado
        )

        VALUES (
            p_cliente,
            p_tipo,
            p_monto,
            v_estado
        );

    END IF;

END //

DELIMITER ;


-- 4. PROCEDIMIENTO PARA CONSULTAR LOS DEPOSITOS

DROP PROCEDURE IF EXISTS ConsultarDepositos;

DELIMITER //

CREATE PROCEDURE ConsultarDepositos()

BEGIN

    -- Mostrar todos los registros ordenados por identificador.
    SELECT
        IdDeposito,
        Cliente,
        TipoCuenta,
        Monto,
        Estado

    FROM Depositos

    ORDER BY IdDeposito ASC;

END //

DELIMITER ;


-- 5. EJECUTAR EL PROCEDIMIENTO

-- Probar con cuenta de ahorro (máximo 20,000).
CALL RegistrarDeposito('José', 'Ahorro', 15000);
CALL RegistrarDeposito('Fernando', 'Ahorro', 20000);

-- Probar con cuenta de nómina (mayor a 20,000).
CALL RegistrarDeposito('Luis', 'Nomina', 35000);

-- Probar con cuenta de inversión (de 20,000 a 200,000).
CALL RegistrarDeposito('Aldo', 'Inversion', 20000);
CALL RegistrarDeposito('Guillermo', 'Inversion', 150000);
CALL RegistrarDeposito('Karina', 'Inversion', 200000);


-- 6. CONSULTAR LOS REGISTROS

-- Ejecutar el procedimiento de consulta.
CALL ConsultarDepositos();


-- 7. PRUEBA DE VALIDACION (DESCOMENTAR PARA PROBAR EL RECHAZO)

-- Este depósito se rechaza porque la cuenta de ahorro pasa de 20,000.
-- CALL RegistrarDeposito('Karla', 'Ahorro', 25000);

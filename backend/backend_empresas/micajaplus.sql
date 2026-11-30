-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 25-11-2026 a las 04:35:41
-- Versión del servidor: 10.11.16-MariaDB
-- Versión de PHP: 8.5.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `micajaplus`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `clasificacion_mipyme`
--

CREATE TABLE `clasificacion_mipyme` (
  `id_clasificacion` varchar(10) NOT NULL,
  `actividad` varchar(11) DEFAULT NULL,
  `tamano` varchar(7) DEFAULT NULL,
  `tipo_mipyme` varchar(18) DEFAULT NULL,
  `ingreso_min` decimal(13,2) DEFAULT NULL,
  `ingreso_max` decimal(13,2) DEFAULT NULL,
  `fecha_inicializacion` date DEFAULT NULL,
  `fecha_registro` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `clasificacion_mipyme`
--

INSERT INTO `clasificacion_mipyme` (`id_clasificacion`, `actividad`, `tamano`, `tipo_mipyme`, `ingreso_min`, `ingreso_max`, `fecha_inicializacion`, `fecha_registro`, `autorizado_por`) VALUES
('1', 'Manufactura', 'micro', 'Manufactura micro', 0.00, 808000000.00, NULL, '2026-11-11 14:36:33', 'sistema'),
('10', 'Manufactura', 'micro', 'Manufactura micro', 0.00, 850000000.00, '2026-01-01', '2026-11-18 14:23:19', 'datos_prueba'),
('11', 'Manufactura', 'pequeña', 'Manufactura pequeñ', 850000000.00, 7100000000.00, '2026-01-01', '2026-11-18 14:23:19', 'datos_prueba'),
('12', 'Servicios', 'micro', 'Servicios micro', 0.00, 1200000000.00, '2026-01-01', '2026-11-18 14:23:19', 'datos_prueba'),
('13', 'Servicios', 'mediana', 'Servicios mediana', 4500000000.00, 17000000000.00, '2026-01-01', '2026-11-18 14:23:19', 'datos_prueba'),
('14', 'Comercio', 'pequeña', 'Comercio pequeña', 1500000000.00, 15000000000.00, '2026-01-01', '2026-11-18 14:23:19', 'datos_prueba'),
('2', 'Manufactura', 'pequeña', 'Manufactura pequeñ', 808000000.00, 7025000000.00, NULL, '2026-11-11 14:36:33', 'sistema'),
('3', 'Manufactura', 'mediana', 'Manufactura median', 7025000000.00, 59512000000.00, NULL, '2026-11-11 14:36:33', 'sistema'),
('4', 'Servicios', 'micro', 'Servicios micro', 0.00, 1130000000.00, NULL, '2026-11-11 14:36:33', 'sistema'),
('5', 'Servicios', 'pequeña', 'Servicios pequeña', 1130000000.00, 4522000000.00, NULL, '2026-11-11 14:36:33', 'sistema'),
('6', 'Servicios', 'mediana', 'Servicios mediana', 4522000000.00, 16554000000.00, NULL, '2026-11-11 14:36:33', 'sistema'),
('7', 'Comercio', 'micro', 'Comercio micro', 0.00, 1534000000.00, NULL, '2026-11-11 14:36:33', 'sistema'),
('8', 'Comercio', 'pequeña', 'Comercio pequeña', 1534000000.00, 14777000000.00, NULL, '2026-11-11 14:36:33', 'sistema'),
('9', 'Comercio', 'mediana', 'Comercio mediana', 14777000000.00, 74047000000.00, NULL, '2026-11-11 14:36:33', 'sistema');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `clientes`
--

CREATE TABLE `clientes` (
  `tipo_identificacion` enum('NIT','CC','CE','PEP','PAS') NOT NULL,
  `numero_identificacion` varchar(15) NOT NULL,
  `nombre_cliente` varchar(346) NOT NULL,
  `razon_social_sociedades` varchar(346) NOT NULL,
  `regimen_fiscal_tributario` enum('ORDINARIO','SIMPLE_RST','RTE_ESAL') NOT NULL,
  `pais` varchar(64) NOT NULL,
  `departamento` varchar(64) NOT NULL,
  `ciudad` varchar(32) NOT NULL,
  `direccion` varchar(100) NOT NULL,
  `telefono_cliente` varchar(10) NOT NULL,
  `email` varchar(255) NOT NULL,
  `representante_legal` varchar(346) NOT NULL,
  `telefono_representante_legal` varchar(10) NOT NULL,
  `estado` enum('ACTIVO','INACTIVO') NOT NULL,
  `marca_tiempo` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) NOT NULL DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `clientes`
--

INSERT INTO `clientes` (`tipo_identificacion`, `numero_identificacion`, `nombre_cliente`, `razon_social_sociedades`, `regimen_fiscal_tributario`, `pais`, `departamento`, `ciudad`, `direccion`, `telefono_cliente`, `email`, `representante_legal`, `telefono_representante_legal`, `estado`, `marca_tiempo`, `autorizado_por`) VALUES
('CC', '1000000001', 'Comercializadora Norte', 'Comercializadora Norte S.A.S.', 'ORDINARIO', 'Colombia', 'Bogota D.C.', 'Bogota', 'Carrera 10 # 20-30', '3001110001', 'cliente1@example.com', 'Ana Maria Gomez', '3001111001', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('CC', '1000000003', 'Carlos Perez', 'Carlos Perez', 'ORDINARIO', 'Colombia', 'Antioquia', 'Medellin', 'Carrera 45 # 12-18', '3001110003', 'cliente3@example.com', 'Carlos Perez', '3001111003', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('CE', '500000004', 'Soluciones Andinas', 'Soluciones Andinas S.A.S.', 'RTE_ESAL', 'Colombia', 'Cundinamarca', 'Chia', 'Avenida 3 # 8-40', '3001110004', 'cliente4@example.com', 'Diana Torres', '3001111004', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('NIT', '900700001', 'Insumos del Valle', 'Insumos del Valle S.A.S.', 'SIMPLE_RST', 'Colombia', 'Valle del Cauca', 'Cali', 'Calle 5 # 10-20', '3001110002', 'cliente2@example.com', 'Luis Fernando Ruiz', '3001111002', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('PAS', 'AB1234567', 'Importadora Central', 'Importadora Central S.A.S.', 'ORDINARIO', 'Colombia', 'Atlantico', 'Barranquilla', 'Calle 80 # 45-10', '3001110005', 'cliente5@example.com', 'Jorge Martinez', '3001111005', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `compras`
--

CREATE TABLE `compras` (
  `id_compra` varchar(9) NOT NULL,
  `nit_empresa` varchar(11) NOT NULL,
  `proveedor_documento` varchar(15) NOT NULL,
  `subcuenta` varchar(6) DEFAULT NULL,
  `fecha_emision` date NOT NULL,
  `fecha_vencimiento` date DEFAULT NULL,
  `forma_pago` enum('CREDITO','CONTADO') NOT NULL,
  `monto_prod_iva` decimal(6,4) DEFAULT NULL,
  `monto_prod_retencion` decimal(6,4) DEFAULT NULL,
  `total_pagado` decimal(10,2) NOT NULL,
  `metodo_pago` enum('TRANSFERENCIA','PSE','BRE-B','EFECTIVO') DEFAULT NULL,
  `saldo_credito_pagado` decimal(10,2) NOT NULL,
  `fecha_registro` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `compras`
--

INSERT INTO `compras` (`id_compra`, `nit_empresa`, `proveedor_documento`, `subcuenta`, `fecha_emision`, `fecha_vencimiento`, `forma_pago`, `monto_prod_iva`, `monto_prod_retencion`, `total_pagado`, `metodo_pago`, `saldo_credito_pagado`, `fecha_registro`, `autorizado_por`) VALUES
('COM000001', '901900001', '901800001', '513505', '2026-06-01', '2026-06-30', 'CONTADO', 0.1900, 0.0000, 21420.00, 'TRANSFERENCIA', 0.00, '2026-11-18 14:23:19', 'datos_prueba'),
('COM000002', '901900002', '901800002', '513505', '2026-06-02', '2026-07-02', 'CREDITO', 0.1900, 0.0000, 77350.00, 'PSE', 20000.00, '2026-11-18 14:23:19', 'datos_prueba'),
('COM000003', '901900003', '1002000003', '513505', '2026-06-03', '2026-07-03', 'CREDITO', 0.1900, 0.0000, 297500.00, 'BRE-B', 50000.00, '2026-11-18 14:23:19', 'datos_prueba'),
('COM000004', '901900004', '901800004', '513505', '2026-06-04', '2026-06-04', 'CONTADO', 0.0000, 0.0000, 120000.00, 'EFECTIVO', 0.00, '2026-11-18 14:23:19', 'datos_prueba'),
('COM000005', '901900005', 'PA1234505', '513505', '2026-06-05', '2026-07-05', 'CREDITO', 0.1900, 0.0000, 113050.00, 'TRANSFERENCIA', 30000.00, '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `compra_productos_servicios`
--

CREATE TABLE `compra_productos_servicios` (
  `id_codigo_item` varchar(9) NOT NULL,
  `nombre_pro_ser` varchar(346) NOT NULL,
  `tipo` enum('PRODUCTO','SERVICIO') NOT NULL,
  `descripcion_pro_ser` text DEFAULT NULL,
  `proveedor_documento` varchar(15) NOT NULL,
  `subcuenta` varchar(6) DEFAULT NULL,
  `precio_compra` decimal(10,2) NOT NULL,
  `monto_iva` decimal(6,4) DEFAULT NULL,
  `monto_rete_iva` decimal(6,4) DEFAULT NULL,
  `monto_ica` decimal(6,4) DEFAULT NULL,
  `monto_rete_ica` decimal(6,4) DEFAULT NULL,
  `monto_retencion` decimal(6,4) DEFAULT NULL,
  `monto_rete_fte` decimal(6,4) DEFAULT NULL,
  `descuento` decimal(6,4) DEFAULT NULL,
  `fecha_registro` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `compra_productos_servicios`
--

INSERT INTO `compra_productos_servicios` (`id_codigo_item`, `nombre_pro_ser`, `tipo`, `descripcion_pro_ser`, `proveedor_documento`, `subcuenta`, `precio_compra`, `monto_iva`, `monto_rete_iva`, `monto_ica`, `monto_rete_ica`, `monto_retencion`, `monto_rete_fte`, `descuento`, `fecha_registro`, `autorizado_por`) VALUES
('CPS000001', 'Resmas de papel', 'PRODUCTO', 'Resma de papel tamaño carta', '901800001', '513505', 18000.00, 0.1900, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, '2026-11-18 14:23:19', 'datos_prueba'),
('CPS000002', 'Teclado USB', 'PRODUCTO', 'Teclado para computador', '901800002', '513505', 65000.00, 0.1900, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0500, '2026-11-18 14:23:19', 'datos_prueba'),
('CPS000003', 'Asesoria tecnica', 'SERVICIO', 'Soporte tecnico mensual', '1002000003', '513505', 250000.00, 0.1900, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, '2026-11-18 14:23:19', 'datos_prueba'),
('CPS000004', 'Servicio de transporte', 'SERVICIO', 'Transporte de mercancia', '901800004', '513505', 120000.00, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, '2026-11-18 14:23:19', 'datos_prueba'),
('CPS000005', 'Cartuchos de tinta', 'PRODUCTO', 'Cartucho de tinta negro', 'PA1234505', '513505', 95000.00, 0.1900, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `detalles_saldos_iniciales`
--

CREATE TABLE `detalles_saldos_iniciales` (
  `id_detalle` varchar(9) NOT NULL,
  `id_saldo_inicial` varchar(9) NOT NULL,
  `debito` decimal(12,2) DEFAULT 0.00,
  `credito` decimal(12,2) DEFAULT 0.00
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `detalles_saldos_iniciales`
--

INSERT INTO `detalles_saldos_iniciales` (`id_detalle`, `id_saldo_inicial`, `debito`, `credito`) VALUES
('DSI000001', 'SAL000001', 5000000.00, 0.00),
('DSI000002', 'SAL000002', 0.00, 3500000.00),
('DSI000003', 'SAL000003', 4200000.00, 0.00),
('DSI000004', 'SAL000004', 0.00, 2800000.00),
('DSI000005', 'SAL000005', 6100000.00, 0.00);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `elementos_factura_compra`
--

CREATE TABLE `elementos_factura_compra` (
  `id_elemento_factura` varchar(9) NOT NULL,
  `id_compra` varchar(9) NOT NULL,
  `proveedor_documento` varchar(15) NOT NULL,
  `id_codigo_item` varchar(9) NOT NULL,
  `subcuenta` varchar(6) DEFAULT NULL,
  `cantidad_item` int(5) DEFAULT NULL,
  `valor_unitario` decimal(10,2) DEFAULT NULL,
  `descripcion_compra` text DEFAULT NULL,
  `valor_bruto` decimal(10,2) DEFAULT NULL,
  `valor_neto` decimal(10,2) NOT NULL,
  `fecha_registro` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `elementos_factura_compra`
--

INSERT INTO `elementos_factura_compra` (`id_elemento_factura`, `id_compra`, `proveedor_documento`, `id_codigo_item`, `subcuenta`, `cantidad_item`, `valor_unitario`, `descripcion_compra`, `valor_bruto`, `valor_neto`, `fecha_registro`, `autorizado_por`) VALUES
('EFC000001', 'COM000001', '901800001', 'CPS000001', '513505', 1, 18000.00, 'Compra de resmas de papel', 18000.00, 21420.00, '2026-11-18 14:23:19', 'datos_prueba'),
('EFC000002', 'COM000002', '901800002', 'CPS000002', '513505', 1, 65000.00, 'Compra de teclado USB', 65000.00, 77350.00, '2026-11-18 14:23:19', 'datos_prueba'),
('EFC000003', 'COM000003', '1002000003', 'CPS000003', '513505', 1, 250000.00, 'Servicio de asesoria tecnica', 250000.00, 297500.00, '2026-11-18 14:23:19', 'datos_prueba'),
('EFC000004', 'COM000004', '901800004', 'CPS000004', '513505', 1, 120000.00, 'Servicio de transporte', 120000.00, 120000.00, '2026-11-18 14:23:19', 'datos_prueba'),
('EFC000005', 'COM000005', 'PA1234505', 'CPS000005', '513505', 1, 95000.00, 'Compra de cartuchos de tinta', 95000.00, 113050.00, '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `elementos_factura_venta`
--

CREATE TABLE `elementos_factura_venta` (
  `id_elemento` varchar(9) NOT NULL,
  `id_venta` varchar(9) NOT NULL,
  `codigo_item` varchar(9) NOT NULL,
  `precio_unitario` decimal(12,2) NOT NULL,
  `cantidad_items` int(5) NOT NULL,
  `monto_subtotal` decimal(10,2) NOT NULL,
  `descuento` decimal(6,4) NOT NULL,
  `marca_tiempo` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `elementos_factura_venta`
--

INSERT INTO `elementos_factura_venta` (`id_elemento`, `id_venta`, `codigo_item`, `precio_unitario`, `cantidad_items`, `monto_subtotal`, `descuento`, `marca_tiempo`, `autorizado_por`) VALUES
('EFV000001', 'VEN000001', 'VPS000001', 142800.00, 1, 142800.00, 0.0000, '2026-11-18 14:23:19', 'datos_prueba'),
('EFV000002', 'VEN000002', 'VPS000002', 35700.00, 1, 35700.00, 0.0500, '2026-11-18 14:23:19', 'datos_prueba'),
('EFV000003', 'VEN000003', 'VPS000003', 83300.00, 1, 83300.00, 0.0000, '2026-11-18 14:23:19', 'datos_prueba'),
('EFV000004', 'VEN000004', 'VPS000004', 214200.00, 1, 214200.00, 0.0000, '2026-11-18 14:23:19', 'datos_prueba'),
('EFV000005', 'VEN000005', 'VPS000005', 26180.00, 1, 26180.00, 0.1000, '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `empresas`
--

CREATE TABLE `empresas` (
  `nit` varchar(11) NOT NULL,
  `digito_verificacion` tinyint(4) NOT NULL CHECK (`digito_verificacion` between 0 and 9),
  `nombre_comercial` varchar(346) NOT NULL,
  `razon_social` varchar(346) NOT NULL,
  `codigo_actividad_economica` varchar(50) DEFAULT NULL,
  `pais` varchar(64) NOT NULL,
  `departamento` varchar(64) NOT NULL,
  `ciudad` varchar(32) DEFAULT NULL,
  `direccion` varchar(100) NOT NULL,
  `telefono` varchar(10) NOT NULL,
  `email` varchar(255) DEFAULT NULL,
  `regimen_fiscal_tributario` enum('ORDINARIO','SIMPLE_RST','RTE_ESAL') DEFAULT NULL,
  `fecha_inicio_fiscal` date DEFAULT NULL,
  `modo_inicializacion` enum('EN_BLANCO','CON_SALDOS') DEFAULT NULL,
  `apertura_bloqueada` tinyint(1) DEFAULT 0,
  `id_clasificacion` varchar(10) DEFAULT NULL,
  `estado` enum('ACTIVO','INACTIVO') DEFAULT 'ACTIVO',
  `marca_tiempo` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT NULL,
  `representante_legal` varchar(346) NOT NULL,
  `numero_identificacion_representante` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `empresas`
--

INSERT INTO `empresas` (`nit`, `digito_verificacion`, `nombre_comercial`, `razon_social`, `codigo_actividad_economica`, `pais`, `departamento`, `ciudad`, `direccion`, `telefono`, `email`, `regimen_fiscal_tributario`, `fecha_inicio_fiscal`, `modo_inicializacion`, `apertura_bloqueada`, `id_clasificacion`, `estado`, `marca_tiempo`, `autorizado_por`, `representante_legal`, `numero_identificacion_representante`) VALUES
('800765432', 1, 'Soluciones Contables', 'Soluciones Contables S.A.S.', '6920', 'Colombia', 'Valle del Cauca', 'Cali', 'Avenida 6 # 25-30', '3156789012', 'soluciones@gmail.com', 'RTE_ESAL', '2026-03-01', 'EN_BLANCO', 0, '6', 'ACTIVO', '2026-11-11 14:22:21', NULL, 'Andres Felipe Torres Sanchez', '4444444444'),
('900123456', 7, 'Tecnologia Becerra', 'Tecnologia Becerra S.A.S.', '6201', 'Colombia', 'Valle del Cauca', 'Buga', 'Calle 10 # 12-30', '3001234567', 'tecnologia@gmail.com', 'ORDINARIO', '2026-01-01', 'EN_BLANCO', 0, '4', 'ACTIVO', '2026-11-11 14:22:21', NULL, 'Laura Marcela Becerra Rodriguez', '1111111111'),
('90012345678', 5, 'Viva el sena Actualizada', 'Viva el sena Actualizada S.A.S.', '6201', 'Colombia', 'Valle del Cauca', 'Buga', 'Carrera 20 # 10-30', '3001234567', 'actualizada@empresa.com', 'ORDINARIO', '2026-01-01', 'EN_BLANCO', 0, NULL, 'INACTIVO', '2026-11-19 19:27:26', NULL, 'Representante Actualizado', '123456789'),
('900123457', 9, 'Distribuidora El Sol', 'Distribuidora El Sol S.A.S.', '4711', 'Colombia', 'Cundinamarca', 'Bogota', 'Carrera 15 # 20-40', '3104567890', 'elsoldistribuidora@gmail.com', 'SIMPLE_RST', '2026-01-01', 'CON_SALDOS', 0, '7', 'ACTIVO', '2026-11-11 14:22:21', NULL, 'Carlos Andres Ramirez Gomez', '2222222222'),
('9002638465', 5, 'Empresa Prueba', 'Empresa Prueba S.A.S.', '6201', 'Colombia', 'Valle del Cauca', 'Buga', 'Calle 10 # 15-20', '3001234567', 'prueba@ejemplo.com', 'ORDINARIO', '2026-01-01', 'EN_BLANCO', 0, NULL, 'ACTIVO', '2026-11-25 00:43:22', 'USR000001 (CONTADOR)', 'Carlos Ramirez', '1234567890'),
('900765432', 1, 'Empresa Prueba', 'Empresa Prueba S.A.S.', '6201', 'Colombia', 'Valle del Cauca', 'Buga', 'Calle 10 # 5-20', '3001234567', 'prueba@empresa.com', 'ORDINARIO', '2026-01-01', 'EN_BLANCO', 0, NULL, 'ACTIVO', '2026-11-25 01:40:09', 'USR000001 (CONTADOR)', 'Carlos Prueba', '1234567890'),
('9007654321', 5, 'Empresa Prueba', 'Empresa Prueba S.A.S.', '6201', 'Colombia', 'Valle del Cauca', 'Buga', 'Calle 10 # 15-20', '3001234567', 'prueba@ejemplo.com', 'ORDINARIO', '2026-01-01', 'EN_BLANCO', 0, NULL, 'ACTIVO', '2026-11-25 00:24:59', 'USR000001 (CONTADOR)', 'Carlos Ramirez', '1234567890'),
('901234567', 2, 'Panaderia La Espiga', 'Panaderia La Espiga S.A.S.', '1081', 'Colombia', 'Antioquia', 'Medellin', 'Calle 45 # 20-15', '3205678901', 'espiga@gmail.com', 'ORDINARIO', '2026-02-01', 'CON_SALDOS', 0, '1', 'ACTIVO', '2026-11-11 14:22:21', NULL, 'Maria Fernanda Lopez Martinez', '3333333333'),
('901900001', 5, 'Viva el sena Actualizada', 'Viva el sena Actualizada S.A.S.', '6201', 'Colombia', 'Valle del Cauca', 'Buga', 'Carrera 20 # 10-30', '3001234567', 'actualizada@empresa.com', 'ORDINARIO', '2026-01-01', 'EN_BLANCO', 0, NULL, 'INACTIVO', '2026-11-20 00:43:00', 'USR000001 (CONTADOR)', 'Representante Actualizado', '123456789'),
('901900002', 5, 'Servicios Beta', 'Servicios Beta S.A.S.', '6920', 'Colombia', 'Valle del Cauca', 'Cali', 'Calle 9 # 22-15', '3113330002', 'empresa2@example.com', 'SIMPLE_RST', '2026-02-01', 'CON_SALDOS', 0, '12', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba', 'Miguel Castro', '2000000002'),
('901900003', 7, 'Taller Gamma', 'Taller Gamma S.A.S.', '2511', 'Colombia', 'Antioquia', 'Medellin', 'Carrera 50 # 40-10', '3113330003', 'empresa3@example.com', 'ORDINARIO', '2026-03-01', 'EN_BLANCO', 0, '11', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba', 'Paula Herrera', '2000000003'),
('901900004', 1, 'Distribuciones Delta', 'Distribuciones Delta S.A.S.', '4690', 'Colombia', 'Atlantico', 'Barranquilla', 'Calle 72 # 45-30', '3113330004', 'empresa4@example.com', 'RTE_ESAL', '2026-04-01', 'CON_SALDOS', 0, '14', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba', 'Felipe Moreno', '2000000004'),
('901900005', 9, 'Consultores Épsilon', 'Consultores Epsilon S.A.S.', '7020', 'Colombia', 'Santander', 'Bucaramanga', 'Carrera 27 # 35-60', '3113330005', 'empresa5@example.com', 'ORDINARIO', '2026-05-01', 'EN_BLANCO', 0, '13', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba', 'Valentina Silva', '2000000005');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `notas_contables`
--

CREATE TABLE `notas_contables` (
  `id_nota` varchar(9) NOT NULL,
  `id_venta` varchar(9) DEFAULT NULL,
  `id_compra` varchar(9) DEFAULT NULL,
  `tipo_nota` enum('CREDITO','DEBITO') NOT NULL,
  `valor_modificacion` decimal(10,2) NOT NULL,
  `fecha` date NOT NULL,
  `marca_tiempo` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `notas_contables`
--

INSERT INTO `notas_contables` (`id_nota`, `id_venta`, `id_compra`, `tipo_nota`, `valor_modificacion`, `fecha`, `marca_tiempo`, `autorizado_por`) VALUES
('NOT000001', 'VEN000001', NULL, 'CREDITO', 10000.00, '2026-07-06', '2026-11-18 14:23:19', 'datos_prueba'),
('NOT000002', NULL, 'COM000002', 'DEBITO', 5000.00, '2026-07-07', '2026-11-18 14:23:19', 'datos_prueba'),
('NOT000003', 'VEN000003', NULL, 'DEBITO', 7500.00, '2026-07-08', '2026-11-18 14:23:19', 'datos_prueba'),
('NOT000004', NULL, 'COM000004', 'CREDITO', 12000.00, '2026-07-09', '2026-11-18 14:23:19', 'datos_prueba'),
('NOT000005', 'VEN000005', NULL, 'CREDITO', 2500.00, '2026-07-10', '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `proveedores`
--

CREATE TABLE `proveedores` (
  `tipo_documento` enum('NIT','CC','CE','PAS') NOT NULL,
  `numero_documento` varchar(15) NOT NULL,
  `nombre_empresa_proveedor` varchar(346) NOT NULL,
  `razon_social_socidades` varchar(346) NOT NULL,
  `regimen_fiscal_tributario` enum('ORDINARIO','SIMPLE_RST','RTE_ESAL') NOT NULL,
  `pais` varchar(64) NOT NULL,
  `departamento` varchar(64) NOT NULL,
  `ciudad` varchar(32) NOT NULL,
  `direccion` varchar(100) NOT NULL,
  `telefono` varchar(10) NOT NULL,
  `email` varchar(255) NOT NULL,
  `tipo_entidad_pago` enum('BANCO','BILLETERA_DIGITAL','COOPERATIVA') DEFAULT NULL,
  `nombre_banco` varchar(128) DEFAULT NULL,
  `tipo_cuenta` enum('AHORROS','CORRIENTE') DEFAULT NULL,
  `numero_cuenta` varchar(64) DEFAULT NULL,
  `titular_cuenta` varchar(200) DEFAULT NULL,
  `nombre_representante_legal` varchar(346) NOT NULL,
  `telefono_rprtte_legal` varchar(10) NOT NULL,
  `estado_proveedor` enum('ACTIVO','INACTIVO') DEFAULT 'ACTIVO',
  `fecha_registro` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `proveedores`
--

INSERT INTO `proveedores` (`tipo_documento`, `numero_documento`, `nombre_empresa_proveedor`, `razon_social_socidades`, `regimen_fiscal_tributario`, `pais`, `departamento`, `ciudad`, `direccion`, `telefono`, `email`, `tipo_entidad_pago`, `nombre_banco`, `tipo_cuenta`, `numero_cuenta`, `titular_cuenta`, `nombre_representante_legal`, `telefono_rprtte_legal`, `estado_proveedor`, `fecha_registro`, `autorizado_por`) VALUES
('CC', '1002000003', 'Andres Castillo', 'Andres Castillo', 'ORDINARIO', 'Colombia', 'Antioquia', 'Medellin', 'Calle 40 # 15-10', '3102220003', 'proveedor3@example.com', 'BILLETERA_DIGITAL', NULL, NULL, NULL, NULL, 'Andres Castillo', '3102221003', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('NIT', '901800001', 'Papeleria Central', 'Papeleria Central S.A.S.', 'ORDINARIO', 'Colombia', 'Bogota D.C.', 'Bogota', 'Calle 15 # 8-20', '3102220001', 'proveedor1@example.com', 'BANCO', 'Bancolombia', 'AHORROS', '100000000001', 'Papeleria Central S.A.S.', 'Marta Rojas', '3102221001', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('NIT', '901800002', 'Tecnologia Integral', 'Tecnologia Integral S.A.S.', 'SIMPLE_RST', 'Colombia', 'Valle del Cauca', 'Cali', 'Carrera 20 # 30-40', '3102220002', 'proveedor2@example.com', 'BANCO', 'Banco de Bogota', 'CORRIENTE', '100000000002', 'Tecnologia Integral S.A.S.', 'Pedro Leon', '3102221002', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('NIT', '901800004', 'Servicios Logisticos', 'Servicios Logisticos S.A.S.', 'ORDINARIO', 'Colombia', 'Atlantico', 'Barranquilla', 'Carrera 8 # 70-15', '3102220004', 'proveedor4@example.com', 'COOPERATIVA', 'Cooperativa Financiera', 'AHORROS', '100000000004', 'Servicios Logisticos S.A.S.', 'Claudia Mena', '3102221004', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('PAS', 'PA1234505', 'Suministros Globales', 'Suministros Globales', 'SIMPLE_RST', 'Colombia', 'Santander', 'Bucaramanga', 'Calle 35 # 20-15', '3102220005', 'proveedor5@example.com', NULL, NULL, NULL, NULL, NULL, 'Roberto Diaz', '3102221005', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `puc`
--

CREATE TABLE `puc` (
  `clase` varchar(1) NOT NULL,
  `descrip_clase` enum('ACTIVO','PASIVO','PATRIMONIO','INGRESOS','GASTOS','COSTOS DE VENTAS','CUENTAS DE PRODUCCION O DE OPERACION') NOT NULL,
  `grupo` varchar(2) NOT NULL,
  `descrip_grupo` varchar(64) NOT NULL,
  `cuenta` varchar(4) NOT NULL,
  `descrip_cuenta` varchar(64) NOT NULL,
  `subcuenta` varchar(6) NOT NULL,
  `descrip_subc` varchar(64) NOT NULL,
  `estado` enum('ACTIVO','INACTIVO') NOT NULL,
  `marca_tiempo` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `puc`
--

INSERT INTO `puc` (`clase`, `descrip_clase`, `grupo`, `descrip_grupo`, `cuenta`, `descrip_cuenta`, `subcuenta`, `descrip_subc`, `estado`, `marca_tiempo`, `autorizado_por`) VALUES
('1', 'ACTIVO', '11', 'Disponible', '1105', 'Caja', '110505', 'Caja general', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('1', 'ACTIVO', '11', 'Disponible', '1110', 'Bancos', '111005', 'Moneda nacional', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('1', 'ACTIVO', '13', 'Deudores', '1305', 'Clientes', '130505', 'Clientes nacionales', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('4', 'INGRESOS', '41', 'Operacionales', '4135', 'Comercio', '413505', 'Venta de productos', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('5', 'GASTOS', '51', 'Operacionales de administracion', '5135', 'Servicios', '513505', 'Servicios generales', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `saldos_iniciales`
--

CREATE TABLE `saldos_iniciales` (
  `id_saldo_inicial` varchar(9) NOT NULL,
  `nit` varchar(11) NOT NULL,
  `fecha_apertura` date NOT NULL,
  `total_debitos` decimal(12,2) DEFAULT 0.00,
  `total_creditos` decimal(12,2) DEFAULT 0.00,
  `estado` enum('ACTIVO','SUSPENDIDO') DEFAULT 'ACTIVO',
  `fecha_registro` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `saldos_iniciales`
--

INSERT INTO `saldos_iniciales` (`id_saldo_inicial`, `nit`, `fecha_apertura`, `total_debitos`, `total_creditos`, `estado`, `fecha_registro`) VALUES
('SAL000001', '901900001', '2026-01-01', 5000000.00, 5000000.00, 'ACTIVO', '2026-11-18 14:23:19'),
('SAL000002', '901900002', '2026-01-01', 3500000.00, 3500000.00, 'ACTIVO', '2026-11-18 14:23:19'),
('SAL000003', '901900003', '2026-01-01', 4200000.00, 4200000.00, 'ACTIVO', '2026-11-18 14:23:19'),
('SAL000004', '901900004', '2026-01-01', 2800000.00, 2800000.00, 'ACTIVO', '2026-11-18 14:23:19'),
('SAL000005', '901900005', '2026-01-01', 6100000.00, 6100000.00, 'ACTIVO', '2026-11-18 14:23:19');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `id_usuario` varchar(9) NOT NULL,
  `nombre` varchar(346) NOT NULL,
  `identificacion` varchar(15) NOT NULL,
  `correo_electronico` varchar(255) NOT NULL,
  `contrasena` varchar(500) NOT NULL,
  `rol` enum('CONTADOR','AUXILIAR','TESORERO','FACTURADOR','ALMACEN','VENDEDORES') NOT NULL,
  `estado` enum('ACTIVO','INACTIVO') DEFAULT 'ACTIVO',
  `marca_tiempo` datetime DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) NOT NULL DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`id_usuario`, `nombre`, `identificacion`, `correo_electronico`, `contrasena`, `rol`, `estado`, `marca_tiempo`, `autorizado_por`) VALUES
('USR000001', 'Daniela Acosta', '700000001', 'usuario1@example.com', '⡥⣻⣹⡥⠰⢁⠁⡴⢞⣜⡭⡈⠺⠣⢯⣹⡜⡤⢛⣪⣸⢌⠽⣾⠶⢹⢝⡻⣁⠵⡇⠛⡬⣸⡦⠘⣬⠻⠢⡶⡧⢱⠫⡹⣀⡅⢊⡠⠓⡲⢊⡚⣋⢲⣱⢆⡁⡼⢬⣅⡀⣈⣴⢼⡢⢱⠣⠑⢡⣱⢂⡒⠗⠿⣄⡙⠅⠺⡀⡤', 'CONTADOR', 'ACTIVO', '2026-11-18 14:23:19', 'USR000001 (AUTO_MIGRACION_ASCON)'),
('USR000002', 'Esteban Mora', '700000002', 'usuario2@example.com', 'CAMBIAR_CLAVE_DE_PRUEBA_2', 'AUXILIAR', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('USR000003', 'Camila Vega', '700000003', 'usuario3@example.com', 'CAMBIAR_CLAVE_DE_PRUEBA_3', 'TESORERO', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('USR000004', 'Santiago Rios', '700000004', 'usuario4@example.com', 'CAMBIAR_CLAVE_DE_PRUEBA_4', 'FACTURADOR', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('USR000005', 'Isabella Cruz', '700000005', 'usuario5@example.com', 'CAMBIAR_CLAVE_DE_PRUEBA_5', 'VENDEDORES', 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios_empresas`
--

CREATE TABLE `usuarios_empresas` (
  `id_usuario_empresa` varchar(9) NOT NULL,
  `id_usuario` varchar(9) NOT NULL,
  `nit` varchar(11) NOT NULL,
  `rol` enum('CONTADOR','AUXILIAR','TESORERO','FACTURADOR','ALMACEN','VENDEDORES') NOT NULL,
  `fecha_de_asignacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `estado` enum('ACTIVO','SUSPENDIDO') DEFAULT 'ACTIVO'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuarios_empresas`
--

INSERT INTO `usuarios_empresas` (`id_usuario_empresa`, `id_usuario`, `nit`, `rol`, `fecha_de_asignacion`, `estado`) VALUES
('UEM000001', 'USR000001', '901900001', 'CONTADOR', '2026-11-18 14:23:19', 'ACTIVO'),
('UEM000002', 'USR000002', '901900002', 'AUXILIAR', '2026-11-18 14:23:19', 'ACTIVO'),
('UEM000003', 'USR000003', '901900003', 'TESORERO', '2026-11-18 14:23:19', 'ACTIVO'),
('UEM000004', 'USR000004', '901900004', 'FACTURADOR', '2026-11-18 14:23:19', 'ACTIVO'),
('UEM000005', 'USR000005', '901900005', 'VENDEDORES', '2026-11-18 14:23:19', 'ACTIVO'),
('UEM000006', 'USR000001', '9007654321', 'CONTADOR', '2026-11-25 00:24:59', 'ACTIVO'),
('UEM000007', 'USR000001', '9002638465', 'CONTADOR', '2026-11-25 00:43:22', 'ACTIVO'),
('UEM000008', 'USR000001', '900765432', 'CONTADOR', '2026-11-25 01:40:09', 'ACTIVO');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `ventas`
--

CREATE TABLE `ventas` (
  `id_venta` varchar(9) NOT NULL,
  `nit_empresa` varchar(11) NOT NULL,
  `id_cliente` varchar(15) NOT NULL,
  `id_vendedor` varchar(15) NOT NULL,
  `subcuenta` varchar(6) DEFAULT NULL,
  `fecha` date DEFAULT NULL,
  `forma_pago` enum('CREDITO','CONTADO') NOT NULL,
  `fecha_vencimiento` date NOT NULL,
  `medio_pago` enum('TRANSFERENCIA','PSE','BRE-B','EFECTIVO') NOT NULL,
  `anticipo_iva` decimal(6,4) DEFAULT NULL,
  `anticipo_ica` decimal(6,4) DEFAULT NULL,
  `aplica_descuento` tinyint(1) DEFAULT 0,
  `descuento` decimal(6,4) DEFAULT NULL,
  `incremento` decimal(6,4) DEFAULT NULL,
  `total_venta` decimal(12,2) NOT NULL,
  `marca_tiempo` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `ventas`
--

INSERT INTO `ventas` (`id_venta`, `nit_empresa`, `id_cliente`, `id_vendedor`, `subcuenta`, `fecha`, `forma_pago`, `fecha_vencimiento`, `medio_pago`, `anticipo_iva`, `anticipo_ica`, `aplica_descuento`, `descuento`, `incremento`, `total_venta`, `marca_tiempo`, `autorizado_por`) VALUES
('VEN000001', '901900001', '1000000001', 'USR000001', '413505', '2026-07-01', 'CONTADO', '2026-07-01', 'TRANSFERENCIA', 0.0000, 0.0000, 0, 0.0000, 0.0000, 142800.00, '2026-11-18 14:23:19', 'datos_prueba'),
('VEN000002', '901900002', '900700001', 'USR000002', '413505', '2026-07-02', 'CREDITO', '2026-08-01', 'PSE', 0.0000, 0.0000, 1, 0.0500, 0.0000, 33915.00, '2026-11-18 14:23:19', 'datos_prueba'),
('VEN000003', '901900003', '1000000003', 'USR000003', '413505', '2026-07-03', 'CONTADO', '2026-07-03', 'BRE-B', 0.0000, 0.0000, 0, 0.0000, 0.0000, 83300.00, '2026-11-18 14:23:19', 'datos_prueba'),
('VEN000004', '901900004', '500000004', 'USR000004', '413505', '2026-07-04', 'CREDITO', '2026-08-03', 'EFECTIVO', 0.0000, 0.0000, 0, 0.0000, 0.0000, 214200.00, '2026-11-18 14:23:19', 'datos_prueba'),
('VEN000005', '901900005', 'AB1234567', 'USR000005', '413505', '2026-07-05', 'CONTADO', '2026-07-05', 'TRANSFERENCIA', 0.0000, 0.0000, 1, 0.1000, 0.0000, 23562.00, '2026-11-18 14:23:19', 'datos_prueba');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `venta_producto_servicio`
--

CREATE TABLE `venta_producto_servicio` (
  `codigo_item` varchar(9) NOT NULL,
  `nombre_pro_ser` varchar(346) NOT NULL,
  `descripcion_pro_ser` text DEFAULT NULL,
  `tipo` enum('PRODUCTO','SERVICIO') NOT NULL,
  `subcuenta` varchar(6) DEFAULT NULL,
  `precio_cuanto_costo` decimal(10,2) NOT NULL,
  `aplica_descuento` tinyint(1) DEFAULT 0,
  `descuento` decimal(6,4) DEFAULT NULL,
  `total` decimal(12,2) DEFAULT NULL,
  `precio_venta` decimal(12,2) NOT NULL,
  `estado` enum('ACTIVO','INACTIVO') DEFAULT NULL,
  `marca_tiempo` timestamp NOT NULL DEFAULT current_timestamp(),
  `autorizado_por` varchar(346) DEFAULT 'sistema'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `venta_producto_servicio`
--

INSERT INTO `venta_producto_servicio` (`codigo_item`, `nombre_pro_ser`, `descripcion_pro_ser`, `tipo`, `subcuenta`, `precio_cuanto_costo`, `aplica_descuento`, `descuento`, `total`, `precio_venta`, `estado`, `marca_tiempo`, `autorizado_por`) VALUES
('VPS000001', 'Paquete contable basico', 'Servicio mensual de contabilidad', 'SERVICIO', '413505', 120000.00, 0, 0.0000, 142800.00, 142800.00, 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('VPS000002', 'Mouse inalambrico', 'Mouse USB inalambrico', 'PRODUCTO', '413505', 25000.00, 1, 0.0500, 33915.00, 35700.00, 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('VPS000003', 'Teclado mecanico', 'Teclado para oficina', 'PRODUCTO', '413505', 70000.00, 0, 0.0000, 83300.00, 83300.00, 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('VPS000004', 'Consultoria financiera', 'Asesoria financiera por hora', 'SERVICIO', '413505', 180000.00, 0, 0.0000, 214200.00, 214200.00, 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba'),
('VPS000005', 'Memoria USB 64GB', 'Memoria USB de almacenamiento', 'PRODUCTO', '413505', 22000.00, 1, 0.1000, 23562.00, 26180.00, 'ACTIVO', '2026-11-18 14:23:19', 'datos_prueba');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `clasificacion_mipyme`
--
ALTER TABLE `clasificacion_mipyme`
  ADD PRIMARY KEY (`id_clasificacion`);

--
-- Indices de la tabla `clientes`
--
ALTER TABLE `clientes`
  ADD PRIMARY KEY (`numero_identificacion`);

--
-- Indices de la tabla `compras`
--
ALTER TABLE `compras`
  ADD PRIMARY KEY (`id_compra`),
  ADD KEY `fk_compras_empresa` (`nit_empresa`),
  ADD KEY `fk_compras_proveedor` (`proveedor_documento`),
  ADD KEY `fk_compras_puc_subcuenta` (`subcuenta`);

--
-- Indices de la tabla `compra_productos_servicios`
--
ALTER TABLE `compra_productos_servicios`
  ADD PRIMARY KEY (`id_codigo_item`),
  ADD KEY `fk_producto_proveedor` (`proveedor_documento`),
  ADD KEY `fk_producto_puc_subcuenta` (`subcuenta`);

--
-- Indices de la tabla `detalles_saldos_iniciales`
--
ALTER TABLE `detalles_saldos_iniciales`
  ADD PRIMARY KEY (`id_detalle`),
  ADD KEY `fk_detalles_saldos_iniciales` (`id_saldo_inicial`);

--
-- Indices de la tabla `elementos_factura_compra`
--
ALTER TABLE `elementos_factura_compra`
  ADD PRIMARY KEY (`id_elemento_factura`),
  ADD KEY `fk_elementosfactura_compra` (`id_compra`),
  ADD KEY `fk_elementosfactura_proveedor` (`proveedor_documento`),
  ADD KEY `fk_elementosfactura_subcuenta` (`subcuenta`),
  ADD KEY `fk_elementosfactura_pro_ser` (`id_codigo_item`);

--
-- Indices de la tabla `elementos_factura_venta`
--
ALTER TABLE `elementos_factura_venta`
  ADD PRIMARY KEY (`id_elemento`),
  ADD KEY `fk_elementosventa_ventas` (`id_venta`),
  ADD KEY `fk_elementosventa_vroductos` (`codigo_item`);

--
-- Indices de la tabla `empresas`
--
ALTER TABLE `empresas`
  ADD PRIMARY KEY (`nit`),
  ADD KEY `fk_empresas_clasificacion` (`id_clasificacion`);

--
-- Indices de la tabla `notas_contables`
--
ALTER TABLE `notas_contables`
  ADD PRIMARY KEY (`id_nota`),
  ADD KEY `fk_notas_ventas` (`id_venta`),
  ADD KEY `fk_notas_compras` (`id_compra`);

--
-- Indices de la tabla `proveedores`
--
ALTER TABLE `proveedores`
  ADD PRIMARY KEY (`numero_documento`);

--
-- Indices de la tabla `puc`
--
ALTER TABLE `puc`
  ADD PRIMARY KEY (`subcuenta`);

--
-- Indices de la tabla `saldos_iniciales`
--
ALTER TABLE `saldos_iniciales`
  ADD PRIMARY KEY (`id_saldo_inicial`),
  ADD KEY `fk_saldos_nit` (`nit`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id_usuario`);

--
-- Indices de la tabla `usuarios_empresas`
--
ALTER TABLE `usuarios_empresas`
  ADD PRIMARY KEY (`id_usuario_empresa`),
  ADD KEY `fk_usuarios_empresas_usuario` (`id_usuario`),
  ADD KEY `fk_usuarios_empresas_nit` (`nit`);

--
-- Indices de la tabla `ventas`
--
ALTER TABLE `ventas`
  ADD PRIMARY KEY (`id_venta`),
  ADD KEY `fk_ventas_empresa` (`nit_empresa`),
  ADD KEY `fk_ventas_clientes` (`id_cliente`),
  ADD KEY `fk_ventas_usuarios` (`id_vendedor`),
  ADD KEY `fk_ventas_puc` (`subcuenta`);

--
-- Indices de la tabla `venta_producto_servicio`
--
ALTER TABLE `venta_producto_servicio`
  ADD PRIMARY KEY (`codigo_item`),
  ADD KEY `fk_pro_ser_puc` (`subcuenta`);

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `compras`
--
ALTER TABLE `compras`
  ADD CONSTRAINT `fk_compras_empresa` FOREIGN KEY (`nit_empresa`) REFERENCES `empresas` (`nit`),
  ADD CONSTRAINT `fk_compras_proveedor` FOREIGN KEY (`proveedor_documento`) REFERENCES `proveedores` (`numero_documento`),
  ADD CONSTRAINT `fk_compras_puc_subcuenta` FOREIGN KEY (`subcuenta`) REFERENCES `puc` (`subcuenta`);

--
-- Filtros para la tabla `compra_productos_servicios`
--
ALTER TABLE `compra_productos_servicios`
  ADD CONSTRAINT `fk_producto_proveedor` FOREIGN KEY (`proveedor_documento`) REFERENCES `proveedores` (`numero_documento`),
  ADD CONSTRAINT `fk_producto_puc_subcuenta` FOREIGN KEY (`subcuenta`) REFERENCES `puc` (`subcuenta`);

--
-- Filtros para la tabla `detalles_saldos_iniciales`
--
ALTER TABLE `detalles_saldos_iniciales`
  ADD CONSTRAINT `fk_detalles_saldos_iniciales` FOREIGN KEY (`id_saldo_inicial`) REFERENCES `saldos_iniciales` (`id_saldo_inicial`);

--
-- Filtros para la tabla `elementos_factura_compra`
--
ALTER TABLE `elementos_factura_compra`
  ADD CONSTRAINT `fk_elementosfactura_compra` FOREIGN KEY (`id_compra`) REFERENCES `compras` (`id_compra`),
  ADD CONSTRAINT `fk_elementosfactura_pro_ser` FOREIGN KEY (`id_codigo_item`) REFERENCES `compra_productos_servicios` (`id_codigo_item`),
  ADD CONSTRAINT `fk_elementosfactura_proveedor` FOREIGN KEY (`proveedor_documento`) REFERENCES `proveedores` (`numero_documento`),
  ADD CONSTRAINT `fk_elementosfactura_subcuenta` FOREIGN KEY (`subcuenta`) REFERENCES `puc` (`subcuenta`);

--
-- Filtros para la tabla `elementos_factura_venta`
--
ALTER TABLE `elementos_factura_venta`
  ADD CONSTRAINT `fk_elementosventa_ventas` FOREIGN KEY (`id_venta`) REFERENCES `ventas` (`id_venta`),
  ADD CONSTRAINT `fk_elementosventa_vroductos` FOREIGN KEY (`codigo_item`) REFERENCES `venta_producto_servicio` (`codigo_item`);

--
-- Filtros para la tabla `empresas`
--
ALTER TABLE `empresas`
  ADD CONSTRAINT `fk_empresas_clasificacion` FOREIGN KEY (`id_clasificacion`) REFERENCES `clasificacion_mipyme` (`id_clasificacion`);

--
-- Filtros para la tabla `notas_contables`
--
ALTER TABLE `notas_contables`
  ADD CONSTRAINT `fk_notas_compras` FOREIGN KEY (`id_compra`) REFERENCES `compras` (`id_compra`),
  ADD CONSTRAINT `fk_notas_ventas` FOREIGN KEY (`id_venta`) REFERENCES `ventas` (`id_venta`);

--
-- Filtros para la tabla `saldos_iniciales`
--
ALTER TABLE `saldos_iniciales`
  ADD CONSTRAINT `fk_saldos_nit` FOREIGN KEY (`nit`) REFERENCES `empresas` (`nit`);

--
-- Filtros para la tabla `usuarios_empresas`
--
ALTER TABLE `usuarios_empresas`
  ADD CONSTRAINT `fk_usuarios_empresas_nit` FOREIGN KEY (`nit`) REFERENCES `empresas` (`nit`),
  ADD CONSTRAINT `fk_usuarios_empresas_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuarios` (`id_usuario`);

--
-- Filtros para la tabla `ventas`
--
ALTER TABLE `ventas`
  ADD CONSTRAINT `fk_ventas_clientes` FOREIGN KEY (`id_cliente`) REFERENCES `clientes` (`numero_identificacion`),
  ADD CONSTRAINT `fk_ventas_empresa` FOREIGN KEY (`nit_empresa`) REFERENCES `empresas` (`nit`),
  ADD CONSTRAINT `fk_ventas_puc` FOREIGN KEY (`subcuenta`) REFERENCES `puc` (`subcuenta`),
  ADD CONSTRAINT `fk_ventas_usuarios` FOREIGN KEY (`id_vendedor`) REFERENCES `usuarios_empresas` (`id_usuario`);

--
-- Filtros para la tabla `venta_producto_servicio`
--
ALTER TABLE `venta_producto_servicio`
  ADD CONSTRAINT `fk_pro_ser_puc` FOREIGN KEY (`subcuenta`) REFERENCES `puc` (`subcuenta`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

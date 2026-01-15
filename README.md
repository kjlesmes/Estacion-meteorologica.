# Estación Meteorológica

## Descripción del Proyecto

Diseño CAD de una estación meteorológica compuesta por una caja de control electrónico y una jaula Stevenson para protección de sensores ambientales.

## Contenido del Repositorio

### Ensamblajes Principales

| Archivo | Descripción |
|---------|-------------|
| WT_Final.SLDASM | Ensamblaje completo de la estación meteorológica |
| Stevensson_Ensamble.SLDASM | Ensamblaje de la jaula Stevenson |
| Caja.SLDASM | Ensamblaje del tablero de control |

### Piezas (SLDPRT)

| Archivo | Descripción |
|---------|-------------|
| Caja.SLDPRT | Cuerpo principal del tablero de control |
| Puerta.SLDPRT | Puerta de acceso al tablero |
| Ventana_Oled.SLDPRT | Ventana para pantalla OLED |
| Stevensson_Base.SLDPRT | Base de la jaula Stevenson |
| Stevensson_Pared.SLDPRT | Paredes laterales de la jaula |
| Stevensson_Patas.SLDPRT | Soportes inferiores de la jaula |
| Stevensson_Pisos.SLDPRT | Pisos internos de la jaula |
| Stevensson_Soporte_Sup.SLDPRT | Soporte superior de la jaula |
| Stevensson_Tapa.SLDPRT | Tapa superior de la jaula |

### Planos Técnicos (SLDDRW)

| Archivo | Descripción |
|---------|-------------|
| 01_Weather_Station.SLDDRW | Plano general de la estación |
| 02_Tablero_Control.SLDDRW | Plano del tablero de control |
| 03_Jaula_Stevensson.SLDDRW | Plano de la jaula Stevenson |
| 04_Caja_Tablero.SLDDRW | Plano de la caja del tablero |
| 05_Puerta_Tablero.SLDDRW | Plano de la puerta |
| 06_Stevensson_Base.SLDDRW | Plano de la base |
| 07_Stevensson_Pared.SLDDRW | Plano de las paredes |
| 08_Stevensson_Patas.SLDDRW | Plano de las patas |
| 09_Stevensson_Pisos.SLDDRW | Plano de los pisos |
| 10_Stevensson_Soporte_Superior.SLDDRW | Plano del soporte superior |
| 11_Stevensson_Tapa.SLDDRW | Plano de la tapa |
| 12_Ventana_Oled.SLDDRW | Plano de la ventana OLED |

## Componentes del Sistema

### Tablero de Control
- Caja principal con puerta de acceso
- Ventana para visualización de pantalla OLED
- Diseño para montaje de componentes electrónicos

### Jaula Stevenson
- Estructura de protección para sensores meteorológicos
- Diseño con paredes perforadas para ventilación pasiva
- Sistema modular: base, paredes, pisos, soportes y tapa
- Protección contra radiación solar directa

## Software Requerido

- SolidWorks 2020 o superior

## Estructura de Archivos

```
Estación Meteorológica/
├── Ensamblajes/
│   ├── WT_Final.SLDASM
│   ├── Stevensson_Ensamble.SLDASM
│   └── Caja.SLDASM
├── Piezas/
│   ├── Caja.SLDPRT
│   ├── Puerta.SLDPRT
│   ├── Ventana_Oled.SLDPRT
│   └── Stevensson_*.SLDPRT
└── Planos/
    └── 01-12_*.SLDDRW
```

## Notas Técnicas

- Los archivos con prefijo "Copia de" corresponden a versiones de trabajo
- Los planos están numerados secuencialmente del 01 al 12
- El ensamblaje principal (WT_Final) contiene todas las piezas y subensamblajes

## Licencia
Ing. Karen lesmes
Todos los derechos reservados.

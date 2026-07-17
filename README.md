# 📦 Auditoría de Inventario en Python

## Descripción

Este proyecto implementa un sistema básico de auditoría de inventario en **Python**. El programa revisa el stock actual de cada artículo, lo compara con el stock mínimo requerido y calcula automáticamente la cantidad exacta que debe solicitarse para su reabastecimiento.

## Características

* Matriz con información de los artículos.
* Función para calcular la cantidad de reabastecimiento.
* Comparación entre el stock actual y el stock mínimo.
* Generación de una lista de pedidos con la cantidad necesaria de cada artículo.

## Estructura de la matriz

Cada artículo se almacena con la siguiente estructura:

```text
[Código, Nombre, Stock Actual, Stock Mínimo]
```

### Ejemplo

```python
inventario = [
    [101, "Teclado", 8, 15],
    [102, "Mouse", 20, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 5, 5],
    [105, "Memoria USB", 12, 20]
]
```

## Requisitos

* Python 3.x

## Cómo ejecutar el programa

1. Clona este repositorio:

```bash
git clone https://github.com/tu-usuario/auditoria-inventario.git
```

2. Entra al directorio del proyecto:

```bash
cd auditoria-inventario
```

3. Ejecuta el programa:

```bash
python inventario.py
```

## Salida esperada

```text
===== LISTA DE PEDIDOS =====
Artículo: Teclado
Cantidad a pedir: 7

Artículo: Mouse
Cantidad a pedir: 0

Artículo: Monitor
Cantidad a pedir: 5

Artículo: Impresora
Cantidad a pedir: 0

Artículo: Memoria USB
Cantidad a pedir: 8
```

## Tecnologías utilizadas

* Python 3

## Autor

Desarrollado como práctica de programación en Python para la gestión y auditoría de inventarios.

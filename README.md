# 🌍 Gestión de Datos de Países

Aplicación de consola desarrollada en Python para gestionar información
sobre países. Permite agregar, actualizar, buscar, filtrar, ordenar
y obtener estadísticas a partir de un dataset en formato CSV.

Trabajo Práctico Integrador — Programación 1  
Tecnicatura Universitaria en Programación — UTN

---

## Integrantes

| Nombre completo | Comisión |
|---|---|
| Sofía Sachetti | 7 |

---

## Requisitos

- Python 3.x
- No requiere librerías externas

---

## Estructura del proyecto
````
tpi-paises/
├── main.py        # Código fuente principal
├── paises.csv     # Dataset base de países
└── README.md      # Este archivo
````

---

## Cómo ejecutar el programa

1. Clonar o descargar el repositorio
2. Abrir una terminal en la carpeta del proyecto
3. Ejecutar el siguiente comando:
````
python main.py
````
El programa cargará automáticamente el archivo `paises.csv`. Si no existe,
lo creará vacío y podrás comenzar a agregar países desde el menú.

---

## Funcionalidades

### 1. Agregar país
Permite ingresar un nuevo país con sus cuatro datos obligatorios:
nombre, continente, población y superficie.
No se permiten campos vacíos ni valores numéricos inválidos.
No se permiten países duplicados.

**Ejemplo:**
````
Nombre del país: Uruguay
Continente: América
Población: 3554915
Superficie (km²): 176215

País 'Uruguay' agregado correctamente.
````

### 2. Actualizar país
Busca un país por nombre exacto y permite modificar
su población y superficie. Presionando Enter sin escribir nada
se mantiene el valor actual.

**Ejemplo:**
````
Nombre del país a actualizar: Chile
Datos actuales de Chile:
Población : 19458310
Superficie: 756102 km²

Nueva población (Enter para no modificar): 20000000
Nueva superficie en km² (Enter para no modificar):

Datos de 'Chile' actualizados correctamente.
````

### 3. Buscar por nombre
Busca países cuyo nombre contenga el texto ingresado.
La búsqueda es parcial y no distingue mayúsculas ni tildes.

**Ejemplo:**
````
Ingrese el nombre o parte del nombre a buscar: ar

2 resultado/s encontrado/s:

Nombre    : Argentina
Continente: América
Población : 45376763
Superficie: 2780400 km²

Nombre    : Bulgaria
Continente: Europa
Población : 6520314
Superficie: 110879 km²
````

### 4. Filtrar países
Submenú con tres opciones de filtrado:

- **Por continente:** muestra todos los países del continente indicado.
No distingue mayúsculas ni tildes (se puede escribir "America" o "América").
- **Por rango de población:** muestra países cuya población esté
entre un mínimo y un máximo ingresados.
- **Por rango de superficie:** muestra países cuya superficie esté
entre un mínimo y un máximo ingresados.

**Ejemplo de filtro por continente:**
````
Ingrese el continente a filtrar: America

1 país/es encontrado/s en America:
Nombre    : Argentina
Continente: América
Población : 45376763
Superficie: 2780400 km²
````

### 5. Ordenar países
Permite ordenar la lista completa por nombre, población o superficie,
en dirección ascendente o descendente.
No modifica el archivo CSV, solo muestra el resultado en pantalla.

**Ejemplo:**
````
Criterios de ordenamiento:
1- Nombre
2- Población
3- Superficie

Elegí una opción (1/2/3): 2

Dirección:
1- Ascendente
2- Descendente

Elegí una opción (1/2): 2

Países ordenados por población (descendente):
Nombre    : China
Continente: Asia
Población : 1411778724
Superficie: 9596960 km²
````

### 6. Ver estadísticas
Muestra los siguientes indicadores calculados sobre el dataset completo:

- País con mayor y menor población
- Promedio de población
- País con mayor y menor superficie
- Promedio de superficie
- Cantidad de países por continente

---

## Formato del archivo CSV

El archivo `paises.csv` debe tener el siguiente formato:
````
nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
Japón,125800000,377975,Asia
````
- La primera línea debe ser siempre el encabezado
- Los campos numéricos deben ser enteros positivos
- No se permiten campos vacíos

---

## Video demostrativo

[Trabajo Práctico Integrador - Programación](https://youtu.be/Dtu4lqEoN7U)

## Documentación en PDF

[TPI Programación - Marco Teórico](https://drive.google.com/file/d/1V9D0zuJr6NCtQ3qtUvoAUwMhy4NDByxh/view?usp=sharing)

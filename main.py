'''
Trabajo Práctico Integrador - Programación I
Gestión de Datos de Países en Python: filtros, ordenamientos y estadísticas 
Tecnicatura Universitaria en Programación a Distancia - Universidad Tecnológica Nacional
Grupo 167
Alumnos: Sofía Sachetti - 
Comisión 7
'''

'''
----- FUNCIONES AUXILIARES -----
En este bloque se desarrollan las funciones auxiliares:
- leer_archivo() -> lee el archivo CSV y devuelve sus lineas como lista de diccionarios. 
Si el archivo no existe, lo crea llamando a la función escribir_archivo().
- escribir_archivo() -> va a ser utilizada para cuando se agreguen datos y haga que reescribir el archivo CSV.
Ambas funciones toman como parámetro la ruta del archivo en formato string (ej: "paises.csv")
'''

def leer_archivo(ruta_archivo):
    # Bloque try para abrir el archivo en formato lectura
    try:
        with open (ruta_archivo, "r") as archivo:
            lineas = archivo.readlines() # Se leen las líneas con readlines() y se las almacena en una variable.
        return lineas
    # Con este bloque except se detecta error por si el archivo no está. Llama a la opción escribir archivo para crearlo.
    except FileNotFoundError: 
        print(f"Aviso: No se econtró '{ruta_archivo}'. Se creará uno nuevo.\n")
        escribir_archivo(ruta_archivo, ["nombre,poblacion,superficie,continente\n"])
    # Con este otro bloque except se maneja cualquier error inesperado que pueda surgir.
    except Exception as error:
        print(f"Error inesperado al leer el archivo: {error}")


def escribir_archivo(ruta_archivo, lineas):
    # Bloque try para abrir el archivo en modo escritura.
    try:
        with open(ruta_archivo, "w") as archivo:
            archivo.writelines(lineas) # Reescribe todo el archivo.
    # Bloque except para manejar cualquier error inesperado. 
    except Exception as error:
        print(f"Error al escribir el archivo: {error}")


'''
Funciones auxiliares para los datos.
- convertir_fila() -> va a convertir una linea del csv en un diccionario con loss tipos de datos correctos.
Retorna el diccionario o None si la fila es inválida.
- cargar_paises() -> usa la funcion de leer_archivo() para obtener las lineas del csv.
Construye la lista de diccionarios utilizando convertir_fila(). 
Retorna la lista de diccionarios con los datos.
- guardar_paises() ->  va a convertir la lista de diccionarios y las guarda en el csv.
- mostrar_lista() -> formatea los datos de la lista de paises para mostrarlos por consola
- quitar_tildes() -> si tenemos datos almacenados con tildes, como por ej "América", no lo va a tomar desde la consola. 
Esta funcion normaliza los datos para cuando se los esta comparando
'''

def convertir_fila(linea, numero_fila):
    try:
        campos = linea.split(",") # Va a tomar la linea y la va a separar por comas
        
        # verifico que la linea tenga 4 campos (nombre, poblacion, superficie y continente)
        if len(campos) != 4:
            print(f"Aviso: Fila {numero_fila} omitida - se esperaban 4 campos, se obtuvieron {len(campos)}.")
            return None
        
        # Desestructuro el array de campos en variables. strip() para sacar cualquier espacio que pueda haber.
        nombre = campos[0].strip()
        poblacion = int(campos[1].strip())  # poblacion y superficie se guardan como numeros
        superficie = int(campos[2].strip())
        continente = campos[3].strip() 
        
        # Verifico que ningún campo esté vacío
        if not nombre or not poblacion or not superficie or not continente:
            print(f"Aviso: fila {numero_fila} omitida por tener campos vacíos.")
            return None
        
        # Si los numeros no son los correctos (p.ej.: son negativos) se avisa
        if poblacion <= 0 or superficie <= 0:
            print(f"Aviso: fila {numero_fila} omitida — población y superficie deben ser mayores a 0.")
            return None
        
        # Retorna todos los campos estructurados en formato de diccionario
        return {
            "nombre": nombre,
            "poblacion": poblacion,
            "superficie": superficie,
            "continente": continente
        }
    
    # Bloque except que maneja cualquier error de valores que pueda haber
    except ValueError:
        print(f"Aviso: fila {numero_fila} omitida — población o superficie no son números válidos.")
        return None
    
    # Bloque except para manejar cualquier error inesperado. 
    except Exception as error:
        print(f"Error al escribir el archivo: {error}")


def cargar_paises(ruta_archivo):
    paises = []  # Inicializo la lista de paises
    lineas = leer_archivo(ruta_archivo)  # Leo el archivo con la función auxiliar
    
    # Verifico si está vacío: si solo tiene la línea del encabezado, no hay paises para hacer la carga
    if len(lineas) < 2:
        print("No hay países cargados en el archivo.")
        return paises
    
    # Con un bucle for se recorren las líneas. Se saltea la primea que es el encabezado.
    for numero_fila, linea in enumerate(lineas[1:], start=2):
        linea = linea.strip()

        if not linea:  # Si hay una linea vacia, continua con la próxima
            continue
        
        # Utiliza auxiliar para convertir a diccionario
        pais = convertir_fila(linea, numero_fila)

        if pais is not None:  # Si el resultado es diferente a None, se agrega el pais a la lista de paises
            paises.append(pais)

    return paises


def guardar_paises(paises, ruta_archivo):
    lineas = ["nombre,poblacion,superficie,continente\n"]
    for pais in paises:
        linea = f"{pais['nombre']},{pais['poblacion']},{pais['superficie']},{pais['continente']}\n"
        lineas.append(linea)

    escribir_archivo(ruta_archivo, lineas)


def mostrar_lista(paises):
    for pais in paises:
        print(f"Nombre    : {pais['nombre']}")
        print(f"Continente: {pais['continente']}")
        print(f"Población : {pais['poblacion']}")
        print(f"Superficie: {pais['superficie']} km²")
        # Separador para los paises
        print("  " + "-" * 30)


def quitar_tildes(texto):
    texto = texto.replace("á", "a").replace("Á", "A")
    texto = texto.replace("é", "e").replace("É", "E")
    texto = texto.replace("í", "i").replace("Í", "I")
    texto = texto.replace("ó", "o").replace("Ó", "O")
    texto = texto.replace("ú", "u").replace("Ú", "U")
    return texto


'''
Funciones auxiliares para ordenmiento: estas funciones sirven para utilizar como parametro del ordenamiento
- obtener_nombre()
- obtener_poblacion()
- obtener_superficie()
'''

def obtener_nombre(pais):
    return pais["nombre"]


def obtener_poblacion(pais):
    return pais["poblacion"]


def obtener_superficie(pais):
    return pais["superficie"]



'''
FUNCIONES DE OPERACIONES
Estas serían las funciones principales que manejan las operaciones del menú de incio
1- agregar_pais() -> le permite al usuario los datos del nuevo pais, hace las validaciones y guarda los cambios en el csv.
2- actualizar_pais() -> permite editar la cantida de la población o de la superficie
3- buscar_por_nombre() -> busca un pais por su nombre, con coincidencia parcial o exacta
4- FILTRAR: son tres funciones diferentes, dependiendo del parametro de filtro. Dentro del menu en la opcion 4 se van a permitir tener tres opciones mas.
Dependiendo de lo que elija el usuario, se ejecutan:
        - filtrar_por_contienente() -> devuelve todos los paises de un mismo continente
        - filtrar_por_poblacion() -> toma una poblacion minima y una poblacion maxima, devuelve paises que esten dentro de ese rango
        - filtrar_por_superficie() -> toma sup minima y maxima, devuelve los paises dentro de ese rango
5- ordenar_paises() -> le solicita al usuario el criterio por el cual quiere ordenar y devuelve el resultado. No modfica el cvs original, solo imprime
6- mostrar_estadisticas() -> Carga la lista de países y calcula los siguientes indicadores:
    - País con mayor y menor población
    - Promedio de población
    - País con mayor y menor superficie
    - Promedio de superficie
    - Cantidad de países por continente
'''

# ----------------------- AGREGAR PAIS ---------------------

def agregar_pais(ruta_archivo):
    print("\n----- AGREGAR PAÍS -----")
    
    paises = cargar_paises(ruta_archivo)  # Se almacenan todos los paises en una variable
    
    # Se le pide le nombre al usuario
    nombre = input("Ingrese el nombre del país: ").strip().lower()
    if not nombre: # Si el nombre no está, avisa
        print("Error: el nombre del país no puede estar vacío.")
        return
    
    # Recorre la lista de paisespara verificar que no haya duplicados
    for pais in paises:
        if pais["nombre"].lower() == nombre.lower():
            print(f"Error: ya existe un país llamado '{pais['nombre']}'.")
            return
    
    # Pide al usuario que ingrese el continente, y se verifica que este completo
    continente = input("Continente: ").strip().lower()
    if not continente:
        print("Error: el continente no puede estar vacío.")
        return

    # Se le pide al usuario que ingrese la poblacion, ingresa como un string
    poblacion_str = input("Población: ").strip()
    if not poblacion_str:
        print("Error: la población no puede estar vacía.")
        return
    
    # Bloque try para hacer las verificaciones de numeros
    try:
        poblacion = int(poblacion_str)  # Paso els tring a a int
        if poblacion <= 0:  # Si el numero es 0 o negativo lanza error
            print("Error: la población debe ser un número entero mayor a 0.")
            return
    except ValueError: 
        print("Error: la población debe ser un número entero válido.")
        return

    # Con la superficie se hace lo mismo que en población
    superficie_str = input("Superficie (km²): ").strip()
    if not superficie_str:
        print("Error: la superficie no puede estar vacía.")
        return

    try:
        superficie = int(superficie_str)
        if superficie <= 0:
            print("Error: la superficie debe ser un número entero mayor a 0.")
            return
    except ValueError:
        print("Error: la superficie debe ser un número entero válido.")
        return

    # Se genera un diccionario con todos los datos ingresados correctamente
    nuevo_pais = {
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    }

    # Se agrega el nuevo país a la lista completa de paises
    paises.append(nuevo_pais)
    guardar_paises(paises, ruta_archivo)  # Se guarda todo el contenido
    print(f"\nPaís '{nombre}' agregado correctamente.")


# ----------------------- ACTUALIZAR PAIS ---------------------

def actualizar_pais(ruta_archivo):
    print("\n----- ACTUALIZAR PAÍS -----")

    paises = cargar_paises(ruta_archivo)  # Traigo toda la lista de paises

    # Pido al usuario el nombre del pais a buscar.
    nombre_buscado = input("Nombre del país a actualizar: ").strip()
    if not nombre_buscado:  # Si el nombre esta vacio, aviso
        print("Error: el nombre no puede estar vacío.")
        return

    # Con bucle for recorro la lista de paises y comparo con el nombre a buscar
    pais_encontrado = None
    for pais in paises:
        if pais["nombre"].lower() == nombre_buscado.lower():
            pais_encontrado = pais
            break

    if pais_encontrado is None:  # Si no encuentra el pais, da aviso
        print(f"No se encontró ningún país llamado '{nombre_buscado}'.")
        return

    # Se imprimen por consola los datos actuales del país
    print(f"\nDatos actuales de {pais_encontrado['nombre']}:")
    print(f"  Población : {pais_encontrado['poblacion']}")
    print(f"  Superficie: {pais_encontrado['superficie']} km²")

    # Se pide al usuario la nueva cantidad. Si no quiere modificar eso, sola da enter.
    nueva_poblacion_str = input("\nNueva población (Enter para no modificar): ").strip()
    
    if nueva_poblacion_str:  # Si el usuario sí ingresó datos nuevos
        try:
            nueva_poblacion = int(nueva_poblacion_str)  # Paso a int
            if nueva_poblacion <= 0:  # Verifico que el numero sea valido
                print("Error: la población debe ser mayor a 0.")
                return
            pais_encontrado["poblacion"] = nueva_poblacion  # Si esta todo ok actualizao la población
        except ValueError:  # si surge un error, lo manejo con except
            print("Error: la población debe ser un número entero válido.")
            return

    # Con la superficie se hace lo mismo que con la población
    nueva_superficie_str = input("Nueva superficie en km² (Enter para no modificar): ").strip()
    if nueva_superficie_str:
        try:
            nueva_superficie = int(nueva_superficie_str)
            if nueva_superficie <= 0:
                print("Error: la superficie debe ser mayor a 0.")
                return
            pais_encontrado["superficie"] = nueva_superficie
        except ValueError:
            print("Error: la superficie debe ser un número entero válido.")
            return

    guardar_paises(paises, ruta_archivo)  # Se guardan todos los pasies nuevamente en el archivo csv
    print(f"\nDatos de '{pais_encontrado['nombre']}' actualizados correctamente.")


# ----------------------- BUSCAR PAIS ---------------------

def buscar_por_nombre(ruta_archivo):
    print("\n----- BUSCAR PAÍS POR NOMBRE -----")

    paises = cargar_paises(ruta_archivo)  # Traigo toda la lista de paises de csv

    # Verifico que haya paises cargados antes de buscar, si el csv esta vacio, lo aviso
    if not paises:
        print("No hay países cargados en el sistema.")
        return

    # Le pido al usuario que ingrese el nombre entero o parcial del pais
    texto_buscado = input("Ingrese el nombre o parte del nombre a buscar: ").strip()
    if not texto_buscado:  # si deja el campo vacio le doy aviso
        print("Error: el texto de búsqueda no puede estar vacío.")
        return

    # Recorremos la lista y guardamos los que coincidan parcialmente
    # Esto porque puede pasar que el usuario ingrese "arg" -> podríamos tener 2 coincidencias: "argentina" / "argelia"
    resultados = []
    for pais in paises:
        # Convertimos ambos a minúsculas para ignorar mayúsculas en la comparación
        if quitar_tildes(texto_buscado).lower() in quitar_tildes(pais["nombre"]).lower():  # Se utiliza "in" para realizar las busquedas parciales
            resultados.append(pais)

    if not resultados:  # Si no se encuentran paises, le aviso al ausuario
        print(f"No se encontraron países que coincidan con '{texto_buscado}'.")
        return

    # Mostramos en consola los resultados
    print(f"\n{len(resultados)} resultado/s encontrado/s:\n")
    mostrar_lista(resultados)


# ----------------------- FILTRAR PAISES ---------------------
# Son tres funciones: por continente, por superficie, por poblacion

def filtrar_por_continente(ruta_archivo):
    print("\n----- FILTRAR POR CONTINENTE -----")

    paises = cargar_paises(ruta_archivo)  # Trae todos los datos del csv

    if not paises:  # Si no hay paises cargados da aviso al usaurio
        print("No hay países cargados en el sistema.")
        return

    # Pide el nombre del continente a buscar, verifica que no este vacio
    continente_buscado = input("Ingrese el continente a filtrar: ").strip()
    if not continente_buscado:
        print("Error: el continente no puede estar vacío.")
        return

    # Guardamos los países cuyo continente coincida exactamente con el buscado
    resultados = []
    for pais in paises:  # Se recorre con un bucle for y se compara con el parametro ingresado
        if quitar_tildes(pais["continente"]).lower() == quitar_tildes(continente_buscado).lower():
            resultados.append(pais)

    if not resultados:  # Si no hay resultados le avisa al usuario
        print(f"No se encontraron países en el continente '{continente_buscado}'.")
        return

    # Imprime los resultados formateados
    print(f"\n{len(resultados)} país/es encontrado/s en {continente_buscado}:\n")
    mostrar_lista(resultados)


def filtrar_por_poblacion(ruta_archivo):
    print("\n----- FILTRAR POR RANGO DE POBLACIÓN -----")

    paises = cargar_paises(ruta_archivo)  # Traigo todos los paises

    if not paises:
        print("No hay países cargados en el sistema.")
        return

    # Pedimos y validamos el mínimo
    min_str = input("Población mínima: ").strip()
    if not min_str:
        print("Error: la población mínima no puede estar vacía.")
        return

    try:   # Pasamos a int y verificamos que sea un num valido
        poblacion_min = int(min_str)
        if poblacion_min < 0:
            print("Error: la población mínima no puede ser negativa.")
            return
    except ValueError:
        print("Error: la población mínima debe ser un número entero válido.")
        return

    # Pedimos y validamos el máximo. Mismo porceso que para la poblacion minima
    max_str = input("Población máxima: ").strip()
    if not max_str:
        print("Error: la población máxima no puede estar vacía.")
        return

    try:
        poblacion_max = int(max_str)
        if poblacion_max < 0:
            print("Error: la población máxima no puede ser negativa.")
            return
    except ValueError:
        print("Error: la población máxima debe ser un número entero válido.")
        return

    # Verificamos que el mínimo no puede ser mayor que el máximo
    if poblacion_min > poblacion_max:
        print("Error: la población mínima no puede ser mayor que la máxima.")
        return

    # Filtramos los países cuya población esté dentro del rango con un buce for
    resultados = []
    for pais in paises:
        if poblacion_min <= pais["poblacion"] <= poblacion_max:
            resultados.append(pais)

    if not resultados: # Si no hay resultados le aviso al usuario
        print(f"No se encontraron países con población entre {poblacion_min} y {poblacion_max}.")
        return

    # Imprimo los resultados formateados
    print(f"\n{len(resultados)} país/es encontrado/s en el rango indicado:\n")
    mostrar_lista(resultados)

# Similar a filtrar por poblacion
def filtrar_por_superficie(ruta_archivo):
    print("\n----- FILTRAR POR RANGO DE SUPERFICIE -----")

    paises = cargar_paises(ruta_archivo) # Carga de lista y verificacion

    if not paises:
        print("No hay países cargados en el sistema.")
        return

    # Pedimos y validamos el mínimo
    min_str = input("Superficie mínima (km²): ").strip()
    if not min_str:
        print("Error: la superficie mínima no puede estar vacía.")
        return

    try:
        superficie_min = int(min_str)
        if superficie_min < 0:
            print("Error: la superficie mínima no puede ser negativa.")
            return
    except ValueError:
        print("Error: la superficie mínima debe ser un número entero válido.")
        return

    # Pedimos y validamos el máximo
    max_str = input("Superficie máxima (km²): ").strip()
    if not max_str:
        print("Error: la superficie máxima no puede estar vacía.")
        return

    try:
        superficie_max = int(max_str)
        if superficie_max < 0:
            print("Error: la superficie máxima no puede ser negativa.")
            return
    except ValueError:
        print("Error: la superficie máxima debe ser un número entero válido.")
        return

    # El mínimo no puede ser mayor que el máximo
    if superficie_min > superficie_max:
        print("Error: la superficie mínima no puede ser mayor que la máxima.")
        return

    # Filtramos los países cuya superficie esté dentro del rango
    resultados = []
    for pais in paises:
        if superficie_min <= pais["superficie"] <= superficie_max:
            resultados.append(pais)

    if not resultados:
        print(f"No se encontraron países con superficie entre {superficie_min} y {superficie_max} km².")
        return

    print(f"\n{len(resultados)} país/es encontrado/s en el rango indicado:\n")
    mostrar_lista(resultados)


# ----------------------- ORDENAR PAISES ---------------------

def ordenar_paises(ruta_archivo):
    print("\n--- ORDENAR PAÍSES ---")

    paises = cargar_paises(ruta_archivo)  # Traigo todos los datos del cvs, verifico que no este vacio

    if not paises:
        print("No hay países cargados en el sistema.")
        return

    # Mostramos las opciones de criterio disponibles y le pedimos a usuario que ingrses una
    print("Criterios de ordenamiento:")
    print("1. Nombre")
    print("2. Población")
    print("3. Superficie")

    criterio = input("\nElegí una opción (1/2/3): ").strip()

    # Validamos que la opción ingresada sea una de las tres válidas
    if criterio not in ["1", "2", "3"]:
        print("Error: opción de criterio no válida.")
        return

    # Mostramos las opciones de dirección y verificamos que la opcion sea correcta
    print("\nDirección:")
    print("1. Ascendente")
    print("2. Descendente")

    direccion = input("\nElegí una opción (1/2): ").strip()

    if direccion not in ["1", "2"]:
        print("Error: opción de dirección no válida.")
        return

    # reverse=False es ascendente, reverse=True es descendente
    es_descendente = direccion == "2"

    # Ordenamos según el criterio elegido usando las funciones auxiliares
    if criterio == "1":
        paises_ordenados = sorted(paises, key=obtener_nombre, reverse=es_descendente)
        nombre_criterio = "nombre"
    elif criterio == "2":
        paises_ordenados = sorted(paises, key=obtener_poblacion, reverse=es_descendente)
        nombre_criterio = "población"
    else:
        paises_ordenados = sorted(paises, key=obtener_superficie, reverse=es_descendente)
        nombre_criterio = "superficie"

    # Armamos el texto de dirección para mostrarlo en el encabezado
    nombre_direccion = "descendente" if es_descendente else "ascendente"

    print(f"\nPaíses ordenados por {nombre_criterio} ({nombre_direccion}):\n")
    mostrar_lista(paises_ordenados)


# ------------------------ ESTADISTICAS DE PAISES --------------------

def mostrar_estadisticas(ruta_archivo):
    print("\n--- ESTADÍSTICAS ---")

    paises = cargar_paises(ruta_archivo)  # Traigo los paises del csv y verifico que no este vacio

    if not paises:
        print("No hay países cargados en el sistema.")
        return

    # ----------- estadisticas de poblacion -----------

    # Inicializamos con el primer país para tener un punto de comparación
    pais_mayor_poblacion = paises[0]  # arrancamos desde el primer elemento para tener el punto de cocmparación y a partir de ahi ir ordenando
    pais_menor_poblacion = paises[0]
    suma_poblacion = 0

    for pais in paises:
        # Acumulamos la población para calcular el promedio al final
        suma_poblacion += pais["poblacion"]

        # Si encontramos una población mayor a la del máximo actual, actualizamos
        if pais["poblacion"] > pais_mayor_poblacion["poblacion"]:
            pais_mayor_poblacion = pais

        # Si encontramos una población menor a la del mínimo actual, actualizamos
        if pais["poblacion"] < pais_menor_poblacion["poblacion"]:
            pais_menor_poblacion = pais

    # Dividimos la suma total por la cantidad de países
    # La división es entera ya que estamoa hablando de cantidad de personas, no tendria sentido que sea decimal
    promedio_poblacion = suma_poblacion // len(paises)

    # --------- estadisticas de superficie ----------
    # El desarrollo es muy simalr al de la poblacion

    pais_mayor_superficie = paises[0]
    pais_menor_superficie = paises[0]
    suma_superficie = 0

    for pais in paises:
        suma_superficie += pais["superficie"]

        if pais["superficie"] > pais_mayor_superficie["superficie"]:
            pais_mayor_superficie = pais

        if pais["superficie"] < pais_menor_superficie["superficie"]:
            pais_menor_superficie = pais

    promedio_superficie = suma_superficie // len(paises)

    # ---------- cantidad de paises por contienente ----------

    # Usamos un diccionario donde la clave es el continente y el valor es el conteo
    conteo_continentes = {}

    for pais in paises:
        continente = pais["continente"]

        # Si el continente ya está en el diccionario, sumamos 1
        # Si no está, lo inicializamos en 1
        if continente in conteo_continentes:
            conteo_continentes[continente] += 1
        else:
            conteo_continentes[continente] = 1

    # Formateo de los resultados para imprimir por consola

    print("\n--- Población ---")
    print(f"Mayor población : {pais_mayor_poblacion['nombre']} ({pais_mayor_poblacion['poblacion']})")
    print(f"Menor población : {pais_menor_poblacion['nombre']} ({pais_menor_poblacion['poblacion']})")
    print(f"Promedio        : {promedio_poblacion}")

    print("\n--- Superficie ---")
    print(f"Mayor superficie: {pais_mayor_superficie['nombre']} ({pais_mayor_superficie['superficie']} km²)")
    print(f"Menor superficie: {pais_menor_superficie['nombre']} ({pais_menor_superficie['superficie']} km²)")
    print(f"Promedio        : {promedio_superficie} km²")

    print("\n--- Países por continente ---")
    for continente in conteo_continentes:
        print(f"{continente}: {conteo_continentes[continente]} país/es")



'''
FUNCIONES DE MENU
Al haber opciones que dentro tienen anidado otro menu, se decidio por modularizar el menu.
Hay dos funciones que solamente imprimen el menu:
    mostrar_menu() -> muestar el menu princial
    mostrar_menu_filtros() -> solament eimprime el menu para la opcion 4
Despues hay dos funciones que manejan la lógica de los menues:
    ejecutar_opcion_filtros() -> maneja la logica de las opciones del menu de los filtros en la opcion 4
    ejecutar_opcion() -> maneja la logica de las opciones del menu principal. Retorna un booleano: true para continuar, false para salir
Funcion main() -> maneja todo el programa. Define la ruta del archivo csv y mantiene el bucle del menu hasta que el usuario decide salir
'''

def mostrar_menu():
    print("\n     GESTIÓN DE DATOS DE PAÍSES       ")
    print("╠══════════════════════════════════════╣")
    print("  1. Agregar país")
    print("  2. Actualizar país")
    print("  3. Buscar país por nombre")
    print("  4. Filtrar países")
    print("  5. Ordenar países")
    print("  6. Ver estadísticas")
    print("  0. Salir")


def mostrar_menu_filtros():
    print("\n----- FILTRAR PAÍSES -----")
    print(" 1. Por continente")
    print(" 2. Por rango de población")
    print(" 3. Por rango de superficie")
    print(" 0. Volver al menú principal")


def ejecutar_opcion_filtros(ruta_archivo):
    while True:
        mostrar_menu_filtros()

        opcion = input("\nElegí una opción: ").strip()

        if opcion == "1":
            filtrar_por_continente(ruta_archivo)
        elif opcion == "2":
            filtrar_por_poblacion(ruta_archivo)
        elif opcion == "3":
            filtrar_por_superficie(ruta_archivo)
        elif opcion == "0":
            # Salimos del submenú y volvemos al menú principal
            break
        else:
            print("Error: opción no válida. Ingresá un número entre 0 y 3.")


def ejecutar_opcion(opcion, ruta_archivo):
    if opcion == "1":
        agregar_pais(ruta_archivo)
    elif opcion == "2":
        actualizar_pais(ruta_archivo)
    elif opcion == "3":
        buscar_por_nombre(ruta_archivo)
    elif opcion == "4":
        # Los filtros tienen su propio submenú
        ejecutar_opcion_filtros(ruta_archivo)
    elif opcion == "5":
        ordenar_paises(ruta_archivo)
    elif opcion == "6":
        mostrar_estadisticas(ruta_archivo)
    elif opcion == "0":
        print("\nSaliendo del sistema. ¡Hasta luego!")
        # Devolvemos False para indicarle al bucle principal que debe terminar
        return False
    else:
        print("Error: opción no válida. Ingresá un número entre 0 y 6.")

    # Devolvemos True para indicarle al bucle principal que continúe
    return True


def main():
    ARCHIVO_CSV = "paises.csv"

    # Verificamos que el archivo exista o lo creamos al arrancar
    leer_archivo(ARCHIVO_CSV)

    continuar = True

    while continuar:
        mostrar_menu()
        opcion = input("\nElegí una opción: ").strip()

        # ejecutar_opcion devuelve False cuando el usuario elige salir
        continuar = ejecutar_opcion(opcion, ARCHIVO_CSV)


# Punto de entrada del script
main()
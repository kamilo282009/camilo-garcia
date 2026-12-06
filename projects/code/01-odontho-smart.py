# ============================================================
# ODONTHO SMART
# Sistema automático de rotulado de residuos odontológicos
# ============================================================

# ===---------------------------------------------------------
# 1 - IMPORTACIÓN DE BIBLIOTECAS
# ===---------------------------------------------------------

from datetime import datetime, timedelta
import textwrap 
import csv
import os

# ===---------------------------------------------------------
# 2 - CONFIGURACIÓN DE DATOS
# ===---------------------------------------------------------

# --- Consultorios

consultorios = { 
    "c1": "consultorio_1", 
    "c2": "consultorio_2", 
    "c3": "consultorio_3",
}


# --- Higienistas

higienistas = { 
    "h1": "higienista_1", 
    "h2": "higienista_2", 
    "h3": "higienista_3"
}


# --- Residuos

residuos = { 
    "r1": "carpula_de_vidrio", 
    "r2": "carpula_de_plastico", 
    "r3": "cepillo_de_microbrush" 
}


# --- Vigencia general

vigencia = 7


# --- Nombre del archivo CSV

archivo_historial = "historial_rotulos.csv"


# --- Columnas del archivo CSV

encabezados = [
    "Consultorio",
    "Higienista",
    "Residuo",
    "Fecha_rotulado",
    "Hora_rotulado",
    "Fecha_vencimiento"
]

# --- Diseño visual de consola

ancho = 60
sep = "─"*60
sep_doble = "═"*60


# ===---------------------------------------------------------
# 3 - DEFINICIÓN DE FUNCIONES
# ===---------------------------------------------------------

# --- Funciones generales

def mostrar_bienvenida():

    limpiar_consola()
    print(sep_doble)
    print("ODONTHO SMART".center(ancho))
    print("Sistema automático de rotulado de residuos".center(ancho))
    print(sep_doble)

    print(" Bienvenido a ODONTHO SMART ".center(60,"─") + "\n"*2)

def enter():
    
    continua = input("Presione ENTER para continuar.")
    while continua != "":
        print("Por favor, no ingrese ningun dato.")
        continua = ""
        enter()

def limpiar_consola():
    
    os.system("cls" if os.name == "nt" else "clear")

def salir():
    
    print(f"\n{sep_doble}")
    print("\nPrograma finalizado. Gracias por utilizar ODONTHO SMART")
    print(f"\n{sep_doble}")
    exit()
    
def mostrar_menu():

    def menu_principal():
        
        print("\n│ Menú principal", end="")
        print(textwrap.dedent("""
            │ 
            │ 1. Generar rótulo
            │ 2. Consultar historial
            │ 3. Salir
        """))

    menu_principal()

    while True:

        opcion = input("Seleccione una opción: ").strip().lower()
        opcion = opcion.replace(".","").replace(",","").replace(" ","")

        if opcion in ("1","generar","rotulo","rótulo","generarrotulo","generarrótulo"):
            limpiar_consola()
            return "generar"
        
        elif opcion in ("2","consultar","historial","consultarhistorial"):
            limpiar_consola()
            return "historial"
        
        elif opcion in ("3","salir"):
            
            def confir():
                
                confirmacion = input("¿Está seguro que desea salir? (si/no): ").strip().lower()
                confirmacion = confirmacion.replace(".","").replace(",","").replace(" ","")
                
                if confirmacion in ("s","si","sí"):
                    return salir()
                elif confirmacion in ("n","no"):
                    print("Regresando al menú principal.")
                    enter()
                    limpiar_consola()
                    menu_principal()
                else:
                    print("Respuesta no válida, por favor intentelo de nuevo.")
                    limpiar_consola()
                    confir()  
            
            confir()
            
        else:
            
            print("Opción no válida. Intente nuevamente.")
            enter()
            limpiar_consola()
            menu_principal()

# --- Funciones de selección

def seleccionar_consultorio():

    print(textwrap.dedent("""
        │ Seleccione el consultorio:
        │
        │ c1: Consultorio 1
        │ c2: Consultorio 2
        │ c3: Consultorio 3
    """))

    seleccion = input("Seleccione su consultorio: ").strip().lower()

    while True:
        
        seleccion = seleccion.replace(".","").replace(",","").replace(" ","")

        if seleccion in ("c1", "1", "consultorio1"):
            print(f"\n{sep}\nConsultorio 1\n{sep}")
            enter()
            limpiar_consola()
            return consultorios["c1"]
        elif seleccion in ("c2", "2", "consultorio2"):
            print(f"\n{sep}\nConsultorio 2\n{sep}")
            enter()
            limpiar_consola()
            return consultorios["c2"]
        elif seleccion in ("c3", "3", "consultorio3"):
            print(f"\n{sep}\nConsultorio 3\n{sep}")
            enter()
            limpiar_consola()
            return consultorios["c3"]
        elif seleccion in ("menu", "menú"):
            limpiar_consola()
            mostrar_menu()
            return None
        else:
            print("Consultorio no válido. Intente nuevamente.")
            enter()
            limpiar_consola()
            return seleccionar_consultorio()

def seleccionar_higienista():

    print(textwrap.dedent("""
        │ Seleccione el higienista:
        │
        │ h1: Higienista 1
        │ h2: Higienista 2
        │ h3: Higienista 3
    """))

    seleccion = input("Seleccione su higienista: ").strip().lower()

    while True:
        
        seleccion = seleccion.replace(".","").replace(",","").replace(" ","")
        
        if seleccion in ("h1", "1", "higienista1"):
            print(f"\n{sep}\nHigienista 1\n{sep}")
            enter()
            limpiar_consola()
            return higienistas["h1"]
        elif seleccion in ("h2", "2", "higienista2"):
            print(f"\n{sep}\nHigienista 2\n{sep}")
            enter()
            limpiar_consola()
            return higienistas["h2"]
        elif seleccion in ("h3", "3", "higienista3"):
            print(f"\n{sep}\nHigienista 3\n{sep}")
            enter()
            limpiar_consola()
            return higienistas["h3"]
        elif seleccion in ("menu", "menú"):
            limpiar_consola()
            mostrar_menu()
            return None 
        else:
            print("Higienista no válido. Intente nuevamente.")
            enter()
            limpiar_consola()
            return seleccionar_higienista() 

def seleccionar_residuo():

    print(textwrap.dedent("""
        │ Seleccione el residuo:
        │
        │ r1: Carpula de vidrio
        │ r2: Carpula de plástico
        │ r3: Cepillo de microbrush
    """))

    seleccion = input("Seleccione su residuo: ").strip().lower()

    while True:
        
        seleccion = seleccion.replace(".","").replace(",","").replace(" ","")

        if seleccion in ("r1", "1", "vidrio", "carpuladevidrio"):
            print(f"\n{sep}\nCarpula de vidrio\n{sep}")
            enter()
            limpiar_consola()
            return residuos["r1"]
        elif seleccion in ("r2", "2", "plastico", "plástico", "carpuladeplastico", "carpuladeplástico"):
            print(f"\n{sep}\nCarpula de plástico\n{sep}")
            enter()
            limpiar_consola()
            return residuos["r2"]
        elif seleccion in ("r3", "3", "microbrush", "cepillo", "cepillodemicrobrush"):
            print(f"\n{sep}\nCepillo de microbrush\n{sep}")
            enter()
            limpiar_consola()
            return residuos["r3"]
        elif seleccion in ("menu", "menú"):
            limpiar_consola()
            mostrar_menu()
            return None
        else:
            print("Residuo no válido. Intente nuevamente.")
            enter()
            limpiar_consola()
            return seleccionar_residuo() 


# --- Funciones de fechas

def obtener_fecha_hora():

    fecha_hora_actual = datetime.now()
    return fecha_hora_actual

def calcular_vencimiento(fecha_rotulado):

    fecha_vencimiento = fecha_rotulado + timedelta(days=vigencia)
    return fecha_vencimiento


# --- Funciones de visualización

def mostrar_rotulo(consultorio, higienista, residuo, fecha_rotulado, fecha_vencimiento):
    
    fecha_rotulado_formateada = fecha_rotulado.strftime("%d/%m/%Y")
    hora_rotulado_formateada = fecha_rotulado.strftime("%H:%M")
    fecha_vencimiento_formateada = fecha_vencimiento.strftime("%d/%m/%Y")

    consultorio_visible = consultorio.replace("_", " ").capitalize()
    higienista_visible = higienista.replace("_", " ").capitalize()
    residuo_visible = residuo.replace("_", " ").capitalize()

    rotulo = f"""
        {" RÓTULO GENERADO ".center(60,"━")}

        Consultorio   · {consultorio_visible}
        Higienista    · {higienista_visible}
        Residuo       · {residuo_visible}

        Rotulado      · {fecha_rotulado_formateada}  |  {hora_rotulado_formateada}
        Vencimiento   · {fecha_vencimiento_formateada}

        {"━"*60}
    """
    print("\n"*2 + f"{textwrap.dedent(rotulo).strip()}" + "\n")


# --- Función coordinadora

def generar_rotulo():
    
    print(f"\n{sep_doble}")
    print("Inicio de generación de rótulo")
    print("\nPara regresar al menú principal, ingrese 'menú'")
    print(sep_doble)

    consultorio = seleccionar_consultorio()
    if consultorio is None:
        return

    higienista = seleccionar_higienista()
    if higienista is None:
        return

    residuo = seleccionar_residuo()
    if residuo is None:
        return

    fecha_rotulado = obtener_fecha_hora()
    fecha_vencimiento = calcular_vencimiento(fecha_rotulado)

    try:
        guardar_historial(consultorio, higienista, residuo, fecha_rotulado, fecha_vencimiento)
    except PermissionError: 
        print("No se pudo guardar.\nCierre 'historial_rotulos.csv' e intente de nuevo.")
        enter()
        limpiar_consola()
        return

    mostrar_rotulo(consultorio, higienista, residuo, fecha_rotulado, fecha_vencimiento)

    print("El registro fue guardado correctamente.")
    enter()
    limpiar_consola()


# --- Funciones de historial

def inicializar_historial():

    if not os.path.exists(archivo_historial) or os.path.getsize(archivo_historial) == 0:

        with open(archivo_historial, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(encabezados)

def guardar_historial(consultorio, higienista, residuo, fecha_rotulado, fecha_vencimiento):

    inicializar_historial()

    fecha_rotulado_formateada = fecha_rotulado.strftime("%d/%m/%Y")
    hora_rotulado_formateada = fecha_rotulado.strftime("%H:%M")
    fecha_vencimiento_formateada = fecha_vencimiento.strftime("%d/%m/%Y")

    with open(archivo_historial, "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)

        escritor.writerow([
            consultorio,
            higienista,
            residuo,
            fecha_rotulado_formateada,
            hora_rotulado_formateada,
            fecha_vencimiento_formateada
        ])

def consultar_historial():

    inicializar_historial()

    with open(archivo_historial, "r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        registros = list(lector)

        if not registros:
            print("\nEl historial no contiene registros. Se le regresara al menu principal")
            enter()
            limpiar_consola()
            return

    print("\n" + sep_doble)
    print("HISTORIAL DE RÓTULOS".center(ancho))
    print(sep_doble)
    for numero, registro in enumerate(registros, start=1):
        print("\n" + f"│ Registro: {numero}")
        print(f"│ Consultorio: {registro['Consultorio'].replace('_', ' ').title()}")
        print(f"│ Higienista: {registro['Higienista'].replace('_', ' ').title()}")
        print(f"│ Residuo: {registro['Residuo'].replace('_', ' ').title()}")
        print(f"│ Fecha de rotulado: {registro['Fecha_rotulado']}")
        print(f"│ Hora de rotulado: {registro['Hora_rotulado']}")
        print(f"│ Fecha de vencimiento: {registro['Fecha_vencimiento']}")
        print("\n"+sep)
        
    while True:
        eliminar = input("\n¿Desea eliminar algún registro? (si/no): ").strip().lower()
        eliminar = eliminar.replace(".","").replace(",","").replace(" ","")
        
        if eliminar in ("s", "si", "sí"): 
            eliminar_registro(registros)
            break
        elif eliminar in ("n", "no"):
            print("En cualquier momento podrá regresar al menú principal.")
            enter()
            break
        else:
            print("Respuesta no válida. Intente nuevamente.")

    limpiar_consola()

def eliminar_registro(registros):

    while True:
        
        entrada = input("Ingrese el número del registro a eliminar (o ingrese 'cancelar' si no desea eliminar nada): ").strip().lower()

        if entrada == "cancelar":
            return
        if entrada.isdecimal() and 1 <= int(entrada) <= len(registros): 
            numero = int(entrada) 
            break
        else:
            print(f"El registro no se encuentra en el sistema. Ingrese un número entre 1 y {len(registros)}.")

    while True:
        
        confirmacion = input(f"¿Seguro que desea eliminar el registro {numero}? No se puede deshacer (si/no): ").strip().lower()
        confirmacion = confirmacion.replace(".","").replace(",","").replace(" ","")

        if confirmacion in ("s", "si", "sí"):
            break
        elif confirmacion in ("n", "no"):
            print("Eliminación cancelada.")
            enter()
            return
        else:
            print("Respuesta no válida. Intente nuevamente.")


    registro_eliminado = registros.pop(numero - 1)
    
    try:
        with open(archivo_historial, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=encabezados)
            escritor.writeheader()
            escritor.writerows(registros)
    except PermissionError:
        registros.insert(numero - 1, registro_eliminado)
        print("No se pudo eliminar. Cierre 'historial_rotulos.csv' e intente de nuevo.")
        enter()
        return

    print(f"Registro {numero} eliminado correctamente.")
    print(sep_doble)
    enter()
    limpiar_consola()


# ===---------------------------------------------------------
# 4 - FUNCIÓN PRINCIPAL
# ===---------------------------------------------------------

def main():

    inicializar_historial()
    mostrar_bienvenida()

    while True:

        opcion = mostrar_menu()

        if opcion == "generar":
            generar_rotulo()

        elif opcion == "historial":
            consultar_historial()


# ===---------------------------------------------------------
# 5 - EJECUCIÓN DEL PROGRAMA
# ===---------------------------------------------------------

if __name__ == "__main__":
    main()
    
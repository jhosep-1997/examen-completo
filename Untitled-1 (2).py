import csv
import os

ARCHIVO_CSV = "estudiantes.csv"

def pedir_texto(mensaje):
    """Pide un texto no vacío al usuario."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("   El campo no puede estar vacío.")

def pedir_estado():
    """Pide el estado activo e inactivo."""
    while True:
        print('  Estado: 1. Activo   2. Inactivo')
        opcion = input('  Elige (1/2): ').strip()
        if opcion == '1':
            return 'Activo'
        elif opcion == '2':
            return 'Inactivo'
        else:
            print('   ⚠ Opción inválida, elige 1 o 2.')

def pedir_entero(mensaje, minimo=0, maximo=None):
    """Pide un número entero dentro de un rango opcional."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor < minimo:
                print(f"   Debe ser mayor o igual a {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"   Debe ser menor o igual a {maximo}.")
                continue
            return valor
        except ValueError:
            print("   Ingresa un número entero válido.")

def guardar_csv(lista_estudiantes):
    """Guarda la lista de diccionarios en el archivo CSV."""
    with open(ARCHIVO_CSV, "w", newline="", encoding="utf-8") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(["id", "nombre", "apellido", "edad", "estado"])
        for e in lista_estudiantes:
            writer.writerow([e['id'], e['nombre'], e['apellido'], e['edad'], e['estado']])

def cargar_csv():
    """Carga el CSV y retorna una lista de diccionarios."""
    estudiantes = []
    if not os.path.exists(ARCHIVO_CSV):
        return estudiantes                   

    with open(ARCHIVO_CSV, "r", encoding="utf-8") as archivo:
        lineas = archivo.readlines()
        if len(lineas) <= 1: 
            return estudiantes

        for linea in lineas[1:]:
            partes = linea.strip().split(",")
            if len(partes) == 5:
                try:
                    estudiantes.append({
                        "id":       int(partes[0]),
                        "nombre":   partes[1],
                        "apellido": partes[2],
                        "edad":     int(partes[3]),
                        "estado":   partes[4],
                    })
                except ValueError:
                    continue
    return estudiantes

def siguiente_id(lista_estudiantes):
    if not lista_estudiantes:
        return 1
    return max(e["id"] for e in lista_estudiantes) + 1

def agregar_estudiante(lista_estudiantes):
    print("\n  ── Agregar estudiante ──")
    nombre   = pedir_texto("  Nombre:   ").capitalize()
    apellido = pedir_texto("  Apellido: ").capitalize()
    edad     = pedir_entero('  Edad:     ', minimo=1, maximo=120)
    estado   = pedir_estado() 
    
    nuevo = {
        "id":       siguiente_id(lista_estudiantes),
        "nombre":   nombre,
        "apellido": apellido,
        "edad":     edad,     
        "estado":   estado,
    }
            
    lista_estudiantes.append(nuevo)
    guardar_csv(lista_estudiantes)
    print(f"\n   {nombre} {apellido} agregado correctamente.")

def eliminar_estudiante(lista_estudiantes):
    if not lista_estudiantes:
        print("\n   ⚠ No hay estudiantes registrados.")
        return

    ver_todos(lista_estudiantes)
    id_eliminar = pedir_entero("\n  ID del estudiante a eliminar: ", minimo=1)

    encontrado = next((e for e in lista_estudiantes if e["id"] == id_eliminar), None)

    if encontrado is None:
        print(f"  ⚠ No existe un estudiante con ID {id_eliminar}.")
        return

    confirmacion = input(f"  ¿Eliminar a {encontrado['nombre']} {encontrado['apellido']}? (s/n): ").strip().lower()
    if confirmacion == "s":
        lista_estudiantes.remove(encontrado)
        guardar_csv(lista_estudiantes)
        print("    Estudiante eliminado.")
    else:
        print("  Operación cancelada.")

def ver_todos(lista_estudiantes):
    if not lista_estudiantes:
        print("\n   ⚠ No hay estudiantes registrados.")
        return

    print(f"\n  {'ID':<5} {'Nombre':<15} {'Apellido':<15} {'Edad':<6} {'Estado':<10}")
    print("  " + "─" * 55)

    for e in lista_estudiantes:
        print(f"  {e['id']:<5} {e['nombre']:<15} {e['apellido']:<15} {e['edad']:<6} {e['estado']:<10}")

def buscar_estudiante(lista_estudiantes):
    if not lista_estudiantes:
        print("\n  ⚠ No hay estudiantes registrados.")
        return

    termino = pedir_texto("  Buscar (nombre o apellido): ").lower()
    resultados = [e for e in lista_estudiantes if termino in e["nombre"].lower() or termino in e["apellido"].lower()]

    if not resultados:
        print(f"  ⚠ No se encontraron resultados para '{termino}'.")
        return

    print(f"\n  Resultados para '{termino}':")
    for e in resultados:
        print(f"  → ID: {e['id']} | {e['nombre']} {e['apellido']} | Edad: {e['edad']} | Estado: {e['estado']}")

def main():
    estudiantes = cargar_csv()
    while True:
        print(f"\n  Sistema de Estudiantes — {len(estudiantes)} registros")
        print("""  ╔══════════════════════════════════╗
  ║     SISTEMA DE ESTUDIANTES       ║
  ╠══════════════════════════════════╣
  ║  1. Agregar estudiante           ║
  ║  2. Eliminar estudiante          ║
  ║  3. Ver todos los estudiantes    ║
  ║  4. Buscar estudiante            ║
  ║  0. Salir                        ║
  ╚══════════════════════════════════╝""")

        opcion = pedir_entero("  Opción: ", minimo=0, maximo=4)

        if opcion == 0:
            print("\n  ¡Hasta luego! \n")
            break
        elif opcion == 1:
            agregar_estudiante(estudiantes)
        elif opcion == 2:
            eliminar_estudiante(estudiantes)
        elif opcion == 3:
            ver_todos(estudiantes)
        elif opcion == 4:
            buscar_estudiante(estudiantes)

if __name__ == "__main__":
    main()
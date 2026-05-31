import csv
import os

class Cliente:
    def __init__(self, id_cliente: str, nombre: str, email: str, ciudad: str, edad: int):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.email = email
        self.ciudad = ciudad
        self.edad = edad

    def __str__(self):
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Email: {self.email} | Ciudad: {self.ciudad} | Edad: {self.edad}"


class LectorCSV:
    @staticmethod
    def leer_clientes(ruta_archivo: str):
        clientes_validos = []
        exitos = 0
        errores = 0

        if not os.path.exists(ruta_archivo):
            print(f"Error: El archivo '{ruta_archivo}' no existe.")
            return clientes_validos, exitos, errores

        try:
            with open(ruta_archivo, mode='r', encoding='utf-8') as archivo:
                lector = csv.reader(archivo)
                for i, fila in enumerate(lector):
                    # Ignorar filas completamente vacías
                    if not fila:
                        continue

                    # Saltar el encabezado si existe
                    if i == 0 and fila[0].strip().lower() == 'id':
                        continue

                    # Validar que existan las 5 columnas requeridas (id, nombre, email, ciudad, edad)
                    if len(fila) < 5:
                        errores += 1
                        continue

                    id_cliente = fila[0].strip()
                    nombre = fila[1].strip()
                    email = fila[2].strip()
                    ciudad = fila[3].strip()
                    edad_str = fila[4].strip()

                    # Validar que los campos no estén vacíos
                    if not id_cliente or not nombre or not ciudad or not edad_str:
                        errores += 1
                        continue

                    # Validar que la edad sea un entero positivo
                    try:
                        edad = int(edad_str)
                        if edad < 0:
                            errores += 1
                            continue
                    except ValueError:
                        # Si no se puede convertir a entero, es un error de formato
                        errores += 1
                        continue

                    # Si pasa todas las validaciones, se instancia el Cliente
                    cliente = Cliente(id_cliente, nombre, email, ciudad, edad)
                    clientes_validos.append(cliente)
                    exitos += 1

        except Exception as e:
            # Captura general para evitar que el sistema se detenga ante fallos de lectura extraños
            print(f"Ocurrió un error inesperado al procesar el archivo: {e}")

        return clientes_validos, exitos, errores


class GestorClientes:
    def __init__(self):
        self.clientes = {}  # Diccionario para búsqueda eficiente (O(1)) por ID: id_cliente -> Cliente

    def cargar_datos(self, ruta_archivo: str):
        clientes_validos, exitos, errores = LectorCSV.leer_clientes(ruta_archivo)
        for cliente in clientes_validos:
            # Se asume que si hay IDs duplicados se actualizará con la última versión leída
            self.clientes[cliente.id_cliente] = cliente
        return exitos, errores

    def buscar_por_id(self, id_cliente: str) -> Cliente:
        return self.clientes.get(id_cliente)

    def listar_por_ciudad(self, ciudad: str) -> list:
        return [c for c in self.clientes.values() if c.ciudad.lower() == ciudad.lower()]

    def listar_ordenado_por_edad(self) -> list:
        return sorted(self.clientes.values(), key=lambda c: c.edad)


class InterfazUsuario:
    def __init__(self):
        self.gestor = GestorClientes()

    def mostrar_menu(self):
        print("\n" + "="*45)
        print("     SISTEMA DE GESTIÓN DE CLIENTES      ")
        print("="*45)
        print("1. Cargar datos desde archivo CSV")
        print("2. Búsqueda por ID")
        print("3. Listado por ciudad")
        print("4. Listado ordenado por edad (menor a mayor)")
        print("5. Salir")
        print("="*45)

    def iniciar(self):
        while True:
            self.mostrar_menu()
            opcion = input("Seleccione una opción: ").strip()

            if opcion == '1':
                ruta = input("Ingrese el nombre/ruta del archivo CSV (Ej. 'clientes.csv'): ").strip()
                if not ruta:
                    ruta = 'clientes.csv'
                print(f"\nProcesando archivo '{ruta}'...")
                
                exitos, errores = self.gestor.cargar_datos(ruta)
                if exitos > 0 or errores > 0:
                    print(f"[*] Carga finalizada.")
                    print(f"    - Registros cargados con éxito: {exitos}")
                    print(f"    - Registros inválidos (ignorados): {errores}")

            elif opcion == '2':
                id_buscar = input("\nIngrese el ID a buscar: ").strip()
                cliente = self.gestor.buscar_por_id(id_buscar)
                if cliente:
                    print("\n[+] Cliente encontrado:")
                    print("   ", cliente)
                else:
                    print(f"\n[-] No se encontró un cliente con el ID '{id_buscar}'.")

            elif opcion == '3':
                ciudad = input("\nIngrese la ciudad: ").strip()
                clientes_ciudad = self.gestor.listar_por_ciudad(ciudad)
                if clientes_ciudad:
                    print(f"\n[+] Clientes encontrados en '{ciudad}' ({len(clientes_ciudad)}):")
                    for c in clientes_ciudad:
                        print("   ", c)
                else:
                    print(f"\n[-] No se encontraron clientes en la ciudad '{ciudad}'.")

            elif opcion == '4':
                clientes_ordenados = self.gestor.listar_ordenado_por_edad()
                if clientes_ordenados:
                    print(f"\n[+] Clientes ordenados por edad (Total: {len(clientes_ordenados)}):")
                    for c in clientes_ordenados:
                        print("   ", c)
                else:
                    print("\n[-] No hay clientes registrados en el sistema actualmente.")

            elif opcion == '5':
                print("\nGracias por usar el Sistema de Gestión de Clientes. ¡Hasta pronto!\n")
                break

            else:
                print("\n[!] Opción no válida. Por favor, intente nuevamente.")


if __name__ == "__main__":
    interfaz = InterfazUsuario()
    interfaz.iniciar()

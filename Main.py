"""
Aplicación de Red de Transporte Urbano
Problema 2 - Tercer Parcial
Implementación de un grafo dirigido y ponderado para modelar una red de transporte.
Incluye el algoritmo de Dijkstra para calcular rutas más cortas.
"""

import sys
from models.Grafo import Grafo
from services.RutaService import RutaService
from utils.Teclado import Teclado

class AplicacionTransporte:
    """Clase principal que maneja la aplicación de transporte urbano."""
    
    def __init__(self):
        """Inicializa la aplicación con un grafo vacío."""
        self.grafo = Grafo()
    
    def cargar_datos_prueba(self):
        """
        Carga un conjunto de datos de prueba en el grafo.
        Red de ejemplo con 6 paradas y múltiples rutas.
        """
        print("\nCargando datos de prueba...")
        
        # Agregar paradas
        self.grafo.agregar_parada("A", "Centro", (0, 0))
        self.grafo.agregar_parada("B", "Universidad", (3, 4))
        self.grafo.agregar_parada("C", "Hospital", (2, -1))
        self.grafo.agregar_parada("D", "Mercado", (6, 3))
        self.grafo.agregar_parada("E", "Parque", (9, 3))
        self.grafo.agregar_parada("F", "Terminal", (12, 0))
        
        # Conectar paradas con rutas bidireccionales
        self.grafo.conectar_paradas("A", "B", 3.5, bidireccional=True)
        self.grafo.conectar_paradas("A", "C", 2.0, bidireccional=True)
        self.grafo.conectar_paradas("B", "D", 4.2, bidireccional=True)
        self.grafo.conectar_paradas("C", "D", 1.8, bidireccional=True)
        self.grafo.conectar_paradas("D", "E", 3.0, bidireccional=True)
        self.grafo.conectar_paradas("E", "F", 5.5, bidireccional=True)
        
        # Conectar paradas con rutas unidireccionales
        self.grafo.conectar_paradas("B", "F", 8.0, bidireccional=False)
        self.grafo.conectar_paradas("F", "A", 6.5, bidireccional=False)
        
        print("\nDatos de prueba cargados exitosamente.")
        print(f"Se agregaron {self.grafo.numero_paradas()} paradas y {self.grafo.numero_conexiones()} conexiones.")
    
    def menu_agregar_parada(self):
        """Muestra el menú para agregar una nueva parada."""
        print("\n" + "="*60)
        print("AGREGAR NUEVA PARADA".center(60))
        print("="*60)
        
        id = Teclado.read_text("Ingrese el ID de la parada (ej: A, B, C1, P01)", min_length=1, max_length=10)
        id = id.upper()
        
        if self.grafo.parada_existe(id):
            print(f"\nError: Ya existe una parada con el ID '{id}'.")
            return
        
        nombre = Teclado.read_text("Ingrese el nombre de la parada", min_length=3, max_length=50)
        
        # Preguntar si desea agregar coordenadas
        respuesta = input("Desea agregar coordenadas? (s/n): ").strip().lower()
        coordenadas = None
        
        if respuesta == 's':
            x = Teclado.read_double("Ingrese la coordenada X")
            y = Teclado.read_double("Ingrese la coordenada Y")
            coordenadas = (x, y)
        
        if self.grafo.agregar_parada(id, nombre, coordenadas):
            print(f"\nParada '{nombre}' agregada exitosamente con ID: {id}")
        else:
            print("\nError al agregar la parada.")
    
    def menu_eliminar_parada(self):
        """Muestra el menú para eliminar una parada."""
        print("\n" + "="*60)
        print("ELIMINAR PARADA".center(60))
        print("="*60)
        
        if self.grafo.esta_vacio():
            print("\nNo hay paradas en la red.")
            return
        
        # Mostrar paradas disponibles
        print("\nParadas disponibles:")
        for parada in self.grafo.obtener_todas_paradas():
            print(f"  - {parada.id}: {parada.nombre}")
        
        id = Teclado.read_text("\nIngrese el ID de la parada a eliminar", min_length=1, max_length=10)
        id = id.upper()
        
        if not self.grafo.parada_existe(id):
            print(f"\nError: No existe una parada con el ID '{id}'.")
            return
        
        parada = self.grafo.obtener_parada(id)
        confirmacion = input(f"\nEsta seguro de eliminar '{parada.nombre}'? (s/n): ").strip().lower()
        
        if confirmacion == 's':
            if self.grafo.eliminar_parada(id):
                print(f"\nParada '{parada.nombre}' eliminada exitosamente.")
            else:
                print("\nError al eliminar la parada.")
        else:
            print("\nOperacion cancelada.")
    
    def menu_conectar_paradas(self):
        """Muestra el menú para conectar dos paradas."""
        print("\n" + "="*60)
        print("CONECTAR PARADAS".center(60))
        print("="*60)
        
        if self.grafo.numero_paradas() < 2:
            print("\nSe necesitan al menos 2 paradas para crear una conexion.")
            return
        
        # Mostrar paradas disponibles
        print("\nParadas disponibles:")
        for parada in self.grafo.obtener_todas_paradas():
            print(f"  - {parada.id}: {parada.nombre}")
        
        id_origen = Teclado.read_text("\nIngrese el ID de la parada de origen", min_length=1, max_length=10)
        id_origen = id_origen.upper()
        
        if not self.grafo.parada_existe(id_origen):
            print(f"\nError: No existe una parada con el ID '{id_origen}'.")
            return
        
        id_destino = Teclado.read_text("Ingrese el ID de la parada de destino", min_length=1, max_length=10)
        id_destino = id_destino.upper()
        
        if not self.grafo.parada_existe(id_destino):
            print(f"\nError: No existe una parada con el ID '{id_destino}'.")
            return
        
        if id_origen == id_destino:
            print("\nError: El origen y destino no pueden ser la misma parada.")
            return
        
        distancia = Teclado.read_double("Ingrese la distancia en kilometros", min_value=0.1, max_value=1000)
        
        tipo = input("Es una ruta bidireccional? (s/n): ").strip().lower()
        bidireccional = (tipo == 's')
        
        parada_origen = self.grafo.obtener_parada(id_origen)
        parada_destino = self.grafo.obtener_parada(id_destino)
        
        if self.grafo.conectar_paradas(id_origen, id_destino, distancia, bidireccional):
            if bidireccional:
                print(f"\nRuta bidireccional creada: {parada_origen.nombre} <-> {parada_destino.nombre} ({distancia} km)")
            else:
                print(f"\nRuta unidireccional creada: {parada_origen.nombre} -> {parada_destino.nombre} ({distancia} km)")
        else:
            print("\nError: No se pudo crear la conexion. Posiblemente ya existe.")
    
    def menu_desconectar_paradas(self):
        """Muestra el menú para desconectar dos paradas."""
        print("\n" + "="*60)
        print("DESCONECTAR PARADAS".center(60))
        print("="*60)
        
        if self.grafo.numero_conexiones() == 0:
            print("\nNo hay conexiones en la red.")
            return
        
        # Mostrar conexiones disponibles
        print("\nConexiones disponibles:")
        conexiones = self.grafo.obtener_todas_conexiones()
        for origen, destino, distancia in conexiones:
            parada_origen = self.grafo.obtener_parada(origen)
            parada_destino = self.grafo.obtener_parada(destino)
            print(f"  - {origen} -> {destino}: {parada_origen.nombre} -> {parada_destino.nombre} ({distancia} km)")
        
        id_origen = Teclado.read_text("\nIngrese el ID de la parada de origen", min_length=1, max_length=10)
        id_origen = id_origen.upper()
        
        id_destino = Teclado.read_text("Ingrese el ID de la parada de destino", min_length=1, max_length=10)
        id_destino = id_destino.upper()
        
        tipo = input("Eliminar tambien la conexion inversa si existe? (s/n): ").strip().lower()
        bidireccional = (tipo == 's')
        
        if self.grafo.desconectar_paradas(id_origen, id_destino, bidireccional):
            print("\nConexion eliminada exitosamente.")
        else:
            print("\nError: No se pudo eliminar la conexion.")
    
    def menu_calcular_ruta(self):
        """Muestra el menú para calcular la ruta más corta entre dos paradas."""
        print("\n" + "="*60)
        print("CALCULAR RUTA MAS CORTA".center(60))
        print("="*60)
        
        if self.grafo.numero_paradas() < 2:
            print("\nSe necesitan al menos 2 paradas para calcular una ruta.")
            return
        
        # Mostrar paradas disponibles
        print("\nParadas disponibles:")
        for parada in self.grafo.obtener_todas_paradas():
            print(f"  - {parada.id}: {parada.nombre}")
        
        id_origen = Teclado.read_text("\nIngrese el ID de la parada de origen", min_length=1, max_length=10)
        id_origen = id_origen.upper()
        
        id_destino = Teclado.read_text("Ingrese el ID de la parada de destino", min_length=1, max_length=10)
        id_destino = id_destino.upper()
        
        # Usar el servicio para calcular y mostrar la ruta
        RutaService.calcular_y_mostrar_ruta(self.grafo, id_origen, id_destino)
    
    def menu_mostrar_paradas(self):
        """Muestra todas las paradas de la red."""
        print("\n" + "="*60)
        print("LISTA DE PARADAS".center(60))
        print("="*60)
        
        if self.grafo.esta_vacio():
            print("\nNo hay paradas en la red.")
            return
        
        print(f"\nTotal de paradas: {self.grafo.numero_paradas()}")
        print("\n" + "-"*60)
        
        for parada in sorted(self.grafo.obtener_todas_paradas(), key=lambda p: p.id):
            print(f"\n{parada}")
            vecinos = self.grafo.obtener_vecinos(parada.id)
            if vecinos:
                print(f"  Conexiones salientes: {len(vecinos)}")
            else:
                print("  Sin conexiones salientes")
        
        print("\n" + "="*60)
    
    def menu_mostrar_conexiones(self):
        """Muestra todas las conexiones de la red."""
        print("\n" + "="*60)
        print("LISTA DE CONEXIONES".center(60))
        print("="*60)
        
        if self.grafo.numero_conexiones() == 0:
            print("\nNo hay conexiones en la red.")
            return
        
        print(f"\nTotal de conexiones: {self.grafo.numero_conexiones()}")
        print("\n" + "-"*60)
        
        conexiones = self.grafo.obtener_todas_conexiones()
        for origen, destino, distancia in sorted(conexiones):
            parada_origen = self.grafo.obtener_parada(origen)
            parada_destino = self.grafo.obtener_parada(destino)
            print(f"{origen} -> {destino}: {parada_origen.nombre} -> {parada_destino.nombre} ({distancia} km)")
        
        print("\n" + "="*60)
    
    def menu_mostrar_red_completa(self):
        """Muestra la red completa con todas las paradas y conexiones."""
        self.grafo.mostrar_red()
    
    def mostrar_menu_principal(self):
        """Muestra el menú principal de la aplicación."""
        print("\n" + "="*60)
        print("SISTEMA DE RED DE TRANSPORTE URBANO".center(60))
        print("="*60)
        print("\n1.  Agregar parada")
        print("2.  Eliminar parada")
        print("3.  Conectar paradas")
        print("4.  Desconectar paradas")
        print("5.  Calcular ruta mas corta (Dijkstra)")
        print("6.  Mostrar todas las paradas")
        print("7.  Mostrar todas las conexiones")
        print("8.  Visualizar red completa")
        print("9.  Cargar datos de prueba")
        print("10. Limpiar red (eliminar todo)")
        print("0.  Salir")
        print("\n" + "="*60)
    
    def menu_limpiar_red(self):
        """Limpia toda la red de transporte."""
        if self.grafo.esta_vacio():
            print("\nLa red ya esta vacia.")
            return
        
        confirmacion = input("\nEsta seguro de eliminar toda la red? (s/n): ").strip().lower()
        
        if confirmacion == 's':
            self.grafo = Grafo()
            print("\nRed limpiada exitosamente.")
        else:
            print("\nOperacion cancelada.")
    
    def ejecutar(self):
        """Ejecuta el bucle principal de la aplicación."""
        print("\n" + "="*60)
        print("BIENVENIDO AL SISTEMA DE TRANSPORTE URBANO".center(60))
        print("="*60)
        print("\nImplementacion de Grafo Dirigido y Ponderado")
        print("Algoritmo de Dijkstra para calcular rutas optimas")
        
        while True:
            try:
                self.mostrar_menu_principal()
                opcion = Teclado.read_integer("Seleccione una opcion", min_value=0, max_value=10)
                
                if opcion == 1:
                    self.menu_agregar_parada()
                elif opcion == 2:
                    self.menu_eliminar_parada()
                elif opcion == 3:
                    self.menu_conectar_paradas()
                elif opcion == 4:
                    self.menu_desconectar_paradas()
                elif opcion == 5:
                    self.menu_calcular_ruta()
                elif opcion == 6:
                    self.menu_mostrar_paradas()
                elif opcion == 7:
                    self.menu_mostrar_conexiones()
                elif opcion == 8:
                    self.menu_mostrar_red_completa()
                elif opcion == 9:
                    self.menu_limpiar_red()
                    self.cargar_datos_prueba()
                elif opcion == 10:
                    self.menu_limpiar_red()
                elif opcion == 0:
                    print("\n" + "="*60)
                    print("Gracias por usar el Sistema de Transporte Urbano".center(60))
                    print("="*60)
                    print()
                    sys.exit(0)
                
                # Pausa para que el usuario pueda leer los mensajes
                input("\nPresione ENTER para continuar...")
                
            except KeyboardInterrupt:
                print("\n\nInterrupcion detectada. Saliendo...")
                sys.exit(0)
            except Exception as e:
                print(f"\nError inesperado: {e}")
                print("Por favor, intente nuevamente.")
                input("\nPresione ENTER para continuar...")


def main():
    """Función principal que inicia la aplicación."""
    app = AplicacionTransporte()
    app.ejecutar()


if __name__ == "__main__":
    main()

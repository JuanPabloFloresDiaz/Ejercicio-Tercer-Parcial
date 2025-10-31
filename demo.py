"""
Script de demostración de las funcionalidades del Sistema de Transporte Urbano.
Este script muestra de manera automatica todas las capacidades del sistema.
"""

from models.Grafo import Grafo
from services.RutaService import RutaService

def demostrar_sistema():
    """Ejecuta una demostración completa del sistema."""
    
    print("\n" + "="*70)
    print("DEMOSTRACION DEL SISTEMA DE TRANSPORTE URBANO".center(70))
    print("="*70)
    
    # Crear grafo
    grafo = Grafo()
    print("\n1. Grafo creado exitosamente")
    print(f"   Estado inicial: {grafo}")
    
    # Agregar paradas
    print("\n" + "-"*70)
    print("2. AGREGANDO PARADAS A LA RED")
    print("-"*70)
    
    paradas_info = [
        ("A", "Centro", (0, 0)),
        ("B", "Universidad", (3, 4)),
        ("C", "Hospital", (2, -1)),
        ("D", "Mercado", (6, 3)),
        ("E", "Parque", (9, 3)),
        ("F", "Terminal", (12, 0))
    ]
    
    for id, nombre, coord in paradas_info:
        grafo.agregar_parada(id, nombre, coord)
        print(f"   Agregada: {nombre} (ID: {id})")
    
    print(f"\n   Total de paradas agregadas: {grafo.numero_paradas()}")
    
    # Conectar paradas con rutas bidireccionales
    print("\n" + "-"*70)
    print("3. CREANDO RUTAS BIDIRECCIONALES")
    print("-"*70)
    
    rutas_bidireccionales = [
        ("A", "B", 3.5, "Centro <-> Universidad"),
        ("A", "C", 2.0, "Centro <-> Hospital"),
        ("B", "D", 4.2, "Universidad <-> Mercado"),
        ("C", "D", 1.8, "Hospital <-> Mercado"),
        ("D", "E", 3.0, "Mercado <-> Parque"),
        ("E", "F", 5.5, "Parque <-> Terminal")
    ]
    
    for origen, destino, distancia, descripcion in rutas_bidireccionales:
        grafo.conectar_paradas(origen, destino, distancia, bidireccional=True)
        print(f"   {descripcion}: {distancia} km")
    
    # Conectar paradas con rutas unidireccionales
    print("\n" + "-"*70)
    print("4. CREANDO RUTAS UNIDIRECCIONALES")
    print("-"*70)
    
    rutas_unidireccionales = [
        ("B", "F", 8.0, "Universidad -> Terminal"),
        ("F", "A", 6.5, "Terminal -> Centro")
    ]
    
    for origen, destino, distancia, descripcion in rutas_unidireccionales:
        grafo.conectar_paradas(origen, destino, distancia, bidireccional=False)
        print(f"   {descripcion}: {distancia} km")
    
    print(f"\n   Total de conexiones creadas: {grafo.numero_conexiones()}")
    
    # Mostrar red completa
    print("\n" + "-"*70)
    print("5. VISUALIZACION DE LA RED COMPLETA")
    print("-"*70)
    grafo.mostrar_red()
    
    # Demostrar búsqueda de rutas
    print("\n" + "-"*70)
    print("6. CALCULO DE RUTAS MAS CORTAS (ALGORITMO DE DIJKSTRA)")
    print("-"*70)
    
    rutas_prueba = [
        ("A", "F", "Centro -> Terminal"),
        ("F", "D", "Terminal -> Mercado"),
        ("C", "E", "Hospital -> Parque"),
        ("B", "A", "Universidad -> Centro"),
    ]
    
    for origen, destino, descripcion in rutas_prueba:
        print(f"\n{descripcion}:")
        print("-" * 60)
        ruta, distancia = RutaService.dijkstra(grafo, origen, destino)
        if ruta:
            RutaService.mostrar_ruta(grafo, ruta, distancia)
        else:
            print("No hay ruta disponible")
    
    # Demostrar operaciones de modificación
    print("\n" + "-"*70)
    print("7. DEMOSTRACION DE OPERACIONES DE MODIFICACION")
    print("-"*70)
    
    # Obtener vecinos
    print("\nVecinos de la parada 'Mercado' (D):")
    vecinos = grafo.obtener_vecinos("D")
    for id_vecino, distancia in vecinos:
        parada_vecino = grafo.obtener_parada(id_vecino)
        print(f"   -> {parada_vecino.nombre} ({id_vecino}): {distancia} km")
    
    # Agregar una nueva parada
    print("\nAgregando nueva parada: 'Estadio' (G)")
    grafo.agregar_parada("G", "Estadio", (8, 6))
    print(f"   Total de paradas: {grafo.numero_paradas()}")
    
    # Conectar la nueva parada
    print("\nConectando Estadio con Parque y Universidad...")
    grafo.conectar_paradas("E", "G", 2.5, bidireccional=True)
    grafo.conectar_paradas("B", "G", 3.8, bidireccional=True)
    print(f"   Total de conexiones: {grafo.numero_conexiones()}")
    
    # Calcular nueva ruta que incluye la nueva parada
    print("\nCalculando ruta Centro -> Estadio:")
    RutaService.calcular_y_mostrar_ruta(grafo, "A", "G")
    
    # Eliminar una conexión
    print("\n" + "-"*70)
    print("8. ELIMINANDO UNA CONEXION")
    print("-"*70)
    print("\nEliminando conexion: Hospital -> Mercado")
    grafo.desconectar_paradas("C", "D", bidireccional=False)
    print(f"   Total de conexiones: {grafo.numero_conexiones()}")
    
    # Verificar efecto de eliminación
    print("\nCalculando ruta Hospital -> Mercado despues de eliminar conexion directa:")
    RutaService.calcular_y_mostrar_ruta(grafo, "C", "D")
    
    # Estadísticas finales
    print("\n" + "="*70)
    print("9. ESTADISTICAS FINALES DEL SISTEMA")
    print("="*70)
    print(f"\n   Total de paradas: {grafo.numero_paradas()}")
    print(f"   Total de conexiones: {grafo.numero_conexiones()}")
    print(f"   Promedio de conexiones por parada: {grafo.numero_conexiones() / grafo.numero_paradas():.2f}")
    
    # Mostrar lista de todas las paradas
    print("\n   Lista de paradas:")
    for parada in sorted(grafo.obtener_todas_paradas(), key=lambda p: p.id):
        vecinos_count = len(grafo.obtener_vecinos(parada.id))
        print(f"      {parada.id}: {parada.nombre} ({vecinos_count} conexiones salientes)")
    
    print("\n" + "="*70)
    print("DEMOSTRACION COMPLETADA".center(70))
    print("="*70)
    print("\nEl sistema demostro exitosamente:")
    print("  - Creacion y gestion de un grafo dirigido y ponderado")
    print("  - Algoritmo de Dijkstra para encontrar rutas mas cortas")
    print("  - Operaciones de agregar, eliminar y modificar paradas y conexiones")
    print("  - Manejo de rutas bidireccionales y unidireccionales")
    print("  - Visualizacion de la red de transporte")
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    demostrar_sistema()

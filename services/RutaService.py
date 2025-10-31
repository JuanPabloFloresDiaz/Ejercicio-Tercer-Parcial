"""
Módulo RutaService
Contiene el algoritmo de Dijkstra para calcular la ruta más corta
entre dos paradas en una red de transporte urbano.
"""

import heapq

class RutaService:
    """
    Servicio para calcular rutas en un grafo de transporte.
    Implementa el algoritmo de Dijkstra para encontrar el camino más corto.
    """
    
    @staticmethod
    def dijkstra(grafo, id_origen, id_destino):
        """
        Calcula la ruta más corta entre dos paradas usando el algoritmo de Dijkstra.
        Complejidad: O((V + E) log V) usando heap/cola de prioridad
        
        Args:
            grafo (Grafo): El grafo de transporte
            id_origen (str): ID de la parada de origen
            id_destino (str): ID de la parada de destino
            
        Returns:
            tuple: (ruta, distancia_total) donde:
                - ruta: lista de IDs de paradas en el camino, o None si no hay ruta
                - distancia_total: distancia total del recorrido, o float('inf') si no hay ruta
        """
        # Validar que ambas paradas existen
        if not grafo.parada_existe(id_origen):
            return None, float('inf')
        if not grafo.parada_existe(id_destino):
            return None, float('inf')
        
        # Caso especial: origen y destino son la misma parada
        if id_origen == id_destino:
            return [id_origen], 0
        
        # Inicialización
        distancias = {id_parada: float('inf') for id_parada in grafo.paradas}
        distancias[id_origen] = 0
        
        # Diccionario para reconstruir el camino
        previos = {}
        
        # Cola de prioridad: (distancia, id_parada)
        cola_prioridad = [(0, id_origen)]
        
        # Conjunto de nodos visitados
        visitados = set()
        
        while cola_prioridad:
            # Extraer la parada con menor distancia
            distancia_actual, parada_actual = heapq.heappop(cola_prioridad)
            
            # Si ya fue visitada, continuar
            if parada_actual in visitados:
                continue
            
            # Marcar como visitada
            visitados.add(parada_actual)
            
            # Si llegamos al destino, reconstruir y retornar la ruta
            if parada_actual == id_destino:
                ruta = RutaService._reconstruir_ruta(previos, id_origen, id_destino)
                return ruta, distancia_actual
            
            # Explorar vecinos
            vecinos = grafo.obtener_vecinos(parada_actual)
            for id_vecino, peso in vecinos:
                # Si ya fue visitado, omitir
                if id_vecino in visitados:
                    continue
                
                # Calcular nueva distancia
                nueva_distancia = distancia_actual + peso
                
                # Si encontramos un camino más corto, actualizar
                if nueva_distancia < distancias[id_vecino]:
                    distancias[id_vecino] = nueva_distancia
                    previos[id_vecino] = parada_actual
                    heapq.heappush(cola_prioridad, (nueva_distancia, id_vecino))
        
        # No se encontró ruta
        return None, float('inf')
    
    @staticmethod
    def _reconstruir_ruta(previos, origen, destino):
        """
        Reconstruye la ruta desde el origen hasta el destino usando el diccionario de previos.
        
        Args:
            previos (dict): Diccionario {parada: parada_previa}
            origen (str): ID de la parada de origen
            destino (str): ID de la parada de destino
            
        Returns:
            list: Lista de IDs de paradas en orden desde origen hasta destino
        """
        ruta = []
        actual = destino
        
        # Reconstruir la ruta en orden inverso
        while actual != origen:
            ruta.append(actual)
            if actual not in previos:
                return None
            actual = previos[actual]
        
        # Agregar el origen
        ruta.append(origen)
        
        # Invertir para obtener el orden correcto
        ruta.reverse()
        
        return ruta
    
    @staticmethod
    def mostrar_ruta(grafo, ruta, distancia_total):
        """
        Muestra una ruta de forma visual y amigable.
        
        Args:
            grafo (Grafo): El grafo de transporte
            ruta (list): Lista de IDs de paradas en la ruta
            distancia_total (float): Distancia total de la ruta
        """
        if ruta is None or len(ruta) == 0:
            print("\nNo hay ruta disponible.")
            return
        
        print("\n" + "="*60)
        print("RUTA MAS CORTA ENCONTRADA".center(60))
        print("="*60)
        print(f"\nDistancia total: {distancia_total:.2f} km")
        print(f"Numero de paradas: {len(ruta)}")
        print(f"Numero de transbordos: {len(ruta) - 2 if len(ruta) > 2 else 0}")
        print("\n" + "-"*60)
        print("RECORRIDO DETALLADO:")
        print("-"*60)
        
        for i in range(len(ruta)):
            parada = grafo.obtener_parada(ruta[i])
            
            if i == 0:
                print(f"\n  INICIO: {parada.nombre} ({parada.id})")
            elif i == len(ruta) - 1:
                # Calcular distancia del último tramo
                parada_anterior = ruta[i-1]
                vecinos = grafo.obtener_vecinos(parada_anterior)
                distancia_tramo = next((dist for dest, dist in vecinos if dest == ruta[i]), 0)
                print(f"           |")
                print(f"           | {distancia_tramo:.2f} km")
                print(f"           v")
                print(f"\n  DESTINO: {parada.nombre} ({parada.id})")
            else:
                # Calcular distancia del tramo
                parada_anterior = ruta[i-1]
                vecinos = grafo.obtener_vecinos(parada_anterior)
                distancia_tramo = next((dist for dest, dist in vecinos if dest == ruta[i]), 0)
                print(f"           |")
                print(f"           | {distancia_tramo:.2f} km")
                print(f"           v")
                print(f"\n  Parada {i}: {parada.nombre} ({parada.id})")
        
        print("\n" + "="*60)
    
    @staticmethod
    def calcular_y_mostrar_ruta(grafo, id_origen, id_destino):
        """
        Calcula y muestra la ruta más corta entre dos paradas.
        Método de conveniencia que combina el cálculo y la visualización.
        
        Args:
            grafo (Grafo): El grafo de transporte
            id_origen (str): ID de la parada de origen
            id_destino (str): ID de la parada de destino
            
        Returns:
            bool: True si se encontró una ruta, False en caso contrario
        """
        # Validaciones previas
        if not grafo.parada_existe(id_origen):
            print(f"\nError: La parada de origen '{id_origen}' no existe.")
            return False
        
        if not grafo.parada_existe(id_destino):
            print(f"\nError: La parada de destino '{id_destino}' no existe.")
            return False
        
        # Calcular ruta
        ruta, distancia_total = RutaService.dijkstra(grafo, id_origen, id_destino)
        
        # Verificar resultado
        if ruta is None or distancia_total == float('inf'):
            print(f"\nNo existe una ruta entre {id_origen} y {id_destino}.")
            print("Las paradas no estan conectadas en la red actual.")
            return False
        
        # Mostrar ruta
        RutaService.mostrar_ruta(grafo, ruta, distancia_total)
        return True

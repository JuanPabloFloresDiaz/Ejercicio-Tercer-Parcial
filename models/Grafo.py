"""
Módulo Grafo
Define la clase Grafo que representa una red de transporte urbano.
Implementa un grafo dirigido y ponderado usando lista de adyacencia.
"""

from models.Parada import Parada

class Grafo:
    """
    Representa un grafo dirigido y ponderado para modelar una red de transporte urbano.
    Utiliza lista de adyacencia para almacenar las conexiones.
    
    Atributos:
        paradas (dict): Diccionario {id: Parada} con todas las paradas
        conexiones (dict): Diccionario {id_origen: [(id_destino, distancia)]} con las rutas
    """
    
    def __init__(self):
        """Inicializa un grafo vacío."""
        self.paradas = {}  # Diccionario de paradas: {id: Parada}
        self.conexiones = {}  # Lista de adyacencia: {id_origen: [(id_destino, distancia)]}
    
    def agregar_parada(self, id, nombre, coordenadas=None):
        """
        Agrega una nueva parada al grafo.
        
        Args:
            id (str): Identificador único de la parada
            nombre (str): Nombre de la parada
            coordenadas (tuple, opcional): Coordenadas (x, y) de la parada
            
        Returns:
            bool: True si se agregó correctamente, False si ya existe
        """
        if id in self.paradas:
            return False
        
        nueva_parada = Parada(id, nombre, coordenadas)
        self.paradas[id] = nueva_parada
        self.conexiones[id] = []  # Inicializar lista de conexiones vacía
        return True
    
    def eliminar_parada(self, id):
        """
        Elimina una parada del grafo y todas sus conexiones.
        Complejidad: O(V + E)
        
        Args:
            id (str): ID de la parada a eliminar
            
        Returns:
            bool: True si se eliminó correctamente, False si no existe
        """
        if id not in self.paradas:
            return False
        
        # Eliminar la parada del diccionario
        del self.paradas[id]
        
        # Eliminar todas las conexiones salientes de esta parada
        del self.conexiones[id]
        
        # Eliminar todas las conexiones entrantes a esta parada
        for origen in self.conexiones:
            self.conexiones[origen] = [
                (destino, distancia) 
                for destino, distancia in self.conexiones[origen] 
                if destino != id
            ]
        
        return True
    
    def conectar_paradas(self, id_origen, id_destino, distancia, bidireccional=False):
        """
        Conecta dos paradas con una ruta.
        
        Args:
            id_origen (str): ID de la parada de origen
            id_destino (str): ID de la parada de destino
            distancia (float): Distancia entre las paradas (en km)
            bidireccional (bool): Si True, crea la ruta en ambas direcciones
            
        Returns:
            bool: True si se conectó correctamente, False si alguna parada no existe
        """
        if id_origen not in self.paradas or id_destino not in self.paradas:
            return False
        
        if id_origen == id_destino:
            return False
        
        # Verificar si la conexión ya existe
        for destino, _ in self.conexiones[id_origen]:
            if destino == id_destino:
                return False
        
        # Agregar conexión origen -> destino
        self.conexiones[id_origen].append((id_destino, distancia))
        
        # Si es bidireccional, agregar también destino -> origen
        if bidireccional:
            # Verificar que no exista ya la conexión inversa
            existe_inversa = any(dest == id_origen for dest, _ in self.conexiones[id_destino])
            if not existe_inversa:
                self.conexiones[id_destino].append((id_origen, distancia))
        
        return True
    
    def desconectar_paradas(self, id_origen, id_destino, bidireccional=False):
        """
        Elimina la conexión entre dos paradas.
        
        Args:
            id_origen (str): ID de la parada de origen
            id_destino (str): ID de la parada de destino
            bidireccional (bool): Si True, elimina la conexión en ambas direcciones
            
        Returns:
            bool: True si se eliminó correctamente, False si no existe la conexión
        """
        if id_origen not in self.paradas or id_destino not in self.paradas:
            return False
        
        # Eliminar conexión origen -> destino
        conexiones_originales = len(self.conexiones[id_origen])
        self.conexiones[id_origen] = [
            (destino, distancia) 
            for destino, distancia in self.conexiones[id_origen] 
            if destino != id_destino
        ]
        
        eliminada = len(self.conexiones[id_origen]) < conexiones_originales
        
        # Si es bidireccional, eliminar también destino -> origen
        if bidireccional:
            self.conexiones[id_destino] = [
                (destino, distancia) 
                for destino, distancia in self.conexiones[id_destino] 
                if destino != id_origen
            ]
        
        return eliminada
    
    def obtener_vecinos(self, id_parada):
        """
        Obtiene las paradas directamente conectadas a una parada.
        Complejidad: O(1)
        
        Args:
            id_parada (str): ID de la parada
            
        Returns:
            list: Lista de tuplas (id_destino, distancia) o None si no existe
        """
        if id_parada not in self.paradas:
            return None
        return self.conexiones[id_parada]
    
    def parada_existe(self, id):
        """
        Verifica si una parada existe en el grafo.
        
        Args:
            id (str): ID de la parada
            
        Returns:
            bool: True si existe, False en caso contrario
        """
        return id in self.paradas
    
    def obtener_parada(self, id):
        """
        Obtiene una parada por su ID.
        
        Args:
            id (str): ID de la parada
            
        Returns:
            Parada: Objeto Parada o None si no existe
        """
        return self.paradas.get(id)
    
    def obtener_todas_paradas(self):
        """
        Obtiene todas las paradas del grafo.
        
        Returns:
            list: Lista de objetos Parada
        """
        return list(self.paradas.values())
    
    def obtener_todas_conexiones(self):
        """
        Obtiene todas las conexiones del grafo.
        
        Returns:
            list: Lista de tuplas (id_origen, id_destino, distancia)
        """
        conexiones_lista = []
        for id_origen in self.conexiones:
            for id_destino, distancia in self.conexiones[id_origen]:
                conexiones_lista.append((id_origen, id_destino, distancia))
        return conexiones_lista
    
    def numero_paradas(self):
        """
        Retorna el número de paradas en el grafo.
        
        Returns:
            int: Número de vértices
        """
        return len(self.paradas)
    
    def numero_conexiones(self):
        """
        Retorna el número de conexiones en el grafo.
        
        Returns:
            int: Número de aristas
        """
        return sum(len(conexiones) for conexiones in self.conexiones.values())
    
    def esta_vacio(self):
        """
        Verifica si el grafo está vacío.
        
        Returns:
            bool: True si no hay paradas, False en caso contrario
        """
        return len(self.paradas) == 0
    
    def mostrar_red(self):
        """
        Muestra una representación visual de toda la red de transporte.
        """
        if self.esta_vacio():
            print("\nLa red de transporte esta vacia.")
            return
        
        print("\n" + "="*60)
        print("RED DE TRANSPORTE URBANO".center(60))
        print("="*60)
        print(f"\nTotal de paradas: {self.numero_paradas()}")
        print(f"Total de conexiones: {self.numero_conexiones()}")
        print("\n" + "-"*60)
        print("PARADAS Y SUS CONEXIONES:")
        print("-"*60)
        
        for id_parada in sorted(self.paradas.keys()):
            parada = self.paradas[id_parada]
            print(f"\n{parada}")
            
            if self.conexiones[id_parada]:
                print("  Conecta con:")
                for id_destino, distancia in sorted(self.conexiones[id_parada]):
                    destino = self.paradas[id_destino]
                    print(f"    -> {destino.nombre} ({id_destino}): {distancia} km")
            else:
                print("  (Sin conexiones)")
        
        print("\n" + "="*60)
    
    def __str__(self):
        """
        Representación en cadena del grafo.
        
        Returns:
            str: Descripción del grafo
        """
        return f"Grafo de Transporte: {self.numero_paradas()} paradas, {self.numero_conexiones()} conexiones"
    
    def __repr__(self):
        """
        Representación oficial del grafo para debugging.
        
        Returns:
            str: Representación técnica del grafo
        """
        return f"Grafo(paradas={self.numero_paradas()}, conexiones={self.numero_conexiones()})"

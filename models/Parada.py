"""
Módulo Parada
Define la clase Parada que representa un nodo en el grafo de transporte urbano.
Cada parada es un punto de conexión en la red de transporte.
"""

class Parada:
    """
    Representa una parada de autobús en la red de transporte urbano.
    
    Atributos:
        id (str): Identificador único de la parada
        nombre (str): Nombre descriptivo de la parada
        coordenadas (tuple): Opcional - tupla (x, y) para representar la posición geográfica
    """
    
    def __init__(self, id, nombre, coordenadas=None):
        """
        Inicializa una nueva parada.
        
        Args:
            id (str): Identificador único de la parada
            nombre (str): Nombre de la parada
            coordenadas (tuple, opcional): Coordenadas (x, y) de la parada
        """
        self.id = id
        self.nombre = nombre
        self.coordenadas = coordenadas
    
    def __str__(self):
        """
        Representación en cadena de la parada.
        
        Returns:
            str: Cadena con el ID y nombre de la parada
        """
        if self.coordenadas:
            return f"Parada {self.id}: {self.nombre} (Coord: {self.coordenadas})"
        return f"Parada {self.id}: {self.nombre}"
    
    def __repr__(self):
        """
        Representación oficial de la parada para debugging.
        
        Returns:
            str: Representación técnica de la parada
        """
        return f"Parada(id='{self.id}', nombre='{self.nombre}', coordenadas={self.coordenadas})"
    
    def __eq__(self, other):
        """
        Compara dos paradas por su ID.
        
        Args:
            other (Parada): Otra parada a comparar
            
        Returns:
            bool: True si tienen el mismo ID, False en caso contrario
        """
        if not isinstance(other, Parada):
            return False
        return self.id == other.id
    
    def __hash__(self):
        """
        Genera un hash basado en el ID de la parada.
        Permite usar paradas en sets y como claves de diccionarios.
        
        Returns:
            int: Hash del ID de la parada
        """
        return hash(self.id)
    
    def obtener_info(self):
        """
        Obtiene información detallada de la parada.
        
        Returns:
            dict: Diccionario con la información de la parada
        """
        return {
            'id': self.id,
            'nombre': self.nombre,
            'coordenadas': self.coordenadas
        }

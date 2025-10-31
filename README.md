# Aplicación práctica de estructuras de datos (Árboles vs Grafos)

## Objetivo de aprendizaje
Analizar un problema del mundo real, determinar la estructura de datos más apropiada (árbol o grafo) y desarrollar una solución en Python, justificando técnica y conceptualmente la elección realizada.

## Instrucciones generales
1. El alumno debe elegir y resolver solo uno de los dos problemas planteados.
2. En cada caso, analizar, justificar y programar la estructura elegida (árbol o grafo) según las características del problema.
3. Incluir:
    - Análisis del problema y elección de la estructura.
    - Justificación técnica detallada.
    - Diseño conceptual (nodos, relaciones y operaciones principales).
    - Implementación completa en Python.
    - Video breve (3–5 minutos) mostrando la ejecución del programa y explicando la solución.
4. Se permite el uso de cualquier entorno de desarrollo (VS Code, IDLE, Jupyter, Replit, etc.).

---

## Problema 1 — Sistema de Clasificación de Conocimiento

### Contexto
Una institución educativa desea organizar su repositorio digital de conocimiento. Cada área de estudio contiene múltiples disciplinas; cada disciplina posee temas; los temas se subdividen en subtemas y, finalmente, en recursos de aprendizaje (videos, documentos, evaluaciones).

### Requerimientos
- Permitir agregar, eliminar y recorrer elementos de la jerarquía.
- Mostrar las rutas desde un área raíz hasta un recurso específico.
- Facilitar búsquedas y organización de contenido.

### Tareas
1. Analizar si el problema se modela mejor con un árbol o con un grafo.
2. Justificar la elección en función de las relaciones, jerarquías y conexiones existentes.
3. Diseñar conceptualmente la estructura (nodos, relaciones, operaciones).
4. Implementar el modelo en Python incluyendo las operaciones principales (insertar, eliminar, buscar, recorrer, obtener ruta).

---

## Problema 2 — Red de Transporte Urbano

### Contexto
Modelar la red de transporte público de una ciudad. Las paradas de autobús son nodos y las rutas entre ellas son conexiones. Algunas rutas son bidireccionales, otras unidireccionales, y cada ruta tiene una distancia asociada.

### Requerimientos
- Agregar paradas y conectar rutas (dirigidas o no).
- Registrar la distancia asociada a cada conexión.
- Calcular la ruta más corta entre dos puntos.

### Tareas
1. Analizar si el problema se modela mejor con un árbol o con un grafo.
2. Justificar la elección con base en las características de las conexiones y caminos posibles.
3. Diseñar conceptualmente la estructura (tipos de nodos, relaciones y operaciones).
4. Implementar la solución en Python incluyendo funciones para agregar, conectar y calcular rutas (p. ej. Dijkstra).

---

## Entrega del parcial
El estudiante deberá entregar:
1. Archivo `.py` o `.ipynb` con el programa desarrollado.
2. Documento PDF (máx. 2 páginas) que incluya:
    - Análisis del problema.
    - Justificación técnica de la estructura elegida.
    - Diseño conceptual (diagrama o pseudocódigo).
3. Enlace al video donde se muestre la ejecución del programa y se explique su funcionamiento.

---

## Sugerencias para la entrega
- Nombre del repositorio o archivo: `Ejercicio-Tercer-Parcial`.
- Incluya ejemplos de uso y un pequeño dataset de prueba.
- Mantenga el código documentado y con instrucciones claras para ejecutar.
- El PDF debe ser conciso y directo: 1–2 páginas con diagramas o pseudocódigo esenciales.

---

# SOLUCIÓN DEL PROBLEMA 2 — RED DE TRANSPORTE URBANO

## 1. Análisis del Problema: ¿Árbol o Grafo?

### **Respuesta: GRAFO**

El problema se modela mejor con un **grafo dirigido y ponderado** por las siguientes razones:

#### ¿Por qué NO es un árbol?
- **Los árboles no permiten ciclos**: En una red de transporte, las rutas forman circuitos cerrados donde se puede volver al punto de origen.
- **En un árbol solo existe un camino único entre dos nodos**: En el transporte urbano pueden existir múltiples rutas alternativas entre dos paradas.
- **Los árboles tienen estructura jerárquica estricta**: Las paradas de autobús no tienen una relación padre-hijo; todas están al mismo nivel.
- **Los árboles no soportan conexiones arbitrarias**: Una parada puede conectarse con múltiples paradas sin restricciones jerárquicas.

#### ¿Por qué SÍ es un grafo?
- ✅ **Múltiples caminos**: Entre dos paradas puede existir más de una ruta posible (directo o con transbordos).
- ✅ **Ciclos permitidos**: Las rutas de transporte forman circuitos cerrados (ej: líneas circulares).
- ✅ **Conexiones no jerárquicas**: No existe una parada "raíz" ni relaciones de dependencia.
- ✅ **Rutas bidireccionales y unidireccionales**: Algunas calles permiten tráfico en ambos sentidos, otras solo en uno (calles de un solo sentido).
- ✅ **Sin nodo raíz**: No hay una parada principal desde la cual deriven todas las demás.
- ✅ **Ponderación**: Cada ruta tiene una distancia/peso asociado.

---

## 2. Justificación Técnica Detallada

### **Tipo de grafo seleccionado**: Grafo **dirigido** y **ponderado**

### **Características técnicas**:

#### **Nodos (Vértices)** 
Representan las **paradas de autobús**.
- **Atributos**: 
  - `id`: Identificador único de la parada (str)
  - `nombre`: Nombre descriptivo de la parada (str)
  - `coordenadas`: (x, y) - Opcional para visualización

#### **Aristas (Edges)** 
Representan las **conexiones/rutas** entre paradas.
- **Atributos**: 
  - `origen`: Parada de inicio
  - `destino`: Parada de llegada
  - `distancia`: Peso de la arista (float) - representa km o tiempo
  - `es_bidireccional`: bool - indica si la ruta va en ambos sentidos

#### **Ponderación** 
Cada arista tiene un **peso** que puede representar:
- Distancia en kilómetros
- Tiempo estimado de viaje
- Costo del trayecto
- Cualquier otra métrica relevante

#### **Dirección** 
- **Grafo dirigido** para soportar rutas unidireccionales (calles de un solo sentido).
- Las rutas bidireccionales se representan con **dos aristas**: A→B y B→A.

### **Ventajas de usar un grafo**:
1. ✅ Permite modelar **cualquier topología** de red de transporte.
2. ✅ Soporta **algoritmos de búsqueda de camino más corto** (Dijkstra, A*, Bellman-Ford).
3. ✅ **Flexible** para agregar/eliminar rutas sin afectar la estructura general.
4. ✅ Representa **fielmente las conexiones del mundo real**.
5. ✅ Permite **detectar rutas alternativas** en caso de bloqueos.

---

## 3. Diseño Conceptual

### **Estructura de datos**

```python
Parada (Nodo):
  - id: str                    # Identificador único
  - nombre: str                # Nombre de la parada
  - coordenadas: (x, y)        # Opcional para visualización

Ruta (Arista):
  - origen: Parada             # Parada de salida
  - destino: Parada            # Parada de llegada
  - distancia: float           # Peso de la arista (km)
  - es_bidireccional: bool     # True si va en ambos sentidos

Grafo (Red de Transporte):
  - paradas: dict[id -> Parada]                          # Diccionario de paradas
  - conexiones: dict[id_origen -> list[(id_destino, distancia)]]  # Lista de adyacencia
```

### **Representación: Lista de Adyacencia**

Elegimos **lista de adyacencia** porque es más eficiente para grafos dispersos (como las redes de transporte):

```python
{
  "A": [("B", 5.0), ("C", 3.2)],    # A conecta con B (5km) y C (3.2km)
  "B": [("D", 2.1)],                # B conecta con D (2.1km)
  "C": [("B", 1.5), ("D", 4.0)],    # C conecta con B (1.5km) y D (4km)
  "D": [("A", 6.3)]                 # D conecta con A (6.3km)
}
```

**Ventajas de la lista de adyacencia**:
- Espacio: O(V + E) - eficiente para grafos dispersos
- Acceso a vecinos: O(1)
- Iteración sobre conexiones: O(grado del nodo)

### **Operaciones principales y su complejidad**

| Operación | Complejidad | Descripción |
|-----------|-------------|-------------|
| `agregar_parada(id, nombre)` | O(1) | Añade un nuevo nodo al grafo |
| `eliminar_parada(id)` | O(V + E) | Elimina una parada y todas sus conexiones |
| `conectar_paradas(origen, destino, distancia, bidireccional)` | O(1) | Crea una arista entre dos paradas |
| `desconectar_paradas(origen, destino)` | O(E) | Elimina una conexión específica |
| `obtener_vecinos(parada_id)` | O(1) | Retorna las paradas directamente conectadas |
| `calcular_ruta_mas_corta(origen, destino)` | O((V+E) log V) | Encuentra el camino óptimo (Dijkstra) |
| `mostrar_red()` | O(V + E) | Visualiza todas las paradas y conexiones |

Donde:
- V = número de vértices (paradas)
- E = número de aristas (rutas/conexiones)

---

## 4. Algoritmo de Dijkstra (Pseudocódigo)

**Objetivo**: Encontrar el camino más corto entre dos paradas.

```
FUNCIÓN dijkstra(grafo, origen, destino):
    // Inicialización
    distancias = {parada: ∞ para cada parada en grafo}
    distancias[origen] = 0
    previos = {}  // Para reconstruir el camino
    cola_prioridad = [(0, origen)]  // (distancia, parada)
    visitados = conjunto_vacío
    
    MIENTRAS cola_prioridad NO esté vacía:
        distancia_actual, parada_actual = extraer_mínimo(cola_prioridad)
        
        SI parada_actual ya fue visitada:
            CONTINUAR
        
        visitados.agregar(parada_actual)
        
        // ¿Llegamos al destino?
        SI parada_actual == destino:
            RETORNAR reconstruir_ruta(previos, destino), distancia_actual
        
        // Explorar vecinos
        PARA CADA (vecino, peso) EN grafo[parada_actual]:
            nueva_distancia = distancia_actual + peso
            
            SI nueva_distancia < distancias[vecino]:
                distancias[vecino] = nueva_distancia
                previos[vecino] = parada_actual
                cola_prioridad.agregar((nueva_distancia, vecino))
    
    RETORNAR "No hay ruta disponible", ∞

FUNCIÓN reconstruir_ruta(previos, destino):
    ruta = []
    actual = destino
    
    MIENTRAS actual existe en previos:
        ruta.agregar_al_inicio(actual)
        actual = previos[actual]
    
    ruta.agregar_al_inicio(actual)  // Agregar el origen
    RETORNAR ruta
```

**Complejidad temporal**: O((V + E) log V) usando heap/cola de prioridad  
**Complejidad espacial**: O(V)

---

## 5. Plan de Implementación en Python

### **Estructura de archivos**

```
Ejercicio-Tercer-Parcial/
│
├── models/
│   ├── Parada.py          # Clase para representar paradas
│   └── Grafo.py           # Clase para el grafo de transporte
│
├── services/
│   └── RutaService.py     # Algoritmo de Dijkstra y búsqueda de rutas
│
├── utils/
│   ├── Validaciones.py    # Validaciones de entrada
│   └── Teclado.py         # Utilidades para entrada de usuario
│
├── Main.py                # Programa principal con menú interactivo
└── README.md              # Este archivo
```

### **Funcionalidades del programa**

1. ✅ **Agregar paradas** - Crear nuevos nodos en el grafo
2. ✅ **Eliminar paradas** - Remover nodos y sus conexiones
3. ✅ **Conectar paradas** (unidireccional o bidireccional) - Crear aristas
4. ✅ **Desconectar rutas** - Eliminar aristas específicas
5. ✅ **Calcular ruta más corta** - Implementación de Dijkstra
6. ✅ **Mostrar todas las paradas** - Listar nodos
7. ✅ **Mostrar todas las conexiones** - Listar aristas
8. ✅ **Visualizar la red completa** - Vista general del grafo
9. ✅ **Cargar datos de prueba** - Dataset predefinido para demostración

### **Dataset de prueba**

Red de transporte de ejemplo con 6 paradas:

```
Paradas:
- Centro (A)
- Universidad (B)
- Hospital (C)
- Mercado (D)
- Parque (E)
- Terminal (F)

Rutas (bidireccionales):
Centro ↔ Universidad (3.5 km)
Centro ↔ Hospital (2.0 km)
Universidad ↔ Mercado (4.2 km)
Hospital ↔ Mercado (1.8 km)
Mercado ↔ Parque (3.0 km)
Parque ↔ Terminal (5.5 km)

Rutas (unidireccionales):
Universidad → Terminal (8.0 km)
Terminal → Centro (6.5 km)
```

---

## 6. Diagrama Conceptual

```
        3.5          4.2
    A ←---→ B ------→ D
    ↑ ↓           ↗ ↓ ↖ ↓
    │ │      1.8 ╱  │ ╲ │ 3.0
  6.5 2.0      ╱   ↓  ╲↓ ↓
    │ │      ╱      E ←→ F
    │ └→ C ←╯         5.5
    │         ↖ 8.0
    └─────F ←────B

Leyenda:
  ←→  : Ruta bidireccional
  →   : Ruta unidireccional
  Números: Distancia en kilómetros
```

---

## Resumen Ejecutivo

**Problema**: Modelar una red de transporte urbano  
**Estructura elegida**: **Grafo dirigido y ponderado**  
**Representación**: Lista de adyacencia  
**Algoritmo principal**: Dijkstra para ruta más corta  
**Complejidad de búsqueda**: O((V+E) log V)  

**Justificación**: Un grafo es la estructura natural para redes de transporte porque permite ciclos, múltiples caminos, conexiones no jerárquicas, y rutas con dirección y peso variable. Un árbol no sería apropiado por sus restricciones estructurales (sin ciclos, un solo camino entre nodos, jerarquía estricta).

---

## Instrucciones de Ejecución

```bash
# Clonar el repositorio
git clone https://github.com/JuanPabloFloresDiaz/Ejercicio-Tercer-Parcial.git

# Navegar al directorio
cd Ejercicio-Tercer-Parcial

# Ejecutar el programa
python3 Main.py
```

El programa mostrará un menú interactivo con todas las opciones disponibles.

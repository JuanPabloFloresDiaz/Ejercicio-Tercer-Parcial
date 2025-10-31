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

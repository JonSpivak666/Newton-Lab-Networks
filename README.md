# Newton Lab Networks

## Laboratory for Network Optimization and Graph Theory

https://newtonlabneckworks.streamlit.app/

Newton Lab Networks es una aplicación desarrollada con **Python**, **Streamlit**, **NetworkX**, **Plotly** y **Pandas** para la resolución y visualización interactiva de problemas clásicos de optimización en redes.

El objetivo del proyecto es proporcionar una plataforma abierta para estudiar, experimentar y resolver modelos fundamentales de teoría de redes e investigación de operaciones sin depender de software propietario.

La aplicación permite construir redes, importar datos desde archivos externos, ejecutar algoritmos de optimización y visualizar gráficamente las soluciones obtenidas.

---

# Problemas que resuelve esta herramienta

Newton Lab Networks permite resolver cuatro de los problemas más importantes de la teoría de redes.

## Ruta más corta

Determina la trayectoria de costo mínimo entre un nodo origen y un nodo destino.

Aplicaciones:

- Planeación de rutas de transporte.
- Sistemas de navegación.
- Redes de telecomunicaciones.
- Logística y distribución.

---

## Árbol de expansión mínima

Determina la forma más económica de conectar todos los nodos de una red.

Aplicaciones:

- Redes eléctricas.
- Redes hidráulicas.
- Redes de fibra óptica.
- Infraestructura de transporte.

---

## Flujo máximo

Determina la máxima cantidad de flujo que puede transportarse desde una fuente hasta un sumidero respetando las capacidades de la red.

Aplicaciones:

- Redes de suministro.
- Redes de agua potable.
- Sistemas de transporte.
- Redes de telecomunicaciones.

---

## Flujo a costo mínimo

Determina cómo satisfacer demandas y ofertas minimizando simultáneamente el costo total de transporte.

Aplicaciones:

- Logística.
- Planeación de cadenas de suministro.
- Distribución de mercancías.
- Problemas de transporte.

---

# Módulos disponibles

La aplicación incluye actualmente los siguientes módulos:

## Ruta más corta

Algoritmos implementados:

- Dijkstra.
- Bellman-Ford.

Características:

- Edición manual de redes.
- Importación desde CSV.
- Importación desde Excel.
- Visualización interactiva.
- Exportación de resultados.

---

## Árbol de expansión mínima

Algoritmos implementados:

- Kruskal.
- Prim.
- Borůvka / Sollin.

Características:

- Redes no dirigidas.
- Visualización del árbol óptimo.
- Exportación de resultados.

---

## Flujo máximo

Algoritmos implementados:

- Edmonds-Karp.
- Shortest Augmenting Path.
- Preflow Push.

Características:

- Cálculo del flujo máximo.
- Obtención del corte mínimo.
- Visualización de arcos utilizados.
- Exportación de resultados.

---

## Flujo a costo mínimo

Características:

- Nodos de oferta.
- Nodos de demanda.
- Nodos de transbordo.
- Restricciones de capacidad.
- Minimización de costos.

---

# Fundamentos matemáticos

Una red puede representarse mediante un grafo:

$$
G=(N,A)
$$

donde:

- $N$ representa el conjunto de nodos.
- $A$ representa el conjunto de arcos o aristas.

Dependiendo del problema, cada arco puede poseer:

- peso;
- capacidad;
- costo unitario.

---

# Problema de Ruta Más Corta

Sea una red ponderada:

$$
G=(N,A)
$$

El objetivo consiste en encontrar una trayectoria que minimice el costo total entre un nodo origen y un nodo destino.

La formulación puede expresarse como:

$$
\min \sum_{(i,j)\in A} c_{ij}x_{ij}
$$

donde:

- $c_{ij}$ representa el costo asociado al arco $(i,j)$.
- $x_{ij}=1$ si el arco pertenece a la ruta óptima.
- $x_{ij}=0$ en caso contrario.

---

# Problema del Árbol de Expansión Mínima

El objetivo consiste en conectar todos los nodos de una red minimizando el peso total de las aristas seleccionadas.

La función objetivo es:

$$
\min \sum_{(i,j)\in A} c_{ij}x_{ij}
$$

sujeta a:

- conectividad;
- ausencia de ciclos.

Un árbol de expansión mínima contiene exactamente:

$$
|N|-1
$$

aristas.

---

# Problema de Flujo Máximo

Sea una red dirigida con capacidades asociadas a cada arco:

$$
u_{ij}
$$

La función objetivo consiste en maximizar el flujo transportado desde una fuente $s$ hacia un sumidero $t$.

$$
\max v
$$

sujeto a las restricciones de capacidad:

$$
0 \le x_{ij} \le u_{ij}
$$

y a las ecuaciones de conservación de flujo:

$$
\sum_j x_{ij} - \sum_j x_{ji} = 0
$$

para todos los nodos intermedios.

donde:

- $x_{ij}$ representa el flujo transportado por el arco $(i,j)$.
- $u_{ij}$ representa la capacidad máxima del arco.
- $v$ representa el valor total del flujo enviado desde la fuente hacia el sumidero.

---

# Problema de Flujo a Costo Mínimo

El objetivo consiste en satisfacer las demandas de la red minimizando simultáneamente el costo total de transporte.

La función objetivo es:

$$
\min \sum_{(i,j)\in A} c_{ij}x_{ij}
$$

sujeta a la conservación de flujo:

$$
\sum_j x_{ij} - \sum_j x_{ji} = b_i
$$

y a las restricciones de capacidad:

$$
0 \le x_{ij} \le u_{ij}
$$

donde:

- $b_i > 0$ representa un nodo de oferta.
- $b_i < 0$ representa un nodo de demanda.
- $b_i = 0$ representa un nodo de transbordo.
- $u_{ij}$ representa la capacidad máxima del arco.
- $c_{ij}$ representa el costo unitario asociado al arco.
- $x_{ij}$ representa el flujo transportado a través del arco.

Este modelo constituye la base matemática de numerosos problemas de logística, transporte, distribución de mercancías y cadenas de suministro.

---

# Instalación

Clonar el repositorio:

```bash
git clone https://github.com/JonSpivak666/Newton-Lab-Networks.git
```

Entrar al directorio del proyecto:

```bash
cd Newton-Lab-Networks
```

Crear entorno virtual:

```bash
python -m venv .venv
```

Activar entorno virtual.

## macOS / Linux

```bash
source .venv/bin/activate
```

## Windows

```bash
.venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

# Cómo usar la herramienta

Ejecutar la aplicación:

```bash
streamlit run app.py
```

Una vez iniciada la aplicación:

1. Seleccionar el módulo de optimización.
2. Cargar un archivo CSV o Excel o crear la red manualmente.
3. Configurar los parámetros del problema.
4. Ejecutar el algoritmo correspondiente.
5. Visualizar los resultados.
6. Exportar los resultados en formato CSV o Excel.

---

# Formato de entrada para arcos

```csv
source,target,weight,capacity,cost
A,B,4,0,0
A,C,2,0,0
B,C,1,0,0
```

---

# Formato de entrada para nodos

```csv
node,supply
S1,20
S2,15
D1,-10
D2,-25
```

Convención utilizada:

- Oferta positiva.
- Demanda negativa.
- Transbordo igual a cero.

---

# Tecnologías utilizadas

- Python
- Streamlit
- NetworkX
- Plotly
- Pandas
- NumPy
- OpenPyXL
- OR-Tools
- PuLP

---

# Aplicaciones

Newton Lab Networks puede utilizarse en:

- Ingeniería civil.
- Ingeniería industrial.
- Investigación de operaciones.
- Logística.
- Transporte.
- Redes hidráulicas.
- Redes eléctricas.
- Telecomunicaciones.
- Docencia universitaria.
- Optimización de infraestructuras.

---

# Licencia

Este proyecto se distribuye bajo la licencia MIT.

Consulte el archivo `LICENSE` para más información.

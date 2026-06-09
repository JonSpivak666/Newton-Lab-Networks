# Fundamentos matemáticos

Newton Lab Networks es una aplicación para resolver problemas clásicos de optimización en redes.

Una red se modela como un grafo:

$$
G = (N, A)
$$

donde:

- $N$ es el conjunto de nodos.
- $A$ es el conjunto de arcos o aristas.

Dependiendo del problema, cada arco puede tener:

- peso;
- capacidad;
- costo unitario.

## Ruta más corta

El problema de ruta más corta busca encontrar una trayectoria de costo mínimo entre un nodo origen y un nodo destino.

La función objetivo puede escribirse como:

$$
\min \sum_{(i,j)\in A} c_{ij}x_{ij}
$$

donde:

- $x_{ij}=1$ si el arco pertenece a la ruta.
- $x_{ij}=0$ en otro caso.

## Árbol de expansión mínima

El problema del árbol de expansión mínima consiste en conectar todos los nodos de una red no dirigida sin formar ciclos y minimizando el peso total de las aristas seleccionadas.

La función objetivo puede expresarse como:

$$
\min \sum_{(i,j)\in A} c_{ij}x_{ij}
$$

donde:

- $c_{ij}$ representa el peso asociado al arco $(i,j)$.
- $x_{ij}$ indica si la arista pertenece o no al árbol.

Un árbol de expansión mínima debe contener exactamente:

$$
|N|-1
$$

aristas.

## Flujo máximo

El problema de flujo máximo busca determinar la mayor cantidad posible de flujo que puede enviarse desde una fuente $s$ hasta un sumidero $t$, respetando las restricciones de capacidad de cada arco.

La función objetivo es:

$$
\max v
$$

sujeta a las restricciones de capacidad:

$$
0 \le x_{ij} \le u_{ij}
$$

donde:

- $x_{ij}$ es el flujo que circula por el arco $(i,j)$.
- $u_{ij}$ es la capacidad máxima permitida.

Además, en todos los nodos intermedios debe cumplirse la conservación de flujo.

## Flujo a costo mínimo

El problema de flujo a costo mínimo busca satisfacer simultáneamente las ofertas y demandas de una red minimizando el costo total de transporte.

La función objetivo es:

$$
\min \sum_{(i,j)\in A} c_{ij}x_{ij}
$$

donde:

- $c_{ij}$ es el costo unitario asociado al arco $(i,j)$.
- $x_{ij}$ es el flujo enviado por dicho arco.

La conservación de flujo en cada nodo se expresa mediante:

$$
\sum_j x_{ij} - \sum_j x_{ji} = b_i
$$

donde:

- $b_i > 0$ representa un nodo de oferta.
- $b_i < 0$ representa un nodo de demanda.
- $b_i = 0$ representa un nodo de transbordo.

Esta formulación constituye la base matemática de los problemas clásicos de transporte, distribución logística, redes de suministro y sistemas de flujo sobre redes.
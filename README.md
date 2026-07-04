# junipersort

![tests](https://github.com/ahmedelarabip8/junipersort/actions/workflows/tests.yml/badge.svg)

Ordena, agrupa y recorta listas de diccionarios.

## Uso

```python
from ordenar import por_clave

por_clave([{"n": 2}, {"n": 1}], "n")  # [{"n": 1}, {"n": 2}]
```

## Estructura

```
ordenar.py  modulo principal
tests/      tests con pytest
docs/       notas de diseno
```

## API

| funcion | que devuelve |
| --- | --- |
| `por_clave(filas, clave, inverso)` | las filas ordenadas por una clave |
| `por_claves(filas, claves)` | las filas ordenadas por varias claves en orden |
| `agrupa(filas, clave)` | las filas repartidas en un diccionario por el valor de una clave |
| `extremos(filas, clave)` | la fila con el valor mas bajo y la del mas alto |
| `saca(filas, claves)` | las filas con solo las claves pedidas |
| `unicas(filas, clave)` | la primera fila de cada valor de la clave |

## Medir

El banco de pruebas vive en `bench/` y se lanza como modulo, siempre desde la raiz del repo:

```
python -m bench.medir
```

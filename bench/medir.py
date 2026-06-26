"""Mide por_claves() sobre muchas filas.

Se ejecuta desde la raiz del repo para que `ordenar` este en la ruta:

    python -m bench.medir
"""
import random
import time

from ordenar import agrupa, por_claves


def main():
    filas = [{"grupo": random.randrange(50), "valor": random.random()}
             for _ in range(200000)]
    arranque = time.perf_counter()
    por_claves(filas, ["grupo", "valor"])
    medio = time.perf_counter()
    grupos = agrupa(filas, "grupo")
    fin = time.perf_counter()
    print("por_claves : %d filas en %.3f s" % (len(filas), medio - arranque))
    print("agrupa     : %d grupos en %.3f s" % (len(grupos), fin - medio))


if __name__ == "__main__":
    main()

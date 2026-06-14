"""Orden y agrupacion de listas de diccionarios."""

from __future__ import annotations

__all__ = ["agrupa", "extremos", "por_clave", "por_claves", "saca", "unicas"]


def por_clave(filas: list, clave: str,
              inverso: bool = False) -> list:
    """Ordena por una clave; las filas que no la tienen van al final."""
    presentes = [f for f in filas if clave in f]
    ausentes = [f for f in filas if clave not in f]
    ordenadas = sorted(presentes, key=lambda f: f[clave], reverse=inverso)
    return ordenadas + ausentes


def por_claves(filas: list, claves: list) -> list:
    """Ordena por varias claves; la primera es la que mas manda."""
    for c in claves:
        if any(c not in f for f in filas):
            raise KeyError("todas las filas necesitan %r" % c)
    return sorted(filas, key=lambda f: tuple(f[c] for c in claves))


def agrupa(filas: list, clave: str) -> dict:
    """Reparte las filas segun el valor de una clave."""
    grupos = {}
    for f in filas:
        grupos.setdefault(f.get(clave), []).append(f)
    return grupos


def extremos(filas: list, clave: str) -> tuple:
    """La fila con el valor mas bajo y la del mas alto."""
    if not any(clave in f for f in filas):
        raise ValueError("ninguna fila tiene la clave %r" % clave)
    con_valor = [f for f in filas if clave in f]
    ordenadas = sorted(con_valor, key=lambda f: f[clave])
    return ordenadas[0], ordenadas[-1]


def saca(filas: list, claves: list) -> list:
    """Deja en cada fila solo las claves pedidas, en ese orden."""
    return [{c: f[c] for c in claves if c in f} for f in filas]


def unicas(filas: list, clave: str) -> list:
    """Se queda con la primera fila de cada valor de la clave."""
    vistas, salida = set(), []
    for f in filas:
        valor = f.get(clave)
        if valor not in vistas:
            vistas.add(valor)
            salida.append(f)
    return salida

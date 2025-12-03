"""Orden y agrupacion de listas de diccionarios."""

__all__ = ["agrupa", "por_clave", "por_claves"]


def por_clave(filas, clave, inverso=False):
    """Ordena por una clave; las filas que no la tienen van al final."""
    presentes = [f for f in filas if clave in f]
    ausentes = [f for f in filas if clave not in f]
    ordenadas = sorted(presentes, key=lambda f: f[clave], reverse=inverso)
    return ordenadas + ausentes


def por_claves(filas, claves):
    """Ordena por varias claves; la primera es la que mas manda."""
    for c in claves:
        if any(c not in f for f in filas):
            raise KeyError("todas las filas necesitan %r" % c)
    return sorted(filas, key=lambda f: tuple(f[c] for c in claves))


def agrupa(filas, clave):
    """Reparte las filas segun el valor de una clave."""
    grupos = {}
    for f in filas:
        grupos.setdefault(f.get(clave), []).append(f)
    return grupos

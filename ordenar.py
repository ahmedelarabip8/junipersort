def por_clave(filas, clave, inverso=False):
    """Ordena por una clave; las filas que no la tienen van al final."""
    presentes = [f for f in filas if clave in f]
    ausentes = [f for f in filas if clave not in f]
    ordenadas = sorted(presentes, key=lambda f: f[clave], reverse=inverso)
    return ordenadas + ausentes

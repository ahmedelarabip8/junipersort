# Notas de diseno

`por_clave()` deja al final las filas sin la clave en vez de
petar. Los datos que llegan de fuera vienen incompletos mas veces de lo que
gustaria, y una lista ordenada con los huecos al final se puede pintar; una
excepcion a media pagina, no.

`por_claves()` si exige la clave en todas las filas, y ahi el
KeyError es lo correcto: si se pide un orden por dos columnas y una no esta,
el resultado no significaria nada.

`agrupa()` mete bajo None las filas sin la clave en lugar de
saltarselas. Asi el numero de filas de los grupos suma siempre el total, que
es lo que se comprueba cuando los numeros no cuadran.

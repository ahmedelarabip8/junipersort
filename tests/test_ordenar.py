from ordenar import por_clave


def test_por_clave_ordena():
    assert por_clave([{"n": 2}, {"n": 1}], "n") == [{"n": 1}, {"n": 2}]


def test_por_clave_al_reves():
    filas = por_clave([{"n": 1}, {"n": 2}], "n", inverso=True)
    assert filas[0] == {"n": 2}


def test_por_clave_deja_al_final_lo_que_no_la_tiene():
    filas = por_clave([{"otra": 1}, {"n": 2}], "n")
    assert filas[-1] == {"otra": 1}

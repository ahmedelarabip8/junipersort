import pytest

from ordenar import agrupa, extremos, por_clave, por_claves, saca, unicas


def test_por_clave_ordena():
    assert por_clave([{"n": 2}, {"n": 1}], "n") == [{"n": 1}, {"n": 2}]


def test_por_clave_al_reves():
    filas = por_clave([{"n": 1}, {"n": 2}], "n", inverso=True)
    assert filas[0] == {"n": 2}


def test_por_clave_deja_al_final_lo_que_no_la_tiene():
    filas = por_clave([{"otra": 1}, {"n": 2}], "n")
    assert filas[-1] == {"otra": 1}


def test_por_claves_desempata_con_la_segunda():
    filas = [{"a": 1, "b": 2}, {"a": 1, "b": 1}]
    assert por_claves(filas, ["a", "b"])[0]["b"] == 1


def test_por_claves_da_prioridad_a_la_primera():
    filas = [{"a": 2, "b": 1}, {"a": 1, "b": 9}]
    assert por_claves(filas, ["a", "b"])[0]["a"] == 1


def test_por_claves_se_queja_si_falta_la_clave():
    with pytest.raises(KeyError):
        por_claves([{"a": 1}], ["b"])


def test_agrupa_junta_lo_que_repite():
    grupos = agrupa([{"t": "a"}, {"t": "b"}, {"t": "a"}], "t")
    assert len(grupos["a"]) == 2 and len(grupos["b"]) == 1


def test_agrupa_mete_en_none_lo_que_no_la_tiene():
    assert list(agrupa([{"otra": 1}], "t")) == [None]


def test_extremos():
    filas = [{"n": 3}, {"n": 1}, {"n": 2}]
    assert extremos(filas, "n") == ({"n": 1}, {"n": 3})


def test_extremos_sin_la_clave():
    with pytest.raises(ValueError):
        extremos([{"otra": 1}], "n")


def test_saca_solo_las_claves_pedidas():
    assert saca([{"a": 1, "b": 2}], ["b"]) == [{"b": 2}]


def test_saca_no_inventa_las_que_faltan():
    assert saca([{"a": 1}], ["a", "b"]) == [{"a": 1}]


def test_unicas_quita_los_repetidos():
    filas = [{"n": 1, "d": "a"}, {"n": 1, "d": "b"}, {"n": 2, "d": "c"}]
    assert unicas(filas, "n") == [{"n": 1, "d": "a"}, {"n": 2, "d": "c"}]


def test_unicas_respeta_el_orden_de_llegada():
    filas = [{"n": 2}, {"n": 1}, {"n": 2}]
    assert [f["n"] for f in unicas(filas, "n")] == [2, 1]

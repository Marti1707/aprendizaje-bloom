from bloom.reglas import calcular_promedio, riesgo


def test_promedio_lista_normal():
    assert calcular_promedio([10, 20, 30]) == 20.0


def test_promedio_con_none():
    assert calcular_promedio([10, None, 30]) == 20.0


def test_promedio_lista_vacia():
    assert calcular_promedio([]) == 0.0


def test_riesgo_en_umbral_no_es_riesgo():
    assert riesgo([18.0]) is False


def test_riesgo_sobre_umbral_es_riesgo():
    assert riesgo([18.1]) is True


def test_riesgo_lista_vacia_es_desconocido():
    assert riesgo([]) is None


def test_riesgo_solo_none_es_desconocido():
    assert riesgo([None]) is None

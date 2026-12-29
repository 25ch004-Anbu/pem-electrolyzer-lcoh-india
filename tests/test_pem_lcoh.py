import numpy as np

from pem_lcoh.pem import city_lcoh, pem_cell_voltage


def test_polarization_monotonic_and_sec_range():
    v = pem_cell_voltage(np.array([0.2, 1.0, 2.0]))
    assert v[0] < v[1] < v[2]
    assert 1.3 < v[1] < 2.2
    c = city_lcoh("Bhuj", 0.34, 0.03)
    assert 40.0 < c["SEC_kWh_kg"] < 70.0

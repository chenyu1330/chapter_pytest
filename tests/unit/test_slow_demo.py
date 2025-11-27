# tests/unit/test_slow_demo.py
import time

def test_slow_case():
    time.sleep(0.6)
    assert 1 == 1

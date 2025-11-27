# tests/api/test_user_api.py

def test_something(base_url):
    assert base_url.startswith("https://")

import pytest

@pytest.mark.prod_only
def test_heavy_e2e_case():
    # 假装这是一个只在生产环境才跑的重型用例
    assert 1 == 1
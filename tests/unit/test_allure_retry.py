import pytest
import allure

@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.flaky(reruns=3, reruns_delay=2)
def test_flaky_case():
    # 假装这是个偶尔失败的用例
    import random
    assert random.random() > 0.3

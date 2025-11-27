# import pytest
#
# @pytest.fixture
# def sample_list():
#     print("\n[setup] create sample_list")
#     return [1, 2, 3]

# import pytest
# @pytest.fixture
# def sample_list():
#     return [1, 2, 3]
#
# def test_1(sample_list):
#     assert sum(sample_list) == 6

import pytest
call_times = 0

@pytest.fixture(scope="function")
def resource_func_scope():
    global call_times
    call_times += 1
    print(f"[function scope] call_times = {call_times}")
    return call_times

@pytest.fixture(scope="module")
def resource_module_scope():
    print("[module scope] init once")
    return {"conn": "I am a db connection"}

def test_a(resource_func_scope, resource_module_scope):
    assert "conn" in resource_module_scope

def test_b(resource_func_scope, resource_module_scope):
    assert resource_module_scope["conn"] == "I am a db connection"

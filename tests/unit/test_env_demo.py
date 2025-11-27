# tests/unit/test_env_demo.py

def test_env_fixture(env):
    assert env in ("dev", "test", "prod")

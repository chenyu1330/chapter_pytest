# pytest_plugins/env_plugin.py
import pytest

def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="run tests against given environment: dev / test / prod",
    )

@pytest.fixture(scope="session")
def env(request):
    return request.config.getoption("--env")

def pytest_collection_modifyitems(config, items):
    env = config.getoption("--env")
    if env != "prod":
        skip_prod = pytest.mark.skip(reason=f"prod_only test skipped on env={env}")
        for item in items:
            if "prod_only" in item.keywords:
                item.add_marker(skip_prod)

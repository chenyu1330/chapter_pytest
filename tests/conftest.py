# import pytest
# import random
#
# @pytest.fixture(autouse=True)
# def set_random_seed():
#     print("\n[autouse] set random seed = 42")
#     random.seed(42)

import pytest

def pytest_addoption(parser):
    """
    添加命令行参数：--env
    用法示例：
      pytest --env=dev
      pytest --env=prod
    默认值是 dev
    """
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="run tests against given environment: dev / test / prod",
    )


@pytest.fixture(scope="session")
def env(request):
    """
    提供一个 session 级别的 fixture，返回当前的 env。
    在测试里直接用 env 参数即可拿到命令行传入的值。
    """
    return request.config.getoption("--env")

def pytest_collection_modifyitems(config, items):
    """
    在收集完所有测试用例后被调用。
    这里可以：
      - 重新排序 items
      - 给某些用例加标记
      - 跳过某些用例
    """
    env = config.getoption("--env")

    # 如果不是 prod 环境，就把所有 @pytest.mark.prod_only 的用例标记为 skip
    if env != "prod":
        skip_prod = pytest.mark.skip(reason=f"prod_only test skipped on env={env}")
        for item in items:
            if "prod_only" in item.keywords:
                item.add_marker(skip_prod)

# def pytest_collection_modifyitems(config, items):
#     env = config.getoption("--env")
#     if env != "prod":
#         skip_prod = pytest.mark.skip(reason=f"prod_only test skipped on env={env}")
#         for item in items:
#             if "prod_only" in item.keywords:
#                 item.add_marker(skip_prod)

import time

def pytest_runtest_setup(item):
    # 在每个测试用例运行前，记录开始时间
    item._start_time = time.time()


def pytest_runtest_makereport(item, call):
    """
    每个测试阶段(setup/call/teardown)结束都会被调用。
    我们关心的是 call 阶段（真正执行测试函数的阶段）。
    """
    if call.when == "call":
        duration = time.time() - getattr(item, "_start_time", time.time())
        if duration > 0.5:
            # 这里只是简单打印，你也可以写日志、计入统计等
            # print(f"\n[SLOW TEST] {item.nodeid} took {duration:.3f}s")
            print(f"\n[SLOW TEST] {item.nodeid} took {duration:.3f}s")

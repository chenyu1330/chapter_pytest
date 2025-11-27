import pytest
call_times = 1

@pytest.fixture(scope="module")
def numbers():
    global call_times
    print("call times=", call_times)
    call_times += 1
    return [1,2,3,4,5]

def test_sum(numbers):
    assert sum(numbers) == 15

def test_max(numbers):
    assert max(numbers) == 5

def test_min(numbers):
    assert min(numbers) == 1

@pytest.fixture
def temp_config_file(tmp_path):
    # 创建 config.yaml，写入一些内容
    file_path = tmp_path / "config.yaml"
    file_path.write_text("hello pytest")
    # yield 这个路径
    yield file_path
    # yield 后打印一句话，模拟“清理动作”
    print("[teardown] remove file")

def test_read_file(temp_config_file):
    content = temp_config_file.read_text()
    assert content == "hello pytest"

@pytest.fixture
def base_db_url():
    return "sqlite:///:memory:"

@pytest.fixture
def base_db_conn(base_db_url):
    return {"url": base_db_url}

@pytest.fixture
def user_dao(base_db_url):
    class Client:
        def __init__(self, base_db_url):
            self.base_db_url = base_db_url

        def get_user(self, user_id):
            return {"id": user_id, "name": "Tom"}

    return Client(base_db_url)

def test_get_user(user_dao):
    assert user_dao.get_user(1)["name"] == "Tom"

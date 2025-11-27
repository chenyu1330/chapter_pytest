# tests/test_allure_demo.py
import pytest
import allure

# @allure.title("登录成功 - 正确用户名密码")
@allure.title("登录成功 - 正确用户名密码")
def test_login_success():
    assert 1 == 1

@allure.title("登录失败 - 密码：{password}")
@pytest.mark.parametrize("password", ["123456", "wrongpass"])
def test_login_fail(password):
    # 这里随便写点断言
    assert len(password) > 0

# def test_login_with_steps():
#     with allure.step("打开登录页面"):
#         # 这里可以是真实的浏览器操作，先用 pass 占位
#         pass
#
#     with allure.step("输入用户名和密码"):
#         username = "admin"
#         password = "123456"
#         assert username == "admin"
#
#     with allure.step("点击登录并检查结果"):
#         logged_in = True
#         assert logged_in

def test_login_with_steps():
    with allure.step("打开登录页面"):
        pass

    with allure.step("输入用户名和密码"):
        username = "admin"
        password = "123456"
        assert username == "admin"

    with allure.step("点击登录并检查结果"):
        logged_in = True
        assert logged_in

@allure.step("验证用户名为：{username}")
def check_username(username):
    assert username  # 简单校验非空


def test_login_with_step_functions():
    with allure.step("准备数据"):
        username = "admin"

    check_username(username)  # 这一行在报告里会显示成一个 Step

@allure.link("https://example.com/requirement/login", name="登录需求文档")
@allure.issue("BUG-1234", "登录按钮错位")           # 指向缺陷系统
@allure.testcase("TEST-5678", "登录用例设计文档")  # 指向测试用例平台
def test_login_with_links():
    assert True

@allure.epic("用户系统")          # 较大的业务域
@allure.feature("登录模块")       # 模块级
@allure.story("正常登录场景")     # 具体场景 / 用户故事
def test_login_story():
    assert True

@allure.title("登录成功 - 正确用户名密码")
@allure.description("""
前置条件：
1. 用户已在系统中注册
2. 浏览器已打开登录页面

步骤：
1. 输入正确用户名
2. 输入正确密码
3. 点击登录按钮

预期：
- 登录成功，跳转到首页
""")
def test_login_description():
    assert True

@allure.tag("smoke", "login", "ui")
def test_with_tags():
    assert True





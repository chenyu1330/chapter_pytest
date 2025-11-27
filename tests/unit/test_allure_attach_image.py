import allure
from allure_commons.types import AttachmentType

def test_attach_image():
    # 这里可以是你自动化脚本截好的图，这里先假设已经有这个文件
    img_path = "tests/resources/login_failed.png"

    # 方法1：通过文件路径附加
    allure.attach.file(
        img_path,
        name="登录失败截图",
        attachment_type=AttachmentType.PNG
    )

    # 方法2：读成 bytes 再附加（了解一下）
    # with open(img_path, "rb") as f:
    #     allure.attach(f.read(), "登录失败截图-bytes", AttachmentType.PNG)

    assert False, "故意失败看看报告里的截图"

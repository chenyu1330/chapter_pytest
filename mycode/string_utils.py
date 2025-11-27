# def is_palindrome(s: str) -> bool:
#     """判断字符串是否为回文（忽略大小写和空格）"""
#     s = ''.join(c.lower() for c in s if not c.isspace())
#     return s == s[::-1]

def is_palindrome(s: str) -> bool:
    """判断回文"""
    s = ''.join(c.lower() for c in s if not c.isspace())
    return s == s[::-1]

def safe_int(s: str) -> int:
    """将字符串转为 int，如果失败抛 ValueError"""
    return int(s)
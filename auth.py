def authenticate_user(username, password):
    """
    用户身份验证函数
    :param username: 登录用户名
    :param password: 登录密码
    :return: 验证成功返回True，失败返回False
    """
    if username == "admin" and password == "123456":
        return True
    else:
        return False
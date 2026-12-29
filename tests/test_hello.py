from hello_user import hello


def test_default():
    assert hello() == "Hello, user!"


def test_name():
    assert hello("Ana") == "Hello, Ana!"

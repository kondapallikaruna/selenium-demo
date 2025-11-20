import pytest


@pytest.fixture(autouse=True, scope="module")
def greet():
    print("good morning")
    yield
    print("good evdening")

class Testsample:

    def test_login(self ):
        print("login executing")

    def test_signup(self ):
        print("signup executing")

class TestExample:

    def test_reg(self):
        print("reg executing")

    def test_logout(self):
        print("logout executing")


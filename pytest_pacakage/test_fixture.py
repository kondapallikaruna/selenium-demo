# def outer(func):
#     def wrapper(*args, **kwargs):
#         print("Good morning")
#         func(*args, **kwargs)
#     return wrapper
#
#
# @outer
# def login():
#     print("login executing")
#
# login()

##############################################################################################################
import pytest

@pytest.fixture()
def greet():
    print("Good morning")

def test_login(greet):
    print("login executing")

def test_logout(greet):
    print("logout executing")


##############################################################################################################

@pytest.fixture()
def greet():
    print("Good morning")

@pytest.fixture()
def spam():
    print("Hello world")

def test_login(greet, spam):
    print("login executing")

def test_logout(greet, spam):
    print("logout executing")














































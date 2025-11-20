# def test_login():
#     print("Login Test")
#
# def test_output():
#     print("Output Test")

# def test_login():
#     print("login executing")
#
# def signup():
#     print("signup executing")
#
# def test_logout():
#     print("logout executing")



# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
#


#######################################################################################

# class Sample:
#
# #     def test_login(self):
# #         print("login executing")
# #
# #     def test_signup(self):
# #         print("signup executing")
# #
# #     def test_logout(self):
# #         print("logout executing")
# #
#
# #######################################################################################
#
# # class TestSample:
# #
# #     def login(self):
# #         print("login executing")
# #
# #     def signup(self):
# #         print("signup executing")
# #
# #     def logout(self):
# #         print("logout executing")
#
# ############################################################################
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# s_obj = TestSample()
# s_obj.test_login()
# s_obj.test_signup()
# s_obj.test_logout()


#############################################################################################
#
# class TestSample:
#
#     def test_login(self, name):
#         print("login executing")
#
# ## collected 1 item
# ## test_basics.py::TestSample::test_login          ERROR

#######################################################################################
#
# class TestSample:
#
#     def __init__(self):
#         pass
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")


#
#
#
# import time
#
#
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains



import pytest

@pytest.fixture()
def greet():
    print("good morning")

def test_login(greet):
    print("login executing")

def test_logout(greet):
    print("logout executing")
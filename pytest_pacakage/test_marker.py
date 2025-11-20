import pytest



# def test_login():
#     print("login executing")
#
# @pytest.mark.sanity
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.sanity
# def test_reg():
#     print("reg executing")
#
# def test_logout():
#     print("logout executing")
#
#########################################################################

# @pytest.mark.sanity
# def test_login():
#     print("login executing")
#
# @pytest.mark.smoke
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.regression
# def test_reg():
#     print("reg executing")
#
# @pytest.mark.sanity
# def test_logout():
#     print("logout executing")
#


###################################################################################

@pytest.mark.smoke
@pytest.mark.sanity
def test_login():
    print("login executing")

@pytest.mark.smoke
def test_signup():
    print("signup executing")

@pytest.mark.sanity
@pytest.mark.regression
def test_reg():
    print("reg executing")

@pytest.mark.smoke
@pytest.mark.regression
def test_logout():
    print("logout executing")





#
# @pytest.mark.sanity
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_reg(self):
#         print("reg executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")

## All the attributes of the TestSample class belongs to sanity

###################################################################################

class TestSample:

    @pytest.mark.sanity
    def test_login(self):
        print("login executing")

    def test_reg(self):
        print("reg executing")

    @pytest.mark.smoke
    def test_signup(self):
        print("signup executing")

    @pytest.mark.sanity
    def test_logout(self):
        print("logout executing")



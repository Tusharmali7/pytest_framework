import allure
import pytest

@allure.epic("NOPCommerce")
@allure.suite("Functional Mark Test")
@allure.feature("Marking check Test")
@allure.story("Mark Page Test")
@pytest.mark.Smoke_test
def test_title_verification1():
        print("Mark test 1 passed")

@pytest.mark.Smoke_test
def test_title_verification2():
    print("Mark test 1 passed")

@pytest.mark.Sanity_test
def test_title_verification3():
        print("Mark test 1 passed")

@pytest.mark.reg_test
def test_title_verification4():
    print("Mark test 1 passed")

@pytest.mark.fixture_Test
def test_title_verification5(login_to_gmail): #using fixture first login_to_gmail function will be called.
    print("Mark test 5 passed")

#use fixture on method level,passing fixture name in method
class TestFixtureScope:

    @pytest.mark.fixture2_test
    def test_fixture_1(self, connect_to_db):
        print("Mark test 6 passed")

    @pytest.mark.fixture2_test
    def test_fixture_2(self, login_to_gmail):
        print("Mark test 7 passed")

#common fixture
@pytest.mark.common_test                  #mentioning this on class it will work for class and exe. all function from class.
@pytest.mark.usefixtures("connect_to_db") #use fixture on class level
class TestFixtureCommon:

    def test_fixture_1(self):
        print("Mark test 8 passed")

    def test_fixture_2(self):
        print("Mark test 9 passed")
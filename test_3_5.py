from files.function import validate_password
import pytest


@pytest.mark.parametrize("password", ["asd123A_-!#@", "1234567A", "1 2345 A"])
def test_valid_pass(password):
    assert validate_password(password)


@pytest.mark.parametrize("password", ["", "a1A", "123456A"])
def test_invalid_lenght(password):
    assert not validate_password(password)


@pytest.mark.parametrize("password", ["Asdfghjklp;-=", "Abcdefgsaasd"])
def test_dont_have_digit(password):
    assert not validate_password(password)


@pytest.mark.parametrize("password", ["!asdfghjklp123!", "a 23456789"])
def test_dont_have_upper_symb(password):
    assert not validate_password(password)


@pytest.mark.parametrize("password",
                         [123456789, None, (1, 2), ["112764A!85"], True])
def test_type_error(password):
    with pytest.raises(TypeError):
        validate_password(password)

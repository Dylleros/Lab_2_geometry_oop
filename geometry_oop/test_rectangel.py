from rectangle import Rectangle
from pytest import raises

def test_valid_init():
    r = Rectangle(2, 6, x=3, y=-5)
    assert r.width == 2
    assert r.height == 6
    assert r.x == 3
    assert r.y == -5

def test_valid_setter():
    r = Rectangle(2,6)
    
    r.width = 3
    assert r.width == 3
    
    r.height = 7
    assert r.height == 7

def test_invalid_setter():
    r = Rectangle(2,6)

    with raises(ValueError):
        r.width = 0
    assert r.width == 2

    with raises(ValueError):
        r.height = 0
    assert r.height == 6

    with raises(TypeError):
        r.width = "1"
    assert r.width == 2

    with raises(TypeError):
        r.height = "3"
    assert r.height == 6

def test_is_square():
    r = Rectangle(2,2)
    assert r.is_square() is True
    assert Rectangle(4,2).is_square() is False

def test_eq():
    r = Rectangle(2,4)
    assert (r == Rectangle(2, 4, x=3, y=4)) is True
    assert (r == Rectangle(3,4)) is False
    assert (r == Rectangle(2,5)) is False
    assert (r == Rectangle(4, 2, x=3, y=4)) is False







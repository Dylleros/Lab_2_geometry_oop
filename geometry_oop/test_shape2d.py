from shape2d import Shape2D
from pytest import raises
from circle import Circle
from rectangle import Rectangle

def test_valid_init():
    s = Shape2D(-2,4.5)
    assert s.x == -2
    assert s.y == 4.5
    
def test_default_init():
    s = Shape2D()
    assert s.x == 0
    assert s.y == 0

def test_invalid_init():
    with raises(TypeError):
        Shape2D(2, "4")

    with raises(TypeError):
        Shape2D("2", 4)

def test_valid_setters():
    s = Shape2D(-2, 4.5)
    s.x = 2
    s.y = 5
    assert s.x == 2
    assert s.y == 5

def test_invalid_setters():
    s = Shape2D(-2, 4.5)

    with raises(TypeError):
        s.x = "2"
    assert s.x == -2

    with raises(TypeError):
        s.y = "4,5"
    assert s.y == 4.5

def test_translate():
    s = Shape2D(2, 4.5)
    s.translate(3, -1.5)
    assert s.x == 5
    assert s.y == 3

def test_invalid_translate():
    s = Shape2D(5,3)
   
    with raises(TypeError):
         s.translate("4", 2)
    assert s.x == 5
    assert s.y == 3

    with raises(TypeError):
         s.translate(4, "2")
    assert s.x == 5
    assert s.y == 3

def test_different_areas():
    c = Circle(radius=1)
    r = Rectangle(2, 2)
    assert (r > c) is True
    assert (c <= r) is True
    assert (c > r) is False
    assert (r <= c) is False

def test_same_areas():
    r1 = Rectangle(3, 4)
    r2 = Rectangle(2, 6)
    assert (r1 < r2) is False
    assert (r1 <= r2) is True
    assert (r1 > r2) is False
    assert (r1 >= r2) is True

def test_invalid_comparison():
    c1 = Circle(radius=1)
    with raises(TypeError):
        c1 > "Not a Shape2D"



    

    


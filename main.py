    from abc import ABC, abstractmethod
    import math

    class BasicShape(ABC):
        def __init__(self, name="Shape"):
            self._name = name
            self._area = 0.0

        @property
        def name(self):
            return self._name

        @name.setter
        def name(self, value):
            self._name = value

        @property
        def area(self):
            return self._area

        @area.setter
        def area(self, value):
            self._area = value

        @abstractmethod
        def calc_area(self):
            pass

    class Circle(BasicShape):
        def __init__(self, x, y, r, n="Circle"):
            super().__init__(n)
            self._x_center = x
            self._y_center = y
            self._radius = r
            self.calc_area()

        @property
        def x_center(self):
            return self._x_center

        @property
        def y_center(self):
            return self._y_center

        @property
        def radius(self):
            return self._radius

        @radius.setter
        def radius(self, value):
            self._radius = value
            self.calc_area()

        def calc_area(self):
            self.area = math.pi * self._radius ** 2

    class Rectangle(BasicShape):
        def __init__(self, l, w, n="Rectangle"):
            super().__init__(n)
            self._length = l
            self._width = w
            self.calc_area()

        @property
        def length(self):
            return self._length

        @length.setter
        def length(self, value):
            self._length = value
            self.calc_area()

        @property
        def width(self):
            return self._width

        @width.setter
        def width(self, value):
            self._width = value
            self.calc_area()

        def calc_area(self):
            self.area = self._length * self._width

    class Square(Rectangle):
        def __init__(self, s, n="Square"):
            self._side = s
            super().__init__(s, s, n)
            self.name = n  # Use property setter instead of set_name

        @property
        def side(self):
            return self._side

        @side.setter
        def side(self, value):
            self._side = value
            self._length = value
            self._width = value
            self.calc_area()

    # Test program
    def main():
        # Create list of shapes
        shapes = [
            Circle(0, 0, 4, "Circle_1"),
            Circle(2, 3, 9, "Circle_2"),
            Rectangle(10, 20, "Rectangle_1"),
            Rectangle(15, 40, "Rectangle_2"),
            Square(10, "Square")
        ]

        # Polymorphism check
        print("--- Polymorphism check ---")
        for shape in shapes:
            print(f"{shape.name} Area = {shape.area:.5f}")

        # Getter/setter check
        print("\n--- Getter/setter check ---")

        # Circle test
        circle = shapes[0]  # Circle_1
        print(f"{circle.name} Current: {circle.radius} {circle.area:.5f}")
        circle.radius = circle.radius * 2
        print(f"{circle.name} Doubled: {circle.radius} {circle.area:.5f}")

        # Rectangle test
        rectangle = shapes[2]  # Rectangle_1
        print(f"{rectangle.name} Current: {rectangle.length} {rectangle.width} {rectangle.area:.0f}")
        rectangle.length = rectangle.length * 2
        rectangle.width = rectangle.width * 2
        print(f"{rectangle.name} Doubled: {rectangle.length} {rectangle.width} {rectangle.area:.0f}")

        # Square test
        square = shapes[4]  # Square
        print(f"{square.name} Current: {square.side} {square.area:.0f}")
        square.side = square.side * 2
        print(f"{square.name} Doubled: {square.side} {square.area:.0f}")

    if __name__ == "__main__":
        main()
"""Starter unit tests for Lab Programming Exercise 3.

Run with: python -m unittest test_1.py

The tests for unfinished tasks will raise NotImplementedError until you
complete day1.py. Add more tests for the boundary and reference cases
listed in the lab handout.
"""

import unittest

import day1


class TestProgrammingDay1(unittest.TestCase):
    def test_point_constructor(self):
        point = day1.Point(3, 4)
        self.assertEqual(3, point.x)
        self.assertEqual(4, point.y)

    # Task 1
    def test_distance_to(self):
        first = day1.Point(0, 0)
        second = day1.Point(3, 4)

        self.assertEqual(5.0, first.distance_to(second))
        # TODO: Test negative coordinates, a point against itself,
        # reversing the order, and no mutation.
        self.assertAlmostEqual(29.4108823397, (day1.Point(-1, 10)).distance_to(day1.Point(-25, -7)))
        self.assertEqual(0.0, second.distance_to(second))
        self.assertEqual(5.0, second.distance_to(first))
        self.assertEqual((0, 0), (first.x, first.y))
        self.assertEqual((3, 4), (second.x, second.y))

    # Task 2
    def test_translate(self):
        point = day1.Point(2, 5)
        result = point.translate(3, -2)

        self.assertEqual(5, point.x)
        self.assertEqual(3, point.y)
        self.assertEqual(None, result)
        # TODO: Test zero and negative offsets, aliasing, and
        # two independent points.
        self.assertEqual(None, point.translate(0, 0))
        self.assertEqual(None, point.translate(-12, -4))
        point2 = day1.Point(2, 5)
        result2 = point2.translate(3, -2)
        self.assertFalse(point2 == point)
        alias = point
        self.assertEqual(True, alias is point)

    # Task 3A
    def test_x_coordinates(self):
        points = [day1.Point(1, 2), day1.Point(3, 4), day1.Point(-2, 5)]

        self.assertEqual([1, 3, -2], day1.x_coordinates(points))
        # TODO: Test an empty list, one point, and no mutation.
        empty = []
        self.assertEqual([], day1.x_coordinates(empty))
        self.assertEqual([3], day1.x_coordinates([day1.Point(3, 1)]))
        self.assertEqual((1, 2), (points[0].x, points[0].y))
        self.assertEqual((3, 4), (points[1].x, points[1].y))
        self.assertEqual((-2, 5), (points[2].x, points[2].y))

    # Task 3B
    def test_are_in_positive_quadrant(self):
        first = day1.Point(1, 2)
        second = day1.Point(-3, 4)
        third = day1.Point(5, 6)

        result = day1.are_in_positive_quadrant([first, second, third])

        self.assertEqual(2, len(result))
        self.assertEqual(True, result[0] is first)
        self.assertEqual(True, result[1] is third)
        # TODO: Test axes, an empty list, and no mutation.
        x_axis = day1.Point(3, 0)
        y_axis = day1.Point(0, -5)
        self.assertEqual([], day1.are_in_positive_quadrant([x_axis, y_axis]))
        self.assertEqual([], day1.are_in_positive_quadrant([day1.Point(0, -3), day1.Point(-12, 5), day1.Point(-7, -8)]))
        self.assertEqual(1, len(day1.are_in_positive_quadrant([day1.Point(3, 4)])))
        self.assertEqual([], day1.are_in_positive_quadrant([]))
        self.assertIs(result[0], first)

    # Task 4A
    def test_add_point(self):
        path = day1.PointPath("Walk")
        point = day1.Point(0, 0)
        result = path.add_point(point)

        self.assertEqual(1, len(path.points))
        self.assertEqual(True, path.points[0] is point)
        self.assertEqual(None, result)
        # TODO: Test several points and preservation of order.
        point1 = day1.Point(1, 2)
        path.add_point(point1)
        point2 = day1.Point(3, 4)
        path.add_point(point2)
        point3 = day1.Point(-5, 6)
        path.add_point(point3)
        self.assertEqual(path.points, [point, point1, point2, point3])

    # Task 4B
    def test_total_length(self):
        path = day1.PointPath("Walk")
        # Set up the path directly so this test concentrates on total_length.
        path.points = [day1.Point(0, 0), day1.Point(3, 4), day1.Point(6, 4)]

        self.assertEqual(8.0, path.total_length())
        # TODO: Test empty and one-point paths and no mutation.
        empty_path = day1.PointPath("Empty")
        empty_path.points = []
        self.assertEqual(0.0, empty_path.total_length())
        path1 = day1.PointPath("Single")
        path1.points = [day1.Point(5, -6)]
        self.assertEqual(0.0, path1.total_length())

if __name__ == "__main__":
    unittest.main()

import unittest

import common


class CommonTests(unittest.TestCase):
    def test_coordinate_order_and_hemispheres(self):
        expected = "08:30:00 S 009:15:00 W "
        self.assertEqual(common.strLatLon((-8.5, -9.25)), expected)
        self.assertEqual(common.strLonLat((-9.25, -8.5)), expected)
        self.assertEqual(common.strLatLon((0, 0)), "00:00:00 N 000:00:00 E ")

    def test_rounding_carries_into_minutes_and_degrees(self):
        self.assertEqual(common.decimal_degrees_to_dms(12 + 59.9 / 3600), (12, 1, 0))
        self.assertEqual(common.decimal_degrees_to_dms(12.99999), (13, 0, 0))

    def test_distance_and_bearing(self):
        self.assertEqual(common.geo_distance(50, 8, 50, 8), (0, 0))
        for angle in (90, 270):
            with self.subTest(angle=angle):
                point = common.geo_destination(50, 8, angle, 1.5)
                distance_cm, bearing = common.geo_distance(50, 8, *point)
                self.assertAlmostEqual(distance_cm, 150000, delta=0.01)
                self.assertAlmostEqual(bearing, angle)

    def test_height_overlap_is_symmetric_and_excludes_shared_boundary(self):
        first = {"floor_ft": 100, "ceiling_ft": 300}
        for floor, ceiling, expected in [(100, 300, True), (150, 200, True),
                                         (200, 400, True), (300, 400, False),
                                         (400, 500, False)]:
            with self.subTest(floor=floor, ceiling=ceiling):
                second = {"floor_ft": floor, "ceiling_ft": ceiling}
                self.assertEqual(common.intersectsInHeight(first, second), expected)
                self.assertEqual(common.intersectsInHeight(second, first), expected)

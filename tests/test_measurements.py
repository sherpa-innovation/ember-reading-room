import pytest

from reading_room.measurements import area_mm2, distance_mm


def test_distance_uses_each_axis_spacing_and_rounds_to_a_tenth():
    assert distance_mm((0, 0), (3, 4), (1.0, 1.0)) == 5.0
    assert distance_mm((0, 0), (10, 0), (0.5, 0.8)) == 5.0
    assert distance_mm((0, 0), (1, 1), (0.7, 0.7)) == 1.0


def test_area_of_an_outline_in_square_millimetres():
    square = [(0, 0), (0, 10), (10, 10), (10, 0)]
    assert area_mm2(square, (0.5, 0.5)) == 25.0


@pytest.mark.parametrize("spacing", [(0, 1), (-1, 1), (float("nan"), 1), (1,)])
def test_a_bad_pixel_spacing_is_refused(spacing):
    with pytest.raises(ValueError, match="pixel spacing"):
        distance_mm((0, 0), (1, 1), spacing)


def test_an_outline_needs_three_points():
    with pytest.raises(ValueError):
        area_mm2([(0, 0), (1, 1)], (1, 1))

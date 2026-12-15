"""Claude-ийн бичсэн тестүүд: зааг утга, алдааны зам, parametrize."""

import pytest

import calc


@pytest.mark.parametrize(
    "score, expected",
    [(100, "A"), (90, "A"), (89.99, "B"), (80, "B"), (79.99, "C"), (70, "C"),
     (69.99, "D"), (60, "D"), (59.99, "F"), (0, "F")],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01, -100, 1000])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    "scores, expected",
    [([95], 4.0), ([95, 85, 75, 65, 50], 2.0), ([90, 80], 3.5), ([0], 0.0)],
)
def test_gpa(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], [101], [90, -1]])
def test_gpa_invalid(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [(4, 15, False, 100), (3.8, 15, False, 100), (3.8, 14, False, 70),
     (3.79, 15, False, 70), (3.4, 12, False, 70), (3.4, 11, False, 50),
     (3.39, 12, False, 50), (3.0, 0, False, 50), (2.99, 20, False, 0),
     (0, 0, False, 0), (4, 30, True, 0)],
)
def test_scholarship(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("gpa_val, credits", [(-0.01, 10), (4.01, 10), (3.0, -1)])
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "parts, expected",
    [((0, 0, 0, 0, 0), 0), ((10, 40, 10, 10, 30), 100), ((8, 35, 7, 9, 25), 84)],
)
def test_total_score_valid(parts, expected):
    assert calc.total_score(*parts) == expected


@pytest.mark.parametrize(
    "parts",
    [
        (-1, 20, 5, 5, 15), (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(
            (5, 41, 5, 5, 15),
            marks=pytest.mark.xfail(strict=True, reason="calc.py алдаа: lab 40-өөс их байхыг хүлээн авна"),
        ),
        (5, 51, 5, 5, 15),
        (5, 20, -1, 5, 15), (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15), (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1), (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid(parts):
    with pytest.raises(ValueError):
        calc.total_score(*parts)


# --- 2-р давталт: мөр/салаа дутуугүй тул зааг утгыг нягтруулсан ---
@pytest.mark.parametrize(
    "parts",
    [(10.01, 0, 0, 0, 0), (0, -0.01, 0, 0, 0), (0, 0, 10.01, 0, 0),
     (0, 0, 0, 10.01, 0), (0, 0, 0, 0, 30.01)],
)
def test_total_score_just_outside(parts):
    with pytest.raises(ValueError):
        calc.total_score(*parts)


@pytest.mark.parametrize("field, top", enumerate([10, 40, 10, 10, 30]))
def test_total_score_single_field_at_max(field, top):
    parts = [0] * 5
    parts[field] = top
    assert calc.total_score(*parts) == top

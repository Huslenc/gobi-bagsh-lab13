import pytest

from calc import gpa, letter_grade, scholarship, total_score

XFAIL = pytest.mark.xfail(strict=True, reason="calc.py алдаа: lab дээд зааг 40 биш 50")


# ---------------------------------------------------------------------------
# 1. letter_grade: 90-100 -> A, 80-89.99 -> B, 70-79.99 -> C,
#    60-69.99 -> D, 0-59.99 -> F; гадуур бол ValueError
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (100, "A"),
        (99.999, "A"),
        (90.001, "A"),
        (90, "A"),
        (89.999, "B"),
        (89.99, "B"),
        (80.001, "B"),
        (80, "B"),
        (79.999, "C"),
        (79.99, "C"),
        (70.001, "C"),
        (70, "C"),
        (69.999, "D"),
        (69.99, "D"),
        (60.001, "D"),
        (60, "D"),
        (59.999, "F"),
        (59.99, "F"),
        (0.001, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_dense_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "bad_score",
    [-1e-9, -0.01, -1, -100, 100 + 1e-9, 100.01, 101, 150],
)
def test_letter_grade_out_of_range_raises(bad_score):
    with pytest.raises(ValueError):
        letter_grade(bad_score)


# ---------------------------------------------------------------------------
# 2. gpa: A=4, B=3, C=2, D=1, F=0; хоосон жагсаалтад ValueError
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("scores", "expected_gpa"),
    [
        ([100], 4.0),
        ([90], 4.0),
        ([89.99], 3.0),
        ([80], 3.0),
        ([79.99], 2.0),
        ([70], 2.0),
        ([69.99], 1.0),
        ([60], 1.0),
        ([59.99], 0.0),
        ([0], 0.0),
        ([95, 85, 75, 65, 50], 2.0),
        ([100, 0], 2.0),
    ],
)
def test_gpa_dense_boundaries(scores, expected_gpa):
    assert gpa(scores) == pytest.approx(expected_gpa)


@pytest.mark.parametrize(
    "empty_or_invalid",
    [[], [-1e-9], [-1], [100 + 1e-9], [105], [90, -0.01], [90, 100.01]],
)
def test_gpa_empty_or_invalid_scores_raises(empty_or_invalid):
    with pytest.raises(ValueError):
        gpa(empty_or_invalid)


# ---------------------------------------------------------------------------
# 3. scholarship:
#    - has_violation=True -> 0
#    - gpa >= 3.8 ба credits >= 15 -> 100
#    - gpa >= 3.4 ба credits >= 12 -> 70
#    - gpa >= 3.0 -> 50
#    - бусад -> 0
#    - gpa 0-4, credits 0+ гадуур -> ValueError
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # 100% зааг
        (3.8, 15, False, 100),
        (3.801, 15, False, 100),
        (4.0, 15, False, 100),
        # gpa >= 3.8 боловч credits < 15 -> 70% (credits >= 12 тул)
        (3.8, 14, False, 70),
        (3.8, 12, False, 70),
        # 70% зааг
        (3.799, 15, False, 70),
        (3.4, 12, False, 70),
        (3.401, 12, False, 70),
        # gpa >= 3.4 боловч credits < 12 -> 50% (gpa >= 3.0 тул)
        (3.4, 11, False, 50),
        (3.4, 1, False, 50),
        (3.4, 0, False, 50),
        # 50% зааг
        (3.399, 12, False, 50),
        (3.0, 0, False, 50),
        (3.001, 11, False, 50),
        # 0% зааг
        (2.999, 20, False, 0),
        (2.99, 15, False, 0),
        (0.0, 0, False, 0),
        (0.0, 15, False, 0),
        # Зөрчилтэй тохиолдол (has_violation=True)
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 10, True, 0),
    ],
)
def test_scholarship_dense_boundaries(gpa_val, credits, has_violation, expected):
    assert scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-1e-9, 15, False),
        (-0.01, 15, False),
        (4.0 + 1e-9, 15, False),
        (4.01, 15, False),
        (3.5, -1e-9, False),
        (3.5, -0.01, False),
        (3.5, -1, False),
        (3.0, -1, True),
    ],
)
def test_scholarship_out_of_range_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# 4. total_score: att 0-10, lab 0-40, quiz1 0-10, quiz2 0-10, exam 0-30;
#    гадуур бол ValueError; буцаах утга 0-100 хооронд байна
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (1, 1, 1, 1, 1, 5),
        (9, 39, 9, 9, 29, 95),
        (10, 40, 10, 10, 30, 100),
        (0.01, 0.01, 0.01, 0.01, 0.01, 0.05),
        (9.99, 39.99, 9.99, 9.99, 29.99, 99.95),
    ],
)
def test_total_score_valid_dense_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        # att: 0-10
        (-1e-9, 20, 5, 5, 15),
        (-0.01, 20, 5, 5, 15),
        (10 + 1e-9, 20, 5, 5, 15),
        (10.01, 20, 5, 5, 15),
        # lab: 0-40 (суулгасан алдаа: 40.001, 40.01, 41, 50)
        (5, -1e-9, 5, 5, 15),
        (5, -0.01, 5, 5, 15),
        pytest.param(5, 40 + 1e-9, 5, 5, 15, marks=XFAIL),
        pytest.param(5, 40.01, 5, 5, 15, marks=XFAIL),
        pytest.param(5, 41, 5, 5, 15, marks=XFAIL),
        pytest.param(5, 50, 5, 5, 15, marks=XFAIL),
        # quiz1: 0-10
        (5, 20, -1e-9, 5, 15),
        (5, 20, -0.01, 5, 15),
        (5, 20, 10 + 1e-9, 5, 15),
        (5, 20, 10.01, 5, 15),
        # quiz2: 0-10
        (5, 20, 5, -1e-9, 15),
        (5, 20, 5, -0.01, 15),
        (5, 20, 5, 10 + 1e-9, 15),
        (5, 20, 5, 10.01, 15),
        # exam: 0-30
        (5, 20, 5, 5, -1e-9),
        (5, 20, 5, 5, -0.01),
        (5, 20, 5, 5, 30 + 1e-9),
        (5, 20, 5, 5, 30.01),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)

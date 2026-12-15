"""calc.py-гийн шинж чанарт суурилсан тестүүд. Oracle: модулийн спецификаци."""

import pytest
from hypothesis import example, given
from hypothesis import strategies as st

import calc


def numbers(low, high):
    return st.floats(min_value=low, max_value=high, allow_nan=False)


def outside(low, high):
    """[low, high] мужаас доош эсвэл дээш гарсан утга."""
    return st.one_of(
        st.floats(min_value=low - 1000, max_value=low, exclude_max=True),
        st.floats(min_value=high, max_value=high + 1000, exclude_min=True),
    )


ATT, LAB, QUIZ, EXAM = numbers(0, 10), numbers(0, 40), numbers(0, 10), numbers(0, 30)
SCORES = st.lists(numbers(0, 100), min_size=1, max_size=30)
GPA, CREDITS = numbers(0, 4), st.integers(min_value=0, max_value=200)


# 1. Гаралтын олонлог
@given(score=numbers(0, 100))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(gpa_val=GPA, credits=CREDITS, violation=st.booleans())
def test_scholarship_in_valid_set(gpa_val, credits, violation):
    assert calc.scholarship(gpa_val, credits, violation) in {0, 50, 70, 100}


# 2. Муж / инвариант
@given(scores=SCORES)
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(att=ATT, lab=LAB, quiz1=QUIZ, quiz2=QUIZ, exam=EXAM)
def test_total_score_in_range(att, lab, quiz1, quiz2, exam):
    assert 0 <= calc.total_score(att, lab, quiz1, quiz2, exam) <= 100


# 3. Монотон чанар
@given(a=numbers(0, 100), b=numbers(0, 100))
def test_letter_grade_monotonic(a, b):
    low, high = sorted((a, b))
    order = "FDCBA"
    assert order.index(calc.letter_grade(low)) <= order.index(calc.letter_grade(high))


@given(g1=GPA, g2=GPA, credits=CREDITS)
def test_scholarship_monotonic_in_gpa(g1, g2, credits):
    low, high = sorted((g1, g2))
    assert calc.scholarship(low, credits, False) <= calc.scholarship(high, credits, False)


# 4. Метаморф харьцаа
@given(data=st.data(), scores=SCORES)
def test_gpa_ignores_order(data, scores):
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(calc.gpa(scores))


@given(scores=SCORES)
def test_gpa_unchanged_when_list_duplicated(scores):
    assert calc.gpa(scores * 2) == pytest.approx(calc.gpa(scores))


@given(gpa_val=GPA, credits=CREDITS)
def test_violation_cancels_scholarship(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


# 5. Алдааны гэрээ: нэг талбар мужаас гадуур, бусад нь мужид
@given(score=outside(0, 100))
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(gpa_val=outside(0, 4), credits=CREDITS, violation=st.booleans())
def test_scholarship_rejects_bad_gpa(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


@given(gpa_val=GPA, credits=st.integers(max_value=-1), violation=st.booleans())
def test_scholarship_rejects_negative_credits(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


@given(att=outside(0, 10), lab=LAB, quiz1=QUIZ, quiz2=QUIZ, exam=EXAM)
def test_total_score_rejects_bad_att(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.xfail(strict=True, reason="calc.py алдаа: lab-ийн дээд зааг 40 биш 50")
@example(att=0.0, lab=41.0, quiz1=0.0, quiz2=0.0, exam=0.0)
@given(att=ATT, lab=outside(0, 40), quiz1=QUIZ, quiz2=QUIZ, exam=EXAM)
def test_total_score_rejects_bad_lab(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=ATT, lab=LAB, quiz1=outside(0, 10), quiz2=QUIZ, exam=EXAM)
def test_total_score_rejects_bad_quiz1(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=ATT, lab=LAB, quiz1=QUIZ, quiz2=outside(0, 10), exam=EXAM)
def test_total_score_rejects_bad_quiz2(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=ATT, lab=LAB, quiz1=QUIZ, quiz2=QUIZ, exam=outside(0, 30))
def test_total_score_rejects_bad_exam(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)

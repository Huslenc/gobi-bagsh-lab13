#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_6 = calc_.letter_grade(score=1)
    assert var_6 == "F"


def test_1():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1572.29, has_violation=False)
    assert var_0 == 100
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x19\xea\x9e\x8e\xa96W\xb0\xb4")


def test_3():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0


def test_4():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=False)
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-2254, credits={}, has_violation=var_0)


def test_5():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0
    var_48 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_48 == 0


def test_6():
    var_6 = calc_.letter_grade(score=1)
    assert var_6 == "F"
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=444, credits=var_6, has_violation=None)


def test_7():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=False)
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab={"Лаб 0-40 хооронд": 50},
            quiz1=set(),
            quiz2=False,
            exam="Оноо 0-100 хооронд байх ёстой: AЛаб 0-40 хоорондADAB",
        )


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[-367, "g>bT\\", "7It}KO"])


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1, credits=-1349.42, has_violation=float)


def test_10():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1572.29, has_violation=False)
    assert var_0 == 100
    var_57 = calc_.letter_grade(score=var_0)
    assert var_57 == "A"


def test_11():
    var_29 = calc_.gpa(scores=(False,))
    assert var_29 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_12():
    var_0 = lambda *args, **kwargs: -2257
    with pytest.raises(ValueError):
        calc_.total_score(att=-1349.42, lab=repr, quiz1=[var_0], quiz2={3.0}, exam=())


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Y \x01\xb3,M\xdaq\x07o*/Q\x89 \x1f\xef\x8b>")


def test_14():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=False)
    assert var_0 == 50


def test_15():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0
    var_35 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_35 == 0


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b">K\x08\xec\xf2\x12\xc3!S")


def test_17():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1572.29, has_violation=False)
    assert var_0 == 100
    var_57 = calc_.letter_grade(score=60)
    assert var_57 == "D"


def test_18():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0
    var_28 = lambda *args, **kwargs: True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=-481, quiz2=1916, exam=var_28)


def test_19():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0
    var_33 = calc_.scholarship(gpa_val=3, credits=var_0, has_violation=var_0)
    assert var_33 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_33, quiz1=var_0, quiz2=var_33, exam=-1135.54
        )


def test_20():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0
    var_33 = calc_.scholarship(gpa_val=var_0, credits=False, has_violation=var_0)
    assert var_33 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_33, quiz1=var_0, quiz2=var_33, exam=-1135.54
        )


def test_21():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0
    var_33 = calc_.scholarship(gpa_val=3, credits=var_0, has_violation=var_0)
    assert var_33 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_0, quiz1=var_33, quiz2=True, exam=calc_.total_score
        )


def test_22():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=1655, quiz1=lambda *args, **kwargs: 2, quiz2=var_0, exam=bool
        )


def test_23():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=False)
    assert var_0 == 50
    var_54 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=-1578.91, quiz1=var_0, quiz2=(), exam=var_54)


def test_24():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=-829.23, exam=var_0)


def test_25():
    var_0 = calc_.scholarship(gpa_val=False, credits=1883.46, has_violation=float)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=4632.0)


def test_26():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1572.29, has_violation=False)
    assert var_0 == 100

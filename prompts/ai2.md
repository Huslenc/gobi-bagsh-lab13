# AI 2

- Нэр: Gemini
- Загвар: Gemini (web app, "Auto" сонголт: яг хувилбарыг интерфэйс харуулаагүй)
- Огноо: 2026-12-15

## 1-р prompt (үгчлэн)

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.

Хавсаргасан: calc.py (бүтнээр нь).

Үр дүн: 2 failed, 67 passed. Line 100%, Branch 100%. Унасан тест: lab=41, lab=50
(calc.py-д lab > 50 гэж шалгадаг, спецификаци 0-40).

## 2-р давталтын prompt (үгчлэн)

> тестийг зааг утгаар нэмж нягтруул

Хавсаргасан pytest гаралт:

```
Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
calc.py      39      0     30      0   100%
-----------------------------------------------------
TOTAL        39      0     30      0   100%
FAILED tests_ai2/test_calc.py::test_total_score_out_of_range_raises[5-41-5-5-15]
FAILED tests_ai2/test_calc.py::test_total_score_out_of_range_raises[5-50-5-5-15]
========================= 2 failed, 67 passed in 0.47s =========================
```

Үр дүн: 4 failed, 101 passed. Line 100%, Branch 100%. Унасан тест: lab=40+1e-9, 40.01, 41, 50.

## Өөрчлөлт

1. Import мөр: `from lab13_module import ...` -> `from calc import ...`.
2. Унасан 4 тестийг (calc.py-ийн алдаа) устгалгүй `xfail(strict=True)` болгосон.
Өөр өөрчлөлт хийгээгүй.

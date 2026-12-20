# Верификация l_1-тождества грани в Lean 4 (FaceAlgebra.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [04c. Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](../claims/04c-square-face-l1-identity.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/FaceAlgebra.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/FaceAlgebra.lean)
    - **Теорема:** `l1_face_identity_int`

Формальная верификация тождества `|projC d a| + |projS d a| = qSquare d` для всех `a : Int` по `CatalanLaw`.

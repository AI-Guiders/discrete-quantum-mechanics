# Машинное доказательство A3 и A4 в Lean 4 (PolarVerletParabola.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](../claims/09b-a3-unitarity.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)
    - **Теорема:** `a3_a4_from_single_9bit_catalan_word_action`

В `lean/MtCarrier/PolarVerletParabola.lean` теорема `a3_a4_from_single_9bit_catalan_word_action` формально доказывает сохранение квадратичной нормы $\mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2$ при действии $9$-битного слова $\Phi \in \mathbb{Z}_{512}$.

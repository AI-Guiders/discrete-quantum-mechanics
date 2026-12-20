# Машинное доказательство единственности IV(3) = 263 в Lean 4 (Spec.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](../claims/08c-a15-iv263-seed.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Теорема:** `a15_iv263_unique_9bit_catalan_seed_decomposition`

В `lean/MtCarrier/Spec.lean` теорема `a15_iv263_unique_9bit_catalan_seed_decomposition` исчерпывающим перебором всех $9$-битных слов доказывает единственность разложения `IV(3) = 263 = 256 + 7`, согласованного с `N_phi(3) = 13` и `muVac = 1`.

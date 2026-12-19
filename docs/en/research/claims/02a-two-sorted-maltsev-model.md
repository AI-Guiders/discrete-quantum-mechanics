# 02a. Двусортная алгебраическая система по А. И. Мальцеву (M -> T)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [02. Отсутствие внешней памяти у природы и конечность регистра ячейки](02-no-external-memory-and-finite-register.md)

## Утверждение

Физическая природа $\mathfrak{U}$ едина и не содержит никаких отдельных «носителей»; разделение на два сорта в смысле теории моделей А. И. Мальцева относится исключительно к математическому описанию:

$$
\mathfrak{A} = \langle \mathcal{M},\ \mathcal{T};\ \pi_{\mathcal{M}\to\mathcal{T}},\ \iota_{\mathcal{T}\to\mathcal{M}} \rangle,
$$

где $\mathcal{M}$ — сорт дискретных конечных регистров, $\mathcal{T}$ — сорт гладких макроскопических показаний прибора, а $\pi_{\mathcal{M}\to\mathcal{T}}$ и $\iota_{\mathcal{T}\to\mathcal{M}}$ — взаимно согласованные рациональная проекция Вейерштрасса и линейная ретракция.

## Доказательство (`TextProof`)

1. По [01](01-no-external-observer.md) и [02](02-no-external-memory-and-finite-register.md) всякая физическая система $\mathfrak{U}$ состоит из неделимых ячеек с конечными регистрами, включая любой макроскопический измерительный прибор, который сам образован конечным числом $N_{\mathrm{scale}}$ ячеек.
2. Показания макроприбора, усредняющего большое число $N_{\mathrm{scale}}$ дискретных тактов и ячеек, удобно записывать в гладких непрерывных полях $\mathcal{T}$, но сами эти поля не являются самостоятельной субстанцией и не требуют хранения бесконечных двоичных хвостов в $\mathbb{R}$.
3. Переход из дискретного сорта $\mathcal{M}$ в континуальную проекцию $\mathcal{T}$ и обратно осуществляется рациональной параметризацией Вейерштрасса со строго положительным знаменателем и линейной ретракцией:

    $$
    \pi_{\mathcal{M}\to\mathcal{T}} : \mathcal{M} \to \mathcal{T}, \qquad \iota_{\mathcal{T}\to\mathcal{M}} : \mathcal{T} \to \mathcal{M}, \qquad \iota_{\mathcal{T}\to\mathcal{M}} \circ \pi_{\mathcal{M}\to\mathcal{T}} = \mathrm{id}_{\mathcal{M}},
    $$

    полностью выражаемыми в целочисленной арифметике регистров $\mathcal{M}$ без выхода в $\mathbb{R}$.

## Следствия (где используется)

- [Световой конус](../definitions/light-cone.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [02. Отсутствие внешней памяти у природы и конечность регистра ячейки](02-no-external-memory-and-finite-register.md) | [03. Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md) →

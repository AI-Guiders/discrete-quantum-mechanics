# Теоремы Гёделя и Тарского внутри ФМТ и необходимость внешнего арбитража

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `155/199` · **Язык:** `ru-RU`

## Предпосылки

- [Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](01-no-external-observer.md)
- [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](post-completeness-and-3sat-channel-branching.md)

Для любого конечного внутреннего вычислителя в ФМТ и любой семантической инверсии без неподвижных точек ($\forall b,\; \sigma(b) \ne b$) внешний семантический оракул $\mathrm{oracle}(x) := \sigma(\mathrm{eval}(x, x))$ невыразим никаким внутренним синтаксическим кодом:

$$
\forall p: \quad \mathrm{eval}(p, p) \ne \mathrm{oracle}(p), \qquad
\mathrm{internalEval}\bigl(c,\, \mathrm{sub}(c, c)\bigr) \not\Longleftrightarrow \mathrm{oracleModels}\bigl(\mathrm{sub}(c, c)\bigr),
$$

что исключает замкнутую внутреннюю самоверификацию истинности без внешнего экспериментального арбитража.

## Доказательство (`Machine`): [Формальная верификация предела Гёделя–Тарского в Lean 4](../proofs/godel-tarski-limit-and-external-arbiter-lean4.md)

*Lean 4:* [`lean/Constructive/ModelTheoreticLimit.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ModelTheoreticLimit.lean) · `thm17_model_theoretic_termination_kernel_annihilation_and_godel_tarski_oracle_necessity`

## Доказательство (`Text`): [Вывод диагональной леммы Гёделя и теоремы Тарского внутри ФМТ](../proofs/godel-tarski-limit-and-external-arbiter-text.md)

*Lean 4:* [`lean/Constructive/ModelTheoreticLimit.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ModelTheoreticLimit.lean)

Если бы существовал внутренний код $p$, реализующий внешний оракул $\mathrm{oracle}(x) = \sigma(\mathrm{eval}(x, x))$, то диагональная подстановка $x = p$ давала бы $\mathrm{eval}(p, p) = \mathrm{oracle}(p) = \sigma(\mathrm{eval}(p, p))$, что невозможно, так как $\forall b,\; \sigma(b) \ne b$.

## Следствия

- [Барьер релятивизации (Baker–Gill–Solovay)](../definitions/relativization-barrier.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ФМТ]: Физическая машина Тьюринга

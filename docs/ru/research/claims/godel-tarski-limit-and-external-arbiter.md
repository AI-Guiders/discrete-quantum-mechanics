# Теоремы Гёделя и Тарского внутри ФМТ и необходимость внешнего арбитража

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `156/202` · **Язык:** `ru-RU`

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

1.  **Постановка:** пусть $\mathrm{eval} : \mathcal{P} \times \mathcal{P} \to \mathcal{V}$ — внутренний интерпретатор конечного локального вычислителя (ФМТ), где $\mathcal{P}$ — множество внутренних кодов программ, а $\sigma : \mathcal{V} \to \mathcal{V}$ — инверсия без неподвижных точек:
    $$\forall b \in \mathcal{V},\quad \sigma(b) \ne b.$$
    (В булевом случае $\sigma$ — отрицание `NOT`; на полюсах $\{0, 256\} \subset \mathbb{Z}_{512}$ — антиподальный сдвиг $\varphi \mapsto \varphi + 256 \pmod{512}$.)

2.  **Определение диагонального оракула:** зададим внешнее отображение
    $$\mathrm{oracle}(x) := \sigma\bigl(\mathrm{eval}(x, x)\bigr).$$

3.  **Доказательство невыразимости от противного:** предположим, что существует внутренний код $p \in \mathcal{P}$, реализующий $\mathrm{oracle}$ на всех входах, т. е.
    $$\forall x \in \mathcal{P},\quad \mathrm{eval}(p, x) = \mathrm{oracle}(x).$$
    Подставляя $x := p$ (диагональная подстановка), получаем:
    $$\mathrm{eval}(p, p) = \mathrm{oracle}(p) = \sigma\bigl(\mathrm{eval}(p, p)\bigr).$$
    Положив $b := \mathrm{eval}(p, p) \in \mathcal{V}$, имеем $b = \sigma(b)$ — прямое противоречие условию отсутствия неподвижных точек.

4.  **Следствие:** ни один конечный внутренний код $p$ не может полностью выразить внешнюю семантическую оценку с инверсией истинности, откуда следует необходимость внешнего экспериментального арбитража для проверки теории.

## Следствия

- [Барьер релятивизации (Baker–Gill–Solovay)](../definitions/relativization-barrier.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ФМТ]: Физическая машина Тьюринга

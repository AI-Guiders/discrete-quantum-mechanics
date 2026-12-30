# Вывод диагональной леммы Гёделя и теоремы Тарского внутри ФМТ

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Теоремы Гёделя и Тарского внутри ФМТ и необходимость внешнего арбитража](../claims/godel-tarski-limit-and-external-arbiter.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/ModelTheoreticLimit.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ModelTheoreticLimit.lean)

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

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ФМТ]: Физическая машина Тьюринга

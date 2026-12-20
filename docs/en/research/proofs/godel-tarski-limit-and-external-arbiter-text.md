# Вывод диагональной леммы Гёделя и теоремы Тарского внутри ФМТ

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `model-theory` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Теоремы Гёделя и Тарского внутри ФМТ и необходимость внешнего арбитража](../claims/godel-tarski-limit-and-external-arbiter.md)
    - **Proof kind:** `Text`
    - **File:** [`lean/Constructive/ModelTheoreticLimit.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ModelTheoreticLimit.lean)

Если бы существовал внутренний код $p$, реализующий внешний оракул $\mathrm{oracle}(x) = \sigma(\mathrm{eval}(x, x))$, то диагональная подстановка $x = p$ давала бы $\mathrm{eval}(p, p) = \mathrm{oracle}(p) = \sigma(\mathrm{eval}(p, p))$, что невозможно, так как $\forall b,\; \sigma(b) \ne b$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

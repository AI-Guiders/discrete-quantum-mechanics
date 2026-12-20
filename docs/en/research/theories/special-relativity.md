# Специальная теория относительности (СТО)

!!! info "OKF / OSN Passport"
    - **Type:** `Theory` (`Theory`) · **Domain:** `quantum-dynamics` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Wikidata / References:** [специальная теория относительности (`Q11455`)](https://www.wikidata.org/wiki/Q11455) · [ProofWiki](https://proofwiki.org/wiki/Definition:Relativity_Theory/Special) · [nLab](<https://ncatlab.org/nlab/show/special relativity>) · [БРЭ](https://old.bigenc.ru/text/spetsial-naia-teoriia-otnositel-nosti-41c9ce)
    - **Precondition `{P}`:** Плоский однородный фон без гравитационной деформации (|eps_e| << 1), макроосреднение B_N (N >> 1), запрет адресации одиночного ребра O_2(3)
    - **Postcondition `{Q}`:** Изотропный световой конус со скоростью света c = c_0 / sqrt(2), лоренц-инвариантность на длинных волнах и гиперболическая геометрия Минковского

## Prerequisites

- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](../claims/08a-a1-causality.md)
- [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](../claims/18c-two-speeds-c0-and-c.md)
- [Структурный фактор O_2(3) и устойчивый закон дисперсии в зоне Бриллюэна](../claims/brillouin-dispersion-o2-3-stability.md)
- [Целочисленная биекция полярных координат и обращение гиперболических функций](../claims/26d-integer-polar-bijection-and-hyperbolic-inversion.md)
- [Световой конус (сорт T)](../definitions/light-cone-t.md)

Специальная теория относительности (СТО) в матрёшке теорий возникает как плоский изотропный предел [DQM](dqm.md "") в сорте $\mathcal{T}$ при макроскопическом осреднении $\mathcal{B}_N$:


-  **Где работает:** однотактная каузальность по рёбрам кубооктаэдра ($08a$) с вписанной сферой $\kappa = 1/\sqrt{2}$ даёт на длинных волнах изотропный световой конус $\omega = c|\mathbf{k}|$ со скоростью $c = c_0 / \sqrt{2}$, причём макронаблюдатель в $\mathcal{T}$ не может адресовать одиночное ребро со скоростью $c_0$ ($18c$).
-  **Где ломается (границы $\mathcal{M}$):** на планковском шаге $\Delta x = \ell_P$ предельная скорость переноса вдоль рёбер $O_2(3)$ равна $c_0 = \sqrt{2}\,c$, а дискретная решётка имеет выделенную зону Бриллюэна (исчезающую только в длинноволновом пределе $|\mathbf{q}| \ll 1$).

## Dependents

- [Квантовая теория поля и Стандартная модель (КТП / QFT)](quantum-field-theory.md)

*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

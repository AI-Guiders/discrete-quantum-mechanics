# Регулярное решёточное туннелирование cosh(kappa_tun * h_L) - 1 = u

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `103/136` · **Язык:** `ru-RU`

## Предпосылки

- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

Внутри классически запрещённой области ($V > E$) решёточное соотношение дисперсии при мнимом волновом числе $k = i\kappa_{\mathrm{tun}}$ имеет вид:


$$
\cosh\bigl(\kappa_{\mathrm{tun}}\,h_L\bigr) - 1 = u := \frac{m\,(V - E)\,h_L^2}{\hbar^2},
$$


что при $u \ll 1$ переходит в интеграл ВКБ $\tau^N \simeq \exp\!\bigl(-\frac{1}{\hbar}\int\sqrt{2m(V-E)}\,\mathrm{d}x\bigr)$, а при $u \gg 1$ ограничивает декремент на шаг значением $\kappa_{\mathrm{tun}} h_L \simeq \ln(2u)$ со степенным подавлением $(2u)^{-2N}$.

## Доказательство (`Text`): [Вывод регулярного решёточного туннелирования](../proofs/lattice-tunneling-arccosh-text.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

Из решёточного уравнения дисперсии $\cosh(\kappa_{\mathrm{tun}} h_L) - 1 = u$ имеем $\kappa_{\mathrm{tun}} h_L = \operatorname{arccosh}(1 + u)$ (см. [решение задачи об асимптотиках туннелирования](../solutions/lattice-tunneling-asymptotics-text.md "")): при $u \ll 1$ разложение даёт $\kappa_{\mathrm{tun}} h_L \simeq \sqrt{2u}$ (ВКБ), а при $u \gg 1$ — $\kappa_{\mathrm{tun}} h_L \simeq \ln(2u)$ и $\tau^N \simeq (2u)^{-2N}$.

## Следствия

- [Границы применимости непрерывной квантовой механики (CQM)](25a-cqm-applicability-hoare-triple.md)
- [2026-12-20: Макропредел, законы сохранения и границы применимости CQM](../diary/2026-12-20-09-macro-limit-bohm-and-cqm-boundaries.md)
- [Continuous Quantum Mechanics (CQM): эффективная предельная теория](../theories/cqm.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[CQM]: Continuous Quantum Mechanics (непрерывная квантовая механика)
*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ВКБ]: Приближение Вентцеля–Крамерса–Бриллюэна

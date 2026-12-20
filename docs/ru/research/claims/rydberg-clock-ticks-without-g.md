# Атомный эталон времени через период Ридберга водорода без G и цезия-133

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `142/161` · **Язык:** `ru-RU`

## Предпосылки

- [Безразмерная иерархия гравитации alpha_G через alpha_fs^20](gravitational-coupling-hierarchy-alpha-g.md)
- [Энергия Ридберга водорода и переход Лайман-альфа](hydrogen-rydberg-and-lyman-alpha.md)
- [Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md)

Из связи энергии Ридберга водорода $\mathrm{BE}_{\mathrm{H}} = \frac{\alpha_{\mathrm{fs}}^2}{2} m_e c^2$ ([энергия Ридберга](hydrogen-rydberg-and-lyman-alpha.md "")), отношения $m_e/m_P$ ([иерархия гравитации](gravitational-coupling-hierarchy-alpha-g.md "")) и $E_0 = \frac{\hbar}{2\Delta t}$ ([18a](18a-natural-units-ladder.md "")) число тактов автомата $\Delta t$ за один период ридберговской частоты $\nu_{\mathrm{Ry}} := \mathrm{BE}_{\mathrm{H}} / h$ равно:


$$
N_{\mathrm{Ry}} := \frac{1}{\nu_{\mathrm{Ry}}\,\Delta t} = \frac{4\pi\,E_0}{\mathrm{BE}_{\mathrm{H}}} = 8\pi\,\frac{26\sqrt{41}}{\sqrt{512}}\left(1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}\right)^{-1/2}\alpha_{\mathrm{fs}}^{-12} \approx 7{,}9627 \times 10^{27}\text{ тактов},
$$


что определяет тактовую частоту $1/\Delta t = N_{\mathrm{Ry}}\,\nu_{\mathrm{Ry}} \approx 2{,}6196 \times 10^{43}\text{ с}^{-1}$ через спектроскопию водорода без использования $G$ и $^{133}\mathrm{Cs}$.

## Доказательство (`Benchmark`): [Сверка водородного эталона времени N_Ry * nu_Ry с sqrt(2) / t_P](../proofs/rydberg-clock-ticks-without-g-empirical.md)

*Погрешность / мера согласия:* -0.135% relative to sqrt(2) / t_P

При $\alpha_{\mathrm{fs}}^{-1} = 137{,}035999187$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md "")) и $\nu_{\mathrm{Ry}} = c R_\infty = 3{,}289842 \times 10^{15}\text{ Гц}$:


-  число тактов на один период Ридберга водорода: $N_{\mathrm{Ry}} \approx 7{,}96274 \times 10^{27}$;
-  тактовая частота без $G$: $N_{\mathrm{Ry}}\,\nu_{\mathrm{Ry}} \approx 2{,}61961 \times 10^{43}\text{ с}^{-1}$ (против $\sqrt{2}/t_P \approx 2{,}62317 \times 10^{43}\text{ с}^{-1}$, отклонение **$-0{,}135\%$**).

## Доказательство (`Text`): [Вывод числа тактов в периоде Ридберга водорода без G](../proofs/rydberg-clock-ticks-without-g-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

1.  Из [18a](../claims/18a-natural-units-ladder.md "") $E_0 = \frac{\hbar}{2\Delta t}$ и $\nu_{\mathrm{Ry}} = \frac{\mathrm{BE}_{\mathrm{H}}}{2\pi\hbar}$ следует $N_{\mathrm{Ry}} = \frac{1}{\nu_{\mathrm{Ry}}\Delta t} = \frac{4\pi E_0}{\mathrm{BE}_{\mathrm{H}}}$.
2.  Подставляя $\frac{\mathrm{BE}_{\mathrm{H}}}{E_0} = \frac{\alpha_{\mathrm{fs}}^2}{2}\cdot\frac{m_e c^2}{E_0}$ и $\frac{m_e c^2}{E_0} = \frac{\sqrt{512/41}}{26}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}\,\alpha_{\mathrm{fs}}^{10}$ ([иерархия гравитации](../claims/gravitational-coupling-hierarchy-alpha-g.md "")), получаем без $G$:


$$
N_{\mathrm{Ry}} = 8\pi\,\frac{26\sqrt{41}}{\sqrt{512}}\left(1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}\right)^{-1/2}\alpha_{\mathrm{fs}}^{-12}.
$$

## Следствия

- [2026-12-20: Естественные единицы, две скорости c_0/c = sqrt(2) и секунда без цезия](../diary/2026-12-20-08-natural-units-two-speeds-and-second.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

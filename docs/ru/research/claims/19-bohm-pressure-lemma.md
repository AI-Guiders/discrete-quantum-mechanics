# Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Lemma`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `49/183` · **Язык:** `ru-RU`

## Предпосылки

- [Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)](../definitions/natural-coordinates.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

## Утверждение

Пусть на масштабе $\lambda \gg \Delta x$ ($\chi := (\Delta x / \lambda)^2 \ll 1$) плотность макрополя имеет гладкую модуляцию $\rho(x) = \rho_0\bigl(1 + \eta\cos(2\pi x/\lambda)\bigr)$ с $0 \le \eta < 1$, а квантовое давление Бома определяется как $Q_{\mathrm{Bohm}}(x) := -\frac{\hbar^2}{2m_{\mathrm{eff}}}\,\frac{\partial_x^2 \sqrt{\rho}}{\sqrt{\rho}}$ (в единицах решётки $\Delta x = 1$). Тогда при $\chi \ll 1$:


$$
\sup_x |Q_{\mathrm{Bohm}}(x)| \le \frac{\hbar^2}{m_{\mathrm{eff}}}\,\eta\,\chi\,\pi^2\,\bigl(1 + O(\eta + \chi)\bigr), \qquad
\sup_x |\partial_x Q_{\mathrm{Bohm}}(x)| = O\!\left(\frac{\chi}{\lambda}\right).
$$

## Доказательство (`Text`): [Вывод оценки квантового давления Бома на гладкой модуляции](../proofs/19-bohm-pressure-lemma-text.md)

*Источник:* [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

1.  Положим $k := 2\pi/\lambda$, $\theta := kx$ и $u(\theta) := \sqrt{\rho(x)/\rho_0} = \sqrt{1 + \eta\cos\theta}$. Тогда $\partial_x = k\,\partial_\theta$ и $\partial_x^2 = k^2\,\partial_\theta^2$.
2.  При $|\eta| < 1$ разложим $(1 + \eta\cos\theta)^{1/2}$ по степеням $\eta$:
   
       $$
       u(\theta) = 1 + \frac{\eta}{2}\cos\theta + O(\eta^2), \qquad
       u_{\theta\theta}(\theta) = -\frac{\eta}{2}\cos\theta + O(\eta^2).
       $$
3.  Деля на $u(\theta) = 1 + O(\eta)$, получаем оценку отношения:
   
       $$
       \frac{\partial_x^2 u}{u} = k^2\,\frac{u_{\theta\theta}}{u} = -\frac{k^2\eta}{2}\cos\theta + O(\eta^2 k^2)
       \quad\Longrightarrow\quad
       \sup_x \left|\frac{\partial_x^2 u}{u}\right| \le \frac{k^2\eta}{2} + O(\eta^2 k^2).
       $$
4.  В безразмерных единицах решётки ($\Delta x = 1$) имеем $\chi = 1/\lambda^2$ и $k^2 = 4\pi^2/\lambda^2 = 4\pi^2\chi$, откуда $\sup_x |\partial_x^2 u / u| \le 2\pi^2\eta\chi + O(\eta^2\chi)$. Умножение на $\frac{\hbar^2}{2m_{\mathrm{eff}}}$ даёт:
   
       $$
       \sup_x |Q_{\mathrm{Bohm}}(x)| \le \frac{\hbar^2}{m_{\mathrm{eff}}}\,\eta\,\chi\,\pi^2\,\bigl(1 + O(\eta + \chi)\bigr),
       $$
   
       а дифференцирование по $x$ (выносящее множитель $k = 2\pi/\lambda$) даёт $\sup_x |\partial_x Q_{\mathrm{Bohm}}(x)| = O(\chi/\lambda)$.

## Следствия

- [Границы применимости непрерывной квантовой механики (CQM)](25a-cqm-applicability-hoare-triple.md)
- [Гидродинамический предел Навье–Стокса в сорте T](navier-stokes-hydrodynamic-limit.md)
- [2026-12-20: Макропредел, законы сохранения и границы применимости CQM](../diary/2026-12-20-09-macro-limit-bohm-and-cqm-boundaries.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Гидродинамика (уравнения Навье–Стокса и Эйлера)](../theories/hydrodynamics-navier-stokes.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

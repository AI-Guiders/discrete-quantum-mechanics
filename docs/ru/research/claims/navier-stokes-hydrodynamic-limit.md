# Гидродинамический предел Навье–Стокса в сорте T

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `131/187` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах](19-bohm-pressure-lemma.md)
- [Закон сохранения импульса](21b-conservation-of-momentum.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

В длинноволновом режиме ($\chi = (\Delta x/\lambda)^2 \ll 1$) в разложении Маделунга медленного макрополя $\Phi = \mathcal{B}_N z = \sqrt{\rho}\,e^{iS/\hbar}$ градиент квантового давления Бома убывает как:

$$
\sup_x |\partial_x Q_{\mathrm{Bohm}}(x)| = O\!\left(\frac{\chi}{\lambda}\right),
$$

поэтому при $\chi \to 0$ ведущим описанием в сорте $\mathcal{T}$ становятся классические уравнения гидродинамики Эйлера / Навье–Стокса.

## Доказательство (`Text`): [Вывод гидродинамического предела Навье–Стокса в сорте T](../proofs/navier-stokes-hydrodynamic-limit-text.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch01.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch01.md)

В разложении Маделунга $\Phi = \sqrt{\rho}\,e^{iS/\hbar}$ уравнения движения для плотности $\rho$ и скорости $\mathbf{v} = \nabla S / m_{\mathrm{eff}}$ совпадают с квантовым уравнением Эйлера, отличающимся от классической гидродинамики только добавкой градиента квантового давления Бома $\partial_x Q_{\mathrm{Bohm}}$. По [лемме Бома](../claims/19-bohm-pressure-lemma.md) $|Q_{\mathrm{Bohm}}| = O(\eta\chi)$, откуда $|\partial_x Q_{\mathrm{Bohm}}| = O(\chi/\lambda) \to 0$ при $\chi \to 0$.

## Следствия

- [2026-12-20: Макропредел, законы сохранения и границы применимости CQM](../diary/2026-12-20-09-macro-limit-bohm-and-cqm-boundaries.md)
- [Единый мультифизический C-автомат макроогрубления B_N (libdqm) и drop-in интерфейс совместимости с MuJoCo (libmujoco-dqm)](../next-steps/unified-bn-multiphysics-c-automaton-and-mujoco-abi.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Гидродинамика (уравнения Навье–Стокса и Эйлера)](../theories/hydrodynamics-navier-stokes.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

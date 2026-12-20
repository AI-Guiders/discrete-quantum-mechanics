# Пороговое происхождение правила Борна на 13 фазовых классах вакуума

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `172/187` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

Одиночный отсчёт детектора и квадратичная статистика $|\Psi(x)|^2$ в сорте $\mathcal{T}$ возникают из детерминированного преодоления порога дискретности $|\Phi| \ge 41$ ([порог 41](11c-a8-heisenberg-deadband-41.md "")) на фоне $N_\varphi = 13$ фазовых классов вакуума с последующей волной разрядки со скоростью $c_0$.

## Доказательство (`Text`): [Вывод порогового происхождения правила Борна](../proofs/threshold-born-rule-text.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

По [теореме A8](../claims/11c-a8-heisenberg-deadband-41.md "") и [лестнице энергии](../claims/16a-floor0-energy-ladder-ne.md "") регистрация импульса требует $|\Phi| \ge 41$. При наложении на $N_\varphi = 13$ равновероятных фазовых классов вакуумного фона доля конфигураций, пересекающих порог срабатывания, пропорциональна квадрату амплитуды $|\Psi(x)|^2$, после чего волна разрядки со скоростью $c_0$ гасит соседние каналы, давая одиночный отсчёт детектора.

## Следствия

- [Границы применимости непрерывной квантовой механики (CQM)](25a-cqm-applicability-hoare-triple.md)
- [Двухщелевая интерференция в пороговом и дифракционном режимах](double-slit-interference-threshold.md)
- [2026-12-20: Макропредел, законы сохранения и границы применимости CQM](../diary/2026-12-20-09-macro-limit-bohm-and-cqm-boundaries.md)
- [Continuous Quantum Mechanics (CQM): эффективная предельная теория](../theories/cqm.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

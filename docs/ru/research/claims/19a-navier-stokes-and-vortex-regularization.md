# 19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [16b. Три слоя плотности и минимальный радиус одевания ореола R_dress = dx](16b-floor1-dressing-radius-and-cloud.md)
- [19. Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах](19-bohm-pressure-lemma.md)
- [21b. Закон сохранения импульса](21b-conservation-of-momentum.md)
- [Вихрь (сорт M)](../definitions/vortex-m.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

## Утверждение

1. **Длинноволновая асимптотика ($\chi = (\Delta x/\lambda)^2 \ll 1$):** в разложении Маделунга медленного макрополя $\Phi = \mathcal{B}_N z = \sqrt{\rho}\,e^{iS/\hbar}$ градиент квантового давления Бома убывает как

    $$
    \sup_x |\partial_x Q_{\mathrm{Bohm}}(x)| = O\!\left(\frac{\chi}{\lambda}\right),
    $$

    поэтому при $\chi \to 0$ ведущим описанием в сорте $\mathcal{T}$ становятся классические уравнения гидродинамики Эйлера / Навье–Стокса.
2. **Снятие вихревой сингулярности:** при сжатии трёхмерного вихревого шнура к шагу решётки ($\lambda_\perp \to \Delta x$, $\chi \to 1$) асимптотика $\chi \ll 1$ нарушается, и вихрь стабилизируется на радиусе $R_{\min} \ge \Delta x$ в виде квантованной вихревой нити с целым числом намотки $n \in \mathbb{Z}$ без ухода скорости в бесконечность.

## Доказательство (`Text`): [Вывод предела Навье–Стокса и снятия вихревой сингулярности](../proofs/19a-navier-stokes-and-vortex-regularization-text.md)

*Источник:* [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

1. **Гидродинамический предел ($\chi \ll 1$):** подстановка разложения Маделунга $\Phi = \sqrt{\rho}\,e^{iS/\hbar}$ для медленного поля $\Phi = \mathcal{B}_N z$ даёт в сорте $\mathcal{T}$ систему из уравнения непрерывности для $\rho$ и уравнения импульса для скорости $v = \partial_x S / m_{\mathrm{eff}}$ с силой квантового давления $-\partial_x Q_{\mathrm{Bohm}}$, градиентом упругого давления и вязкостью $\nu_{\mathrm{CA}}$ от осреднения $\mathcal{B}_N$. По лемме [19](../claims/19-bohm-pressure-lemma.md) при $\chi = (\Delta x/\lambda)^2 \ll 1$ имеем $\sup_x |\partial_x Q_{\mathrm{Bohm}}(x)| = O(\chi/\lambda) \to 0$, поэтому инерционный член $\rho(v\cdot\nabla)v$ и вязкий член $\nu_{\mathrm{CA}}\nabla^2 v$ доминируют, и ведущим описанием становятся уравнения Навье–Стокса / Эйлера.
2. **Снятие вихревой сингулярности ($\chi \to 1$):** в континуальной модели ($\Delta x = 0$, $c_0 = \infty$) при закручивании вихревого шнура ничто не ограничивает утончение поперечного радиуса $\lambda_\perp \to 0$, что ведёт к расходимости $|v| \to \infty$ за конечное время. На дискретной решётке при $\lambda_\perp \to \Delta x$ ($\chi \to 1$) асимптотика $\chi \ll 1$ нарушается и вступают в силу четыре барьера сорта $\mathcal{M}$:
    - возвращающая сила квантового давления Бома $-\nabla Q_{\mathrm{Bohm}} \propto \chi/\lambda_\perp$;
    - минимальный радиус одевания $R_{\mathrm{dress}} = \Delta x$ ([16b](../claims/16b-floor1-dressing-radius-and-cloud.md));
    - каузальный предел скорости $|v| \le c_0 = \Delta x / \Delta t$ ([08a](../claims/08a-a1-causality.md));
    - потолок плотности $\rho_q \le 4096$ ([11a](../claims/11a-a7-density-ceiling.md)).
    В результате вихревой шнур стабилизируется на радиусе $R_{\min} \ge \Delta x$ с целым числом намотки $n \in \mathbb{Z}$.

## Следствия (где используется)

- [2026-12-20: Макропредел, законы сохранения и границы применимости CQM](../diary/2026-12-20-09-macro-limit-bohm-and-cqm-boundaries.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [21b. Закон сохранения импульса](21b-conservation-of-momentum.md) | [20e. Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](20e-transverse-wave-momentum-lemma.md) →

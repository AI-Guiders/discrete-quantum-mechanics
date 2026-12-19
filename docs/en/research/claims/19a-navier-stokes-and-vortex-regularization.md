# 19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [16b. Три слоя плотности и минимальный радиус одевания ореола R_dress = dx](16b-floor1-dressing-radius-and-cloud.md)
- [Вихрь (сорт M)](../definitions/vortex-m.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

## Утверждение

1. **Длинноволновая асимптотика ($\chi = (\Delta x/\lambda)^2 \ll 1$):** в разложении Маделунга медленного макрополя $\Phi = \mathcal{B}_N z = \sqrt{\rho}\,e^{iS/\hbar}$ градиент квантового давления Бома убывает как

    $$
    \sup_x |\partial_x Q_{\mathrm{Bohm}}(x)| = O\!\left(\frac{\chi}{\lambda}\right),
    $$

    поэтому при $\chi \to 0$ ведущим описанием в сорте $\mathcal{T}$ становятся классические уравнения гидродинамики Эйлера / Навье–Стокса.
2. **Снятие вихревой сингулярности:** при сжатии трёхмерного вихревого шнура к шагу решётки ($\lambda_\perp \to \Delta x$, $\chi \to 1$) асимптотика $\chi \ll 1$ нарушается, и вихрь стабилизируется на радиусе $R_{\min} \ge \Delta x$ в виде квантованной вихревой нити с целым числом намотки $n \in \mathbb{Z}$ без ухода скорости в бесконечность.

## Доказательство (`Text`): [Текстовое доказательство предела Навье–Стокса и снятия вихревой сингулярности](../proofs/19a-navier-stokes-and-vortex-regularization-text.md)

*Lean 4:* [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

1. Для гладкой модуляции плотности $\rho(x) = \rho_0(1 + \eta\cos(2\pi x/\lambda))$ с $0 \le \eta < 1$ и $u = \sqrt{\rho/\rho_0}$ разложение по $\eta$ даёт $|\partial_x^2 u / u| \le 2\pi^2\eta\chi + O(\eta^2\chi)$, откуда $|Q_{\mathrm{Bohm}}| = O(\eta\chi)$ и $|\partial_x Q_{\mathrm{Bohm}}| = O(\chi/\lambda)$. На масштабах $\lambda \gg \Delta x$ инерционный и вязкий члены $\rho v\partial_x v$ и $\nu\partial_x^2 v$ доминируют над $-\partial_x Q_{\mathrm{Bohm}}$.
2. В континуальной модели ($\Delta x = 0, c_0 = \infty$) ничто не ограничивает утончение вихревой трубки ($\lambda_\perp \to 0$). На дискретной решётке вступают в силу четыре барьера сорта $\mathcal{M}$: возвращающая сила $-\nabla Q_{\mathrm{Bohm}} \propto \chi/\lambda_\perp$, минимальный радиус одевания $R_{\mathrm{dress}} = \Delta x$ ([16b](../claims/16b-floor1-dressing-radius-and-cloud.md)), каузальный предел скорости $|v| \le c_0$ ([08a](../claims/08a-a1-causality.md)) и потолок плотности $\rho_q \le 4096$ ([11a](../claims/11a-a7-density-ceiling.md)), запрещающие сингулярность.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [18d. Эталон секунды дискретной модели без атома цезия-133 и G](18d-second-without-cesium.md) | [19b. Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](19b-ginzburg-landau-and-nlse.md) →

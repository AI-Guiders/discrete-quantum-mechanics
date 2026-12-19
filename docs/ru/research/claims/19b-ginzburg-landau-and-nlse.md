# 19b. Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md)
- [14. Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

## Утверждение

В длинноволновом пределе для медленного макрополя $\Phi = \mathcal{B}_N z$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)):

1. глобальная $\mathrm{U}(1)$-инвариантность $\Phi \mapsto \Phi e^{i\theta}$ и малость градиентов фиксируют функционал свободной энергии Гинзбурга–Ландау и обратимую динамику нелинейного уравнения Шрёдингера:

    $$
    i\hbar\,\frac{\partial\Phi}{\partial t} = \frac{\delta\mathcal{F}_{\mathrm{GL}}}{\delta\Phi^*} = \alpha\,\Phi - \frac{\hbar^2}{2m}\,\nabla^2\Phi + \beta\,|\Phi|^2\Phi;
    $$

2. необратимость крупномасштабного осреднения $\mathcal{B}_N$ добавляет в макроскопическое уравнение диссипативный член $\nu_{\mathrm{CA}}\nabla^2\Phi$ без введения диссипации в обратимый закон $g$ сорта $\mathcal{M}$.

## Доказательство (`Text`): [Текстовое доказательство предела Гинзбурга–Ландау и НУШ](../proofs/19b-ginzburg-landau-and-nlse-text.md)

*Lean 4:* [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

1. В силу калибровочной $\mathrm{U}(1)$-симметрии ([11d](../claims/11d-a14-u1-cpt-symmetry.md)) плотность свободной энергии $\mathcal{F}_{\mathrm{GL}}[\Phi]$ может зависеть только от $\mathrm{U}(1)$-инвариантов $|\Phi|^2$, $|\Phi|^4$ (от нелинейности насыщающей фазы при $\rho_E \ll K_P$) и первого градиента $|\nabla\Phi|^2$ (старшие производные подавлены после усреднения $\mathcal{B}_N$).
2. Вариация $\delta\mathcal{F}_{\mathrm{GL}}/\delta\Phi^*$ задаёт консервативную часть эволюции на $\mathcal{T}$ (уравнение Гросса–Питаевского / НУШ). Поскольку $\mathcal{B}_N$ отбрасывает мелкомасштабные моды (теряет инъективность на $\mathcal{T}$ при сохранении биективности $g$ на $\mathcal{M}$), проекция в $\mathcal{T}$ получает эффективную кинематическую вязкость $\nu_{\mathrm{CA}}\nabla^2\Phi$.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности](19a-navier-stokes-and-vortex-regularization.md) | [19c. Туннелирование на решётке и пороговое происхождение правила Борна](19c-lattice-tunneling-and-born-rule.md) →

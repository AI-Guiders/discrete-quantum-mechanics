# Инфракрасный порог сильной связи alpha_s^(IR) = 123/1024 и размерная трансмутация

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `84/189` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s](17d-electroweak-and-strong-couplings.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

1.  На двухвитковом спинорном периоде $2 N_{\mathrm{ring}}(3) = 1024$ в области инфракрасного удержания решёточная константа сильной связи выходит на порог:


$$
\alpha_s^{(\mathrm{IR})} = \frac{d\,\Delta\varphi_{\mathrm{disc}}(3)}{2 N_{\mathrm{ring}}(3)} = \frac{3 \cdot 41}{1024} = \frac{123}{1024} \approx 0{,}12012.
$$


2.  В континуальном пределе огрубления $N \to \infty$ ($dh \to 0$) конечная физическая щель массы выживает только за счёт размерной трансмутации бегущей эффективной связи $g_{\mathrm{eff}}(N)$:


$$
\Lambda_{\mathrm{phys}} = \frac{1}{N\,dh}\,\exp\!\left(-\int^{g_{\mathrm{eff}}(N)} \frac{\mathrm{d}g}{\beta(g)}\right) > 0.
$$

## Доказательство (`Machine`): [Формальная верификация ИК-порога alpha_s^(IR) = 123/1024 в Lean 4](../proofs/alpha-s-ir-threshold-and-dimensional-transmutation-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `complete_particle_spectrum_quarks_bosons_hadrons_and_cosmology_operator`

## Доказательство (`Text`): [Вывод ИК-порога alpha_s^(IR) = 123/1024 и критерия размерной трансмутации](../proofs/alpha-s-ir-threshold-and-dimensional-transmutation-text.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch11.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch11.md)

1.  На двухвитковом спинорном периоде $2 N_{\mathrm{ring}}(3) = 1024$ три пространственные оси переноса с порогом дискретности $\Delta\varphi_{\mathrm{disc}} = 41$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")) задают инфракрасную константу $\alpha_s^{(\mathrm{IR})} = \frac{3 \cdot 41}{1024} = \frac{123}{1024}$.
2.  Так как обрезание решётки $\Delta E_{\mathrm{cut}} = \Delta\varphi_{\mathrm{disc}}/\Delta t$ при $dh \to 0$ расходится без бегущей связи $g_{\mathrm{eff}}(N)$, конечный макроскопический масштаб $\Lambda_{\mathrm{phys}} > 0$ при огрублении $\mathcal{B}_N$ возникает только через логарифмический бег $\beta(g)$ по размеру окна $N$.

## Следствия

- [Сверка переброса фазовой ветви на O_2(3) и кликах K_3 с КХД-инстантонами (ATLAS 3.5 sigma)](../next-steps/qcd-instanton-branch-flip.md)
- [Квантовая теория поля и Стандартная модель (КТП / QFT)](../theories/quantum-field-theory.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

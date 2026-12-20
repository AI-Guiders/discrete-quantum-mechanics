# 14. Точная коммутативность оператора измерения B_N при конечном N >= 1

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)
- [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)

## Утверждение

При **любом конечном разрешении прибора $N \ge 1$** (ещё до континуального предела $N \to \infty$) оператор макроизмерения $\mathcal{B}_N$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)) точно коммутирует с кограничными операторами $d_0, d_1, d_2$ ([операторы $d_k$](../operators/coboundary-operators.md)) и временной разностью $\Delta_t$, сохраняя законы поля в наблюдаемом сорте $\mathcal{T}$ с нулевой погрешностью:

$$
\operatorname{div}_{\mathrm{cube}} B^{(N)}(x,t) \equiv 0, \qquad \Delta_t B_f^{(N)}(x,t) + \bigl(d_1 E^{(N)}\bigr)_f(x,t) \equiv 0.
$$

## Доказательство (`Machine`): [Машинное доказательство положительности знаменателя D >= 8192 (WorldTrajectory.lean)](../proofs/14-measurement-commutativity-bn-denom-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean) · `gravity_denominator_strictly_positive_floor_8192`

Формальная верификация строгой положительности знаменателя $D(y, t) \ge 8\,192 > 0$ для всех узлов и тактов эволюции.

## Доказательство (`Machine`): [Машинное доказательство коммутативности B_N (HolonomyMaxwell.lean)](../proofs/14-measurement-commutativity-bn-lean4.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · `instrument_convolution_plaquette_flux_exact, instrument_convolution_gauss_monopole_free_exact, instrument_convolution_faraday_law_exact`

Формальная верификация точной перестановочности конечной свёртки $\mathcal{B}_N$ с законами Гаусса, Фарадея и квантованием потока.

## Доказательство (`Text`): [Текстовое доказательство коммутативности макроизмерения B_N](../proofs/14-measurement-commutativity-bn-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Оператор $\mathcal{B}_N[F]\,(x) = \sum_{y \in \Lambda_{\mathrm{FCC}}} W_N(x-y)\,F(y)$ является линейной конечной свёрткой с постоянными рациональными коэффициентами $W_N(z) = 12^{-2N} w_z$ ($w_z \in \mathbb{Z}_{\ge 0}$), не зависящими ни от $x$, ни от $t$.
2. Поскольку кограницы $d_0, d_1, d_2$ и шаг $\Delta_t$ также линейны и трансляционно-инвариантны на $\Lambda_{\mathrm{FCC}}$, конечная сумма по $y$ точно перестановочна с ними: $\mathcal{B}_N \circ d_k = d_k \circ \mathcal{B}_N$ и $\mathcal{B}_N \circ \Delta_t = \Delta_t \circ \mathcal{B}_N$.
3. Применение $\mathcal{B}_N$ к целочисленным тождествам [12a](../claims/12a-a10-flux-quantization.md) даёт точное сохранение монопольной свободы и закона Фарадея при любом $N \ge 1$, а положительность весов $W_N \ge 0$ ($\sum W_N = 1$) сохраняет строгую положительность знаменателя $D \ge 8192 > 0$.

## Следствия (где используется)

- [19b. Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](19b-ginzburg-landau-and-nlse.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [13. Сохранение информации, периодичность и возврат Пуанкаре](13-bijection-and-poincare-recurrence.md) | [15a. Теорема M_hat = 97: полное число каналов кулоновской силы](15a-coulomb-force-channels-m97.md) →

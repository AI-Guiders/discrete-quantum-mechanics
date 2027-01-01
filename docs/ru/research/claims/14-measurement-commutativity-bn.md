# Точная коммутативность оператора измерения B_N при конечном N >= 1

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `34/202` · **Язык:** `ru-RU`

## Предпосылки

- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)

## Утверждение

При **любом конечном разрешении прибора $N \ge 1$** (ещё до континуального предела $N \to \infty$) оператор макроизмерения $\mathcal{B}_N$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)) точно коммутирует с кограничными операторами $d_0, d_1, d_2$ ([операторы $d_k$](../operators/coboundary-operators.md)) и временной разностью $\Delta_t$, сохраняя законы поля в наблюдаемом сорте $\mathcal{T}$ с нулевой погрешностью:

$$
\operatorname{div}_{\mathrm{cube}} B^{(N)}(x,t) \equiv 0, \qquad \Delta_t B_f^{(N)}(x,t) + \bigl(d_1 E^{(N)}\bigr)_f(x,t) \equiv 0.
$$

## Доказательство (`Machine`): [Машинное доказательство положительности знаменателя D >= 8192 (WorldTrajectory.lean)](../proofs/14-measurement-commutativity-bn-denom-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean) · `gravity_denominator_strictly_positive_floor_8192`

## Доказательство (`Machine`): [Машинное доказательство коммутативности B_N (HolonomyMaxwell.lean)](../proofs/14-measurement-commutativity-bn-lean4.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · `instrument_convolution_plaquette_flux_exact, instrument_convolution_gauss_monopole_free_exact, instrument_convolution_faraday_law_exact`

## Доказательство (`Text`): [Текстовое доказательство коммутативности макроизмерения B_N](../proofs/14-measurement-commutativity-bn-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Явный вид оператора $\mathcal{B}_N$:** при любом конечном $N \ge 1$ оператор макроизмерения определяется как конечная пространственная свёртка по узлам решётки $\Lambda_{\mathrm{FCC}}$:
    
    $$
    \mathcal{B}_N[F](x, t) = \sum_{z \in \Omega_N} W_N(z)\,F(x - z, t), \qquad W_N(z) = 12^{-2N} w_z \ge 0, \qquad \sum_{z \in \Omega_N} W_N(z) = 1,
    $$
    
    где носитель $\Omega_N$ конечен ($|z| \le 2N$), а веса $W_N(z)$ не зависят от координаты $x$ и такта времени $t$.

2.  **Коммутативность с кограницами $d_k$ и разностью $\Delta_t$:** поскольку кограничные операторы $d_0, d_1, d_2$ представляют собой линейные комбинации сдвигов по фиксированным векторам симплекса (например, $(d_0\varphi)_e(x,t) = \varphi(x+e,t) - \varphi(x,t)$), а временна́я разность равна $\Delta_t F(x,t) = F(x, t+1) - F(x,t)$, перестановка конечной суммы по $z \in \Omega_N$ с линейными разностями даёт:
    
    $$
    \mathcal{B}_N\bigl[(d_k F)\bigr](x, t) = \sum_{z \in \Omega_N} W_N(z)\,(d_k F)(x - z, t) = \bigl(d_k\,\mathcal{B}_N[F]\bigr)(x, t),
    $$
    
    $$
    \mathcal{B}_N\bigl[\Delta_t F\bigr](x, t) = \sum_{z \in \Omega_N} W_N(z)\,\bigl(F(x - z, t + 1) - F(x - z, t)\bigr) = \Delta_t\,\mathcal{B}_N[F](x, t).
    $$

3.  **Сохранение законов Максвелла в сорте $\mathcal{T}$:** применяя $\mathcal{B}_N$ к точным целочисленным тождествам [12a](../claims/12a-a10-flux-quantization.md) ($\operatorname{div}_{\mathrm{cube}} B = 0$) и [12e](../claims/12e-discrete-faraday-law.md) ($\Delta_t B_f + (d_1 E)_f = 0$) и пользуясь $\mathcal{B}_N \circ d_k = d_k \circ \mathcal{B}_N$ и $\mathcal{B}_N \circ \Delta_t = \Delta_t \circ \mathcal{B}_N$, получаем при любом $N \ge 1$ нулевую погрешность:
    
    $$
    \operatorname{div}_{\mathrm{cube}} B^{(N)} = \mathcal{B}_N[\operatorname{div}_{\mathrm{cube}} B] \equiv 0, \qquad \Delta_t B_f^{(N)} + (d_1 E^{(N)})_f = \mathcal{B}_N[\Delta_t B_f + (d_1 E)_f] \equiv 0.
    $$

4.  **Сохранение положительности знаменателя $D \ge 8192$:** поскольку в каждом узле в сорте $\mathcal{M}$ выполняется $D(y, t) \ge 8192 > 0$, а веса $W_N(z) \ge 0$ образуют вероятностное распределение ($\sum_z W_N(z) = 1$), выпуклая комбинация сохраняет нижнюю грань:
    
    $$
    D^{(N)}(x, t) = \sum_{z \in \Omega_N} W_N(z)\,D(x - z, t) \ge \left(\sum_{z \in \Omega_N} W_N(z)\right) \cdot 8192 = 8192 > 0.
    $$

## Следствия

- [Спектральная необратимость B_N и пятичастная классификация обратного оператора](14b-measurement-bn-inverse-decomposition.md)
- [Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](19b-ginzburg-landau-and-nlse.md)
- [Закон сохранения энергии](21a-conservation-of-energy.md)
- [Закон сохранения импульса](21b-conservation-of-momentum.md)
- [Второе и третье начала термодинамики при обратимой микродинамике](21e-second-and-third-laws-of-thermodynamics.md)
- [Дискретное уравнение Клейна–Гордона–Фока на O_2(3): обратимость, энергия Верле, предел c_0 и коротковолновой потолок](discrete-klein-gordon.md)
- [Единый мультифизический C-автомат макроогрубления B_N (libdqm) и drop-in интерфейс совместимости с MuJoCo (libmujoco-dqm)](../next-steps/unified-bn-multiphysics-c-automaton-and-mujoco-abi.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Теория измерений (двусортная: прибор B_N в M и классический предел в T)](../theories/measurement-theory.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

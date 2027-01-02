---
type: Claim
title: "Обратимый 13-канальный лучевой перенос на C_13 и бескорневое SU(2)-отражение Паули"
description: "Синхронная 13-канальная звезда C_13 = {rest} U O_2(3) с регистром Хопфа–Эйлера (q, beta, phi, chi) гарантирует 2 <= rho_q <= 4096 без ручных клампов, различает спиновый синглет (допустим при rho_q = 4096) и триплет (отражение Паули при rho_q > 2048 вдоль произвольной оси Блоха без корней), удерживает 3D спинорные вихри на фоне iso_mod2_20 и порождает самофокусировку IV(3) = 263 (338 -> 521) с иерархией намоток N(1) > N(2) > N(3) > 0."
tags:
  - claim
  - prediction
  - c13-carrier
  - pauli-exclusion
  - su2
  - reversibility
  - vortex
  - dqm
generated:
  by: opencode/gemini-4-carbon
  at: "2027-01-02T12:00:00Z"
status: stable
domain: quantum-dynamics
sort: M
osn_kind: Prediction
depends_on:
  - claims/08c-a15-iv263-seed.md
  - claims/09a-a5-vacuum-floor.md
  - claims/09b-a3-unitarity.md
  - claims/09c-a4-spinor-coherence.md
  - claims/11a-a7-density-ceiling.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/11d-a14-u1-cpt-symmetry.md
  - claims/11e-a16-pauli-exclusion.md
language: ru-RU
---

# Обратимый 13-канальный лучевой перенос на $\mathcal{C}_{13}$ и бескорневое $SU(2)$-отражение Паули

## Структурные и количественные предсказания на сорте $\mathcal{M}$

На синхронном 13-канальном носителе $\mathcal{C}_{13} = \{\mathrm{rest}\} \cup O_2(3)$ каждый слот $m \in \{0,\dots,12\}$ несёт целочисленный регистр Хопфа–Эйлера $(q_m, \beta_m, \varphi_m, \chi_m)$ без единого квадратного корня (`0 sqrt/isqrt`), без континуальных функций (`0 sin/cos/exp/pi/float`) и без истории предыдущего такта:

1. **Автоматическое выполнение $A_5 \cap A_7$ без обрезки и точная делимость `IV(3) = 263`:**
   - Ёмкости $q_{\mathrm{rest}} \in [2, 1024]$ и $q_k \in [0, 256]$ ($k = 0,\dots,11$) алгебраически гарантируют

     $$
     2 \le \rho_q(x) = q_{\mathrm{rest}}(x) + \sum_{k=0}^{11} q_k(x) \le 1024 + 12 \cdot 256 = 4096 = K_P^2,
     $$

     причём избыточная плотность канонического начального шара `IV(3) = 263` ($\rho_q = 2 \cdot 13^2 = 338$) раскладывается по $12$ лучам без остатка: $338 - 2 = 336 = 12 \times 28$.

2. **Бескорневая $SU(2)$-инвариантная норма Блоха и двухфермионное разделение синглет / триплет ($A_4 \cap A_7 \cap A_{16}$):**
   - Дискретная экспонента Эйлера $\mathcal{E}_3(\varphi) = (\mathcal{C}_3(\varphi), \mathcal{S}_3(\varphi))$ задаёт спиновый вектор слота

     $$
     S_{m,x} = q_m\,\mathcal{S}_3(\beta_m)\,\mathcal{C}_3(\chi_m), \qquad
     S_{m,y} = q_m\,\mathcal{S}_3(\beta_m)\,\mathcal{S}_3(\chi_m), \qquad
     S_{m,z} = q_m\,Q_\square\,\mathcal{C}_3(\beta_m),
     $$

     чья $L^1$-норма тождественно равна $|S_{m,x}| + |S_{m,y}| + |S_{m,z}| = q_m Q_\square^2 = 16\,384\,q_m$ во всех $257 \times 512 = 131\,584$ ориентациях сферы Блоха.
   - Двухфермионный предикат Паули внутри законного потолка $\rho_q \le 4096$

     $$
     \mathcal{P}_{\mathrm{Pauli}}(x) \;\Longleftrightarrow\; \rho_q(x)\,Q_\square^2 + \bigl(|S_x(x)| + |S_y(x)| + |S_z(x)|\bigr) > K_P^2\,Q_\square^2
     $$

     предсказывает строгое различие двух режимов:
     - **антипараллельный спиновый синглет** ($\mathbf{S}(x) = \mathbf{0}$) свободно сосуществует вплоть до полного планковского потолка $\rho_q = 4096$ ($\mathcal{P}_{\mathrm{Pauli}} = \mathrm{false}$);
     - **параллельный спиновый триплет** вдоль произвольной оси Блоха $(\beta, \chi)$ (включая наклонные оси, не совпадающие с осями координат) при $\rho_q > 2048 = K_P^2 / 2$ вызывает инволютивное лучевое отражение $k \leftrightarrow k \oplus 3$ со сдвигом фазы на полуоборот $\Phi_{\mathrm{Pauli}} = 256$.

3. **Устойчивость 3D спинорных вихрей и самофокусировка вселенной `IV(3) = 263`:**
   - Общий $U(1)$-калибровочный сдвиг $\varphi_m \mapsto (\varphi_m + \Phi_{\mathrm{geom}}) \bmod 512$ первого порядка сохраняет относительную спинорную фазу $\chi_m$ и целочисленный заряд $|w| = 1$ трёхмерного вихря на полностью изотропном безшвовом фоне `iso_mod2_20` (в отличие от расщеплённых некогерентных затворов `(g0, g1)`, скручивающих $\varphi_1 - \varphi_0$ в радиальную спираль).
   - В 3D эволюции от безпараметрического начального состояния $\Psi^0 = \mathrm{IV}(3) = 263$ ($L = 24$, $t = 0\dots 96$) одноквантовое одевание $C_{\mathrm{radial}}$ и развёрнутый бильярдный поток $C_{\mathrm{flux}}$ предсказывают:
     - нелинейную самофокусировку пиковой плотности выше начального уровня: $\max_x \rho_q(x)$ растёт с $338$ до $521$ при строгом сохранении полной массы $\sum_x \rho_q(x) = 338\,448$ и границ $2 \le \rho_q \le 4096$;
     - безмонопольное рождение вихревых плакетов ($\mathrm{div}_{\mathrm{cube}} \equiv 0$, число плакетов $0 \to 40 \to 368$ на $t = 0, 1, 2$ по финальной конвенции ветвления `floor((d+255)/512)`);
     - устойчивую трёхплоскостную иерархию зарядов на плотных узлах $N(|w|=1) : N(|w|=2) : N(|w|=3) = 213 : 99 : 25$ ($N(1) > N(2) > N(3) > 0$, массовая доля $|w|=2$ равна $0{,}4074$; до правила «одно число на ребре» в измерении заряда читалось $217 : 100 : 24$ и $0{,}4090$);
     - побитовую обратимость $g^{-t}(g^t(\Psi^0)) = \Psi^0$ без ленты истории.

## Машинная верификация в пяти реализациях

- **Lean 4:** `lean/MtCarrier/CuboctahedronRayTransport.lean` — теоремы `c13_capacity_and_iv_divisibility_lock`, `bloch_euler_l1_norm_and_singlet_cancellation`, `billiard_pair_conservation_bounds_bijection_and_symmetries`, `c13_stream_roundtrip_exact`, `c13_node_density_in_a5_a7_bounds`, `c13_phase_and_pauli_bijections`, `c13_vacuum_stationarity_iv263_emission_and_pauli_singlet_triplet` (`0 sorryAx`, `0 Classical.choice`).
- **Python SSOT:** `python-physics/mt_ca/c13_carrier.py`, `tests/test_c13_carrier.py`, проверки `C13_ray_carrier` и `Cosmo_IV263_two_epoch_bottleneck`.
- **C11:** `c-physics/src/dqm.c` (`dqm_c13_*`), `tests/test_core.c`, побитовый паритет `tests/test_c_parity.py`.
- **.NET 11:** `dotnet-physics/src/Guiders.Physics.Core/C13RayCarrier.cs` (`0 if`, `0 float`), `Core_15_C13RayCarrier_RootFreeEulerPauliVortexAndLeanPythonParity`.
- **Wolfram Language:** `wolfram-mathematics/Core/CarrierAutomaton3D.wl` (`C13*Op`), `VerifyC13RayCarrierModuleOp`.

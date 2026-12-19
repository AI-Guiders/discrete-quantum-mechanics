# 17c. Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [15a. Теорема M_hat = 97: полное число каналов кулоновской силы](15a-coulomb-force-channels-m97.md)

## Утверждение

Для замкнутой барионной клики $K_3$ ($B = 1$) на кластере $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md)):

1. гауссова факторизация числа каналов силы ([15a](15a-coulomb-force-channels-m97.md)) $\hat M = d_{\mathrm{in}}(\square)^2 + \mathrm{mod\_bits}^2 = 4^2 + 9^2 = 97$ в $\mathbb{Z}[i]$ на $2 N_\varphi = 26$ спинорных состояниях задаёт параметры Вольфенштейна матрицы CKM:

    $$
    \bar\rho + i\bar\eta = \frac{4 + 9i}{26}, \qquad
    \lambda = \frac{d}{N_\varphi}\left(1 - \frac{d - 1}{d}\,\delta_{\mathrm{pack}}\right) = \frac{35}{156}, \qquad
    A = \frac{z - 2}{z} = \frac{5}{6};
    $$

2. квант упаковки $\delta_{\mathrm{pack}} = \kappa^2 / z = 1/24$ фиксирует магнитные моменты протона и нейтрона $\mu_p/\mu_N = 67/24$, $\mu_n/\mu_N = -23/12$ ($\mu_p + \mu_n = 7/8\,\mu_N$).

## Доказательство (`Machine`): [Машинная проверка CKM и моментов нуклонов (ParticleSpectrum.lean)](../proofs/17c-baryon-clique-k3-and-ckm-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `elementary_particles_electron_rotor_clique_complex_and_nucleon_moments_operator`

Формальная проверка гауссовой нормы `dInSquare^2 + (modBits d)^2 = mHat d` (`4^2 + 9^2 = 97`), параметров Вольфенштейна (`35/156`, `5/6`, `(4+9i)/26`) и моментов нуклонов (`67/24`, `23/12`, сумма `7/8`).

## Доказательство (`Text`): [Текстовый вывод CKM и моментов нуклонов из M_hat = 4^2 + 9^2](../proofs/17c-baryon-clique-k3-and-ckm-text.md)

*Lean 4:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. В гауссовом кольце спинора $\mathbb{Z}[i]$ число $\hat M = 97$ раскладывается на сумму квадратов внутреннего ветвления квадратной грани $d_{\mathrm{in}}(\square) = 4$ и разрядности регистра $\mathrm{mod\_bits} = 9$, откуда комплексная координата вершины треугольника унитарности равна $(4 + 9i)/(2N_\varphi) = (4 + 9i)/26$ ($\bar\rho = 2/13 \approx 0{,}1538$, $\bar\eta = 9/26 \approx 0{,}3462$, $\gamma = \arctan(9/4) \approx 66{,}04^\circ$).
2. Три ребра треугольника $K_3$ лежат в ортогональных плоскостях $\{XY, YZ, XZ\}$ ($N_c = d = 3$); учёт упаковочной поправки $\delta_{\mathrm{pack}} = \kappa^2 / z = 1/24$ даёт $\lambda = \frac{3}{13}\bigl(1 - \frac{2}{3}\cdot\frac{1}{24}\bigr) = \frac{35}{156}$, $A = \frac{10}{12} = \frac{5}{6}$ и нуклонные моменты $67/24$ и $-23/12$ (согласующиеся с PDG).

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [17b. Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)](17b-electron-rotor-1-1-4-7.md) | [17d. Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s](17d-electroweak-and-strong-couplings.md) →

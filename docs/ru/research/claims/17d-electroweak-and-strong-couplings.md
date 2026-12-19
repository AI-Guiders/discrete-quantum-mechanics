# 17d. Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)
    - **Источник в монографии:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [15b. Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)

## Утверждение

На $13$-узловом кластере $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md)):

1. электрослабый угол Вайнберга на полюсе $M_Z$ равен

    $$
    \sin^2\theta_W(M_Z) = \frac{d}{N_\varphi} + \frac{\kappa^2\,\alpha_{\mathrm{fs}}}{|\triangle|} = \frac{3}{13} + \frac{\alpha_{\mathrm{fs}}}{16} \approx 0{,}231225;
    $$

2. затравочная константа сильной связи на электрослабой шкале $v$ равна

    $$
    \alpha_s(v) = \frac{d \cdot d_{\mathrm{in}}(\square)}{|\triangle|}\,r = \frac{3}{2}\,r = \frac{3}{8\pi} \approx 0{,}119366,
    $$

    что с поправкой на шов кластера $(|\triangle|\,N_\varphi)^{-1} = 1/104$ на полюсе $M_Z$ даёт $\alpha_s(M_Z) \approx 0{,}11788$.

## Вывод (`TextProof`, по `06-si-sm.tex`)

1. В кластере $\mathcal{C}_{13}$ из $N_\varphi = 13$ узлов ровно $d = 3$ задают независимые пространственные оси (древесное отношение $3/13$), а однотактовая спинорная поправка $\kappa^2\alpha_{\mathrm{fs}}/|\triangle| = \alpha_{\mathrm{fs}}/16$ ([15b](15b-fine-structure-alpha-q-sqrt2.md)) выводит значение на $\sin^2\theta_W(M_Z) \approx 0{,}231225$ (PDG: $0{,}23122(4)$).
2. Между $d = 3$ плоскостями барионной клики $K_3$ отношение вершин квадратной грани к треугольным граням равно $d_{\mathrm{in}}(\square)/|\triangle| = 4/8 = 1/2$, а умножение на фазовый вычет такта $r = 1/(4\pi)$ даёт $\alpha_s(v) = \frac{3}{8\pi}$ и $\alpha_s(M_Z) \approx 0{,}11788$ (PDG: $0{,}1179(9)$).

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [17c. Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2](17c-baryon-clique-k3-and-ckm.md) | [17e. Целочисленные знаменатели слабых распадов без фактора pi^3](17e-weak-decay-channels-without-pi3.md) →

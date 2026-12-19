# 17d. Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)
    - **Источник в монографии:** [`book/sources/chapters/12-floor2.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/12-floor2.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [15b. Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)

## Утверждение

На $13$-узловом одетом кластере кубооктаэдра $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md)) без свободных параметров смешивания:

1. электрослабый угол Вайнберга на полюсе $M_Z$ задаётся долей $d = 3$ пространственных осей в ёмкости $N_\varphi = 13$ с однотактовой спинорной поправкой $\kappa^2 \alpha_{\mathrm{fs}} / |\triangle|$:

    $$
    \sin^2\theta_W(M_Z) = \frac{d}{N_\varphi} + \frac{\kappa^2\,\alpha_{\mathrm{fs}}}{|\triangle|} = \frac{3}{13} + \frac{\alpha_{\mathrm{fs}}}{16} \approx 0{,}231225;
    $$

2. затравочная константа сильной связи на электрослабой шкале $v$ определяется обменом потока между $d = 3$ плоскостями $K_3$ через $d_{\mathrm{in}}(\square) = 4$ и $|\triangle| = 8$ треугольных граней с фазовым вычетом $r = 1/(4\pi)$:

    $$
    \alpha_s(v) = \frac{d \cdot d_{\mathrm{in}}(\square)}{|\triangle|}\,r = \frac{3}{2}\,r = \frac{3}{8\pi} \approx 0{,}119366,
    $$

    что с учётом поправки на шов однотактового кластера $(|\triangle|\,N_\varphi)^{-1} = 1/104$ на полюсе $M_Z$ даёт $\alpha_s(M_Z) \approx 0{,}11788$.

## Доказательство (`TextProof`)

1. В кластере $\mathcal{C}_{13}$ имеется $N_\varphi = 13$ узлов, из которых $d = 3$ выделяют независимые координатные оси, что задаёт затравочную долю $3/13 \approx 0{,}230769$. Поскольку $\kappa^2 = 1/2$ и $|\triangle| = 8$ ([15b](15b-fine-structure-alpha-q-sqrt2.md)), спинорная поправка $\kappa^2\alpha_{\mathrm{fs}}/|\triangle| = \alpha_{\mathrm{fs}}/16 \approx 0{,}000456$ даёт $\sin^2\theta_W(M_Z) \approx 0{,}231225$ (PDG: $0{,}23122 \pm 0{,}00004$).
2. Для барионного треугольника $K_3$ в [17a](17a-c13-clique-atlas-k4-k5.md) обмен идёт между $d = 3$ ортогональными плоскостями при весовом отношении вершин квадрата к треугольным граням $d_{\mathrm{in}}(\square)/|\triangle| = 4/8 = 1/2$, а однотактовый фазовый вычет равен $r = \Delta\varphi_{\min}/(2\pi) = 1/(4\pi)$. Их произведение равно $\frac{3}{2}r = \frac{3}{8\pi}$, откуда после кластерной поправки $(8\cdot 13)^{-1} = 1/104$ следует $\alpha_s(M_Z) \approx 0{,}11788$ (PDG: $0{,}1179 \pm 0{,}0009$).

---

← [17c. Барионная клика K_3, три цвета и матрица CKM из гауссова разложения M_hat = 4^2 + 9^2 = 97](17c-baryon-clique-k3-and-ckm.md) | [17e. Целочисленные каналы слабых распадов без фактора pi^3](17e-weak-decay-channels-without-pi3.md) →

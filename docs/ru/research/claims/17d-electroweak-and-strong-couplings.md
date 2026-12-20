# Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `43/190` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)

## Утверждение

На $13$-узловом кластере $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md)):

1.  электрослабый угол Вайнберга на полюсе $M_Z$ равен
    
    $$
    \sin^2\theta_W(M_Z) = \frac{d}{N_\varphi} + \frac{\kappa^2\,\alpha_{\mathrm{fs}}}{|\triangle|} = \frac{3}{13} + \frac{\alpha_{\mathrm{fs}}}{16} \approx 0{,}231225;
    $$

2.  затравочная константа сильной связи на электрослабой шкале $v$ равна
    
    $$
    \alpha_s(v) = \frac{d \cdot d_{\mathrm{in}}(\square)}{|\triangle|}\,r = \frac{3}{2}\,r = \frac{3}{8\pi} \approx 0{,}119366,
    $$
    
    что с поправкой на шов кластера $(|\triangle|\,N_\varphi)^{-1} = 1/104$ на полюсе $M_Z$ даёт $\alpha_s(M_Z) = \frac{3}{8\pi}\cdot\frac{103}{104} \approx 0{,}118218$.

## Доказательство (`Text`): [Текстовый вывод угла Вайнберга и сильной связи alpha_s](../proofs/17d-electroweak-and-strong-couplings-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  **Электрослабый угол Вайнберга $\sin^2\theta_W(M_Z)$:** в $13$-узловом ядре $\mathcal{C}_{13}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) ровно $d = 3$ из $N_\varphi = 13$ узлов задают независимые пространственные оси, что фиксирует древесное отношение $\sin^2\theta_W^{(0)} = 3/13 \approx 0{,}230769$. Учёт однотактовой спинорной поправки через $\kappa^2 = 1/2$, $|\triangle| = 8$ и $\alpha_{\mathrm{fs}} \approx 1/137{,}035999$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md)) даёт:
    
    $$
    \sin^2\theta_W(M_Z) = \frac{3}{13} + \frac{\kappa^2\,\alpha_{\mathrm{fs}}}{|\triangle|} = \frac{3}{13} + \frac{\alpha_{\mathrm{fs}}}{16} \approx 0{,}230769 + 0{,}000456 = 0{,}231225 \quad (\text{PDG: } 0{,}23122(4)).
    $$

2.  **Константа сильной связи $\alpha_s(v)$ и $\alpha_s(M_Z)$:** в барионной клике $K_3$ отношение вершин квадратной грани к числу треугольных граней равно $d_{\mathrm{in}}(\square) / |\triangle| = 4/8 = 1/2$, а умножение на $d = 3$ и фазовый вычет такта $r = 1/(4\pi)$ даёт на шкале $v$:
    
    $$
    \alpha_s(v) = \frac{d \cdot d_{\mathrm{in}}(\square)}{|\triangle|}\,r = \frac{3}{2}\cdot\frac{1}{4\pi} = \frac{3}{8\pi} \approx 0{,}119366.
    $$
    
    Учёт поправки на шов кластера $(|\triangle|\,N_\varphi)^{-1} = 1/104$ на полюсе $M_Z$ даёт:
    
    $$
    \alpha_s(M_Z) = \frac{3}{8\pi}\left(1 - \frac{1}{|\triangle|\,N_\varphi}\right) = \frac{3}{8\pi}\cdot\frac{103}{104} \approx 0{,}118218 \quad (\text{PDG: } 0{,}1179(9)).
    $$

## Следствия

- [Инфракрасный порог сильной связи alpha_s^(IR) = 123/1024 и размерная трансмутация](alpha-s-ir-threshold-and-dimensional-transmutation.md)
- [Сверка переброса фазовой ветви на O_2(3) и кликах K_3 с КХД-инстантонами (ATLAS 3.5 sigma)](../next-steps/qcd-instanton-branch-flip.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

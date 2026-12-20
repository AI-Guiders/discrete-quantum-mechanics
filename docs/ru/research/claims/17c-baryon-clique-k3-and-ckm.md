# Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `42/138` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Теорема M_hat = 97: полное число каналов кулоновской силы](15a-coulomb-force-channels-m97.md)

## Утверждение

Для замкнутой барионной клики $K_3$ ($B = 1$) на кластере $\mathcal{C}_{13}$ ([17a](17a-c13-clique-atlas-k4-k5.md "")):


1.  гауссова факторизация числа каналов силы ([15a](15a-coulomb-force-channels-m97.md "")) $\hat M = d_{\mathrm{in}}(\square)^2 + \mathrm{mod\_bits}^2 = 4^2 + 9^2 = 97$ в $\mathbb{Z}[i]$ на $2 N_\varphi = 26$ спинорных состояниях задаёт параметры Вольфенштейна матрицы CKM:
   
       $$
       \bar\rho + i\bar\eta = \frac{4 + 9i}{26}, \qquad
       \lambda = \frac{d}{N_\varphi}\left(1 - \frac{d - 1}{d}\,\delta_{\mathrm{pack}}\right) = \frac{35}{156}, \qquad
       A = \frac{z - 2}{z} = \frac{5}{6};
       $$
2.  квант упаковки $\delta_{\mathrm{pack}} = \kappa^2 / z = 1/24$ фиксирует магнитные моменты протона и нейтрона $\mu_p/\mu_N = 67/24$, $\mu_n/\mu_N = -23/12$ ($\mu_p + \mu_n = 7/8\,\mu_N$).


*Открытый шаг:* требуется вывод амплитуд смешивания CKM и магнитных моментов нуклонов из динамики клики $K_3$ в операторе $g$, а не только из комбинаторных дробей.

## Доказательство (`Benchmark`): [CE-F-04: сверка вихревого атласа C_13, матриц CKM/PMNS и времён жизни с PDG](../proofs/17c-baryon-clique-k3-and-ckm-experimental.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch07.md)

*Критерий фальсификации:* Статистически значимое (выше 3 sigma) отклонение параметров CKM (bar_rho = 2/13, bar_eta = 9/26, lambda = 35/156, A = 5/6) или моментов нуклонов (67/24, -23/12) от данных PDG при отсутствии поправок на высшие этажи.

*Погрешность / мера согласия:* < 1 sigma across CKM (rho_bar, eta_bar, lambda, A, gamma)

Сверка комбинаторных предсказаний $\mathcal{C}_{13}$ и $\hat M = 4^2 + 9^2 = 97$ с данными PDG подтверждает согласие без свободных параметров: $\bar\rho = 0{,}1538$ (PDG $0{,}159 \pm 0{,}010$), $\bar\eta = 0{,}3462$ (PDG $0{,}348 \pm 0{,}010$), $\lambda = 0{,}22436$ (PDG $0{,}22500 \pm 0{,}00067$), $\gamma = 66{,}04^\circ$ (PDG $65{,}4^\circ \pm 2{,}5^\circ$).

## Доказательство (`Machine`): [Машинная проверка CKM и моментов нуклонов (ParticleSpectrum.lean)](../proofs/17c-baryon-clique-k3-and-ckm-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `ckm_and_nucleon_moments`

## Доказательство (`Text`): [Текстовый вывод CKM и моментов нуклонов из M_hat = 4^2 + 9^2](../proofs/17c-baryon-clique-k3-and-ckm-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  **Гауссова факторизация $\hat M = 97$ и вершина треугольника унитарности:** по [15a](../claims/15a-coulomb-force-channels-m97.md "") число каналов силы равно $\hat M = 97$, которое в гауссовом кольце $\mathbb{Z}[i]$ единственным образом (с точностью до ассоциирования и сопряжения) раскладывается на сумму квадратов внутреннего ветвления квадратной грани $d_{\mathrm{in}}(\square) = 4$ и разрядности регистра $\mathrm{mod\_bits} = 9$:
   
       $$
       \hat M = 4^2 + 9^2 = (4 + 9i)(4 - 9i) = 97.
       $$
   
       Нормировка на удвоенный по спину $13$-узловой кластер $2N_\varphi = 26$ даёт комплексную координату вершины треугольника унитарности:
   
       $$
       \bar\rho + i\bar\eta = \frac{4 + 9i}{26}, \qquad
       \bar\rho = \frac{2}{13} \approx 0{,}1538, \qquad
       \bar\eta = \frac{9}{26} \approx 0{,}3462, \qquad
       \gamma = \arctan\!\left(\frac{9}{4}\right) \approx 66{,}04^\circ.
       $$
2.  **Параметры Вольфенштейна $\lambda$ и $A$:** при кванте упаковки $\delta_{\mathrm{pack}} = \kappa^2 / z = (1/2) / 12 = 1/24$ на трёх ортогональных плоскостях клики $K_3$ ($d = 3$, $N_\varphi = 13$):
   
       $$
       \lambda = \frac{d}{N_\varphi}\left(1 - \frac{d - 1}{d}\,\delta_{\mathrm{pack}}\right) = \frac{3}{13}\left(1 - \frac{2}{3}\cdot\frac{1}{24}\right) = \frac{3}{13}\cdot\frac{35}{36} = \frac{35}{156} \approx 0{,}22436, \qquad
       A = \frac{z - 2}{z} = \frac{10}{12} = \frac{5}{6} \approx 0{,}8333.
       $$
3.  **Магнитные моменты нуклонов:** при мантиссе $K_P = 64$, размерности $d = 3$ и $\delta_{\mathrm{pack}} = 1/24$ дипольный момент протона равен $\mu_p / \mu_N = (K_P + d)\,\delta_{\mathrm{pack}} = \frac{64 + 3}{24} = \frac{67}{24} \approx 2{,}7917$. В силу изоскалярной доли мягкой грани $\mu_p + \mu_n = \frac{d_{\mathrm{soft}}}{d_{\mathrm{soft}} + 1}\,\mu_N = \frac{7}{8}\,\mu_N$ момент нейтрона равен:
   
       $$
       \frac{\mu_n}{\mu_N} = \frac{7}{8} - \frac{67}{24} = \frac{21 - 67}{24} = -\frac{46}{24} = -\frac{23}{12} \approx -1{,}9167.
       $$

## Следствия

- [Барион-фотонное отношение Вселенной eta_B = (45/208) alpha_fs^4](23c-baryon-asymmetry-eta-b.md)
- [2026-12-20: Масса без Хиггса, клики C_13 и Стандартная модель без пи^3](../diary/2026-12-20-07-zigzag-mass-and-c13-layers.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

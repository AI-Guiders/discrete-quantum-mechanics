# Гипотеза: матрицы смешивания (PMNS, CKM), константы связи и моменты нуклонов из инвариантов C_13

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)
    - **Источник в монографии:** [`book/sources/chapters/12-floor2.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/12-floor2.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [15a. Теорема M_hat = 97: полное число каналов кулоновской силы](../claims/15a-coulomb-force-channels-m97.md)
- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](../claims/17a-c13-clique-atlas-k4-k5.md)
- [17b. Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)](../claims/17b-electron-rotor-1-1-4-7.md)

## Постановка

В `book/sources/chapters/12-floor2.tex` и `lean/MtCarrier/ParticleSpectrum.lean` зафиксирован набор рационально-алгебраических сопоставлений наблюдаемых Стандартной модели (PDG) с геометрическими числами кластера $\mathcal{C}_{13}$ и кольца $\mathbb{Z}_{512}$:

- **Сектор лептонов и PMNS:** $Q_{\mathrm{Koide}} = \frac{d-1}{d} = \frac{2}{3}$, $\sin^2\theta_{12}^{\mathrm{PMNS}} = \frac{4}{13}$, $\sin^2\theta_{23}^{\mathrm{PMNS}} = \frac{7}{13}$, $\sin^2\theta_{13}^{\mathrm{PMNS}} = \frac{1}{46}$.
- **Сектор кварков и CKM** (из $\hat M = 4^2 + 9^2 = 97$): $\lambda = \frac{35}{156}$, $A = \frac{5}{6}$, $\bar\rho + i\bar\eta = \frac{4+9i}{26}$.
- **Калибровочные связи:** $\sin^2\theta_W(M_Z) = \frac{3}{13} + \frac{\alpha_{\mathrm{fs}}}{16}$, $\alpha_s(v) = \frac{3}{2}r = \frac{3}{8\pi}$.
- **Магнитные моменты нуклонов и слабые распады:** $\mu_p/\mu_N = \frac{67}{24}$, $\mu_n/\mu_N = -\frac{23}{12}$, $N_{\mathrm{open}}(\mu) = 12 \times (512 - 13) = 5988$, $g_A = \frac{5}{4} + \frac{1}{39} = \frac{199}{156}$.

## Эпистемический статус и открытый шаг

В `ParticleSpectrum.lean` эти отношения заданы явными определениями (`def`) и проверены как арифметические тождества, однако **их динамический вывод из оператора эволюции $g$ и комбинаторики траекторий пока отсутствует**. До построения такого вывода эти соотношения остаются феноменологическими гипотезами, а не доказанными теоремами графа.

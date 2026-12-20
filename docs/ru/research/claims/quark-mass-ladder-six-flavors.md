# Лестница масс шести ароматов кварков (u, d, s, c, b, t)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `159/191` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема M_hat = 97: полное число каналов кулоновской силы](15a-coulomb-force-channels-m97.md)
- [Ступени масс протона и электрона и инфракрасная кулоновская лестница](proton-and-electron-mass-ladder.md)

Безразмерные отношения масс шести ароматов кварков ($u, d, s, c, b, t$) выражаются через инварианты кубооктаэдра $O_2(3)$ и $9$-битного регистра:

$$
\frac{m_u}{m_e} = d_{\mathrm{in}}(\square) = 4, \qquad
\frac{m_d}{m_e} = m = 9, \qquad
\left(\frac{m_u}{m_e}\right)^2 + \left(\frac{m_d}{m_e}\right)^2 = 4^2 + 9^2 = 97 = \hat{M}(3),
$$

$$
\frac{m_p}{m_s} = |O_2(3)| - 2 = 10, \qquad
\frac{m_c}{m_p} = \frac{d_{\mathrm{in}}(\square)}{d} = \frac{4}{3}, \qquad
\frac{m_b}{\alpha_{\mathrm{fs}}\,v} = \frac{d_{\mathrm{out}}(V)}{d} = \frac{7}{3}, \qquad
\left(\frac{m_t^{(\mathrm{bare})}}{v}\right)^2 = \kappa^2 = \frac{1}{2}.
$$

## Доказательство (`Machine`): [Формальная верификация лестницы масс кварков в Lean 4](../proofs/quark-mass-ladder-six-flavors-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `complete_particle_spectrum_quarks_bosons_hadrons_and_cosmology_operator`

## Доказательство (`Text`): [Вывод лестницы масс шести ароматов кварков](../proofs/quark-mass-ladder-six-flavors-text.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)

1.  Гауссов модуль кулоновских каналов силы $\hat{M}(3) = 97$ ([15a](../claims/15a-coulomb-force-channels-m97.md)) однозначно раскладывается в сумму двух квадратов в $\mathbb{Z}[i]$: $97 = 4^2 + 9^2 = d_{\mathrm{in}}(\square)^2 + m^2$, фиксируя $m_u/m_e = 4$ и $m_d/m_e = 9$.
2.  Отношения комбинаторных индексов $O_2(3)$ ($|O_2(3)| - 2 = 10$, $d_{\mathrm{in}}(\square)/d = 4/3$, $d_{\mathrm{out}}(V)/d = 7/3$ и $\kappa^2 = 1/2$ из [Этажа 2](../claims/electroweak-scale-and-higgs-mass-ladder.md)) задают ступени $m_s$, $m_c$, $m_b$ и $m_t^{(\mathrm{bare})}$.

## Следствия

- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)
- [Квантовая теория поля и Стандартная модель (КТП / QFT)](../theories/quantum-field-theory.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

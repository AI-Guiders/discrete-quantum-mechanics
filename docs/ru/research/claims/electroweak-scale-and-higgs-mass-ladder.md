# Электрослабая полка Этажа 2 и лестница масс v, m_H, m_t

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `105/187` · **Язык:** `ru-RU`

## Предпосылки

- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)
- [Три слоя плотности и минимальный радиус одевания ореола R_dress = dx](16b-floor1-dressing-radius-and-cloud.md)

На шестой ступени лестницы пространственных масштабов (Этаж 2, $|\triangle(3)| = 8$ битовых ступеней ослабления из $9$-битного регистра за вычетом бита занятости) с отношением сфер $\kappa = 1/\sqrt{2}$ и $r_{\mathcal{M}} = \Delta\varphi_{\mathrm{disc}} / N_{\mathrm{ring}} = 41/512$:

$$
\frac{v}{E_0} = r_{\mathcal{M}}^{-1/2}\,\alpha_{\mathrm{fs}}^{|\triangle(3)|} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8 \approx \frac{246{,}09\text{ ГэВ}}{E_0},
$$

$$
m_H^{(\mathrm{bare})} = \kappa^2 v = \frac{v}{2}, \qquad
m_H = m_H^{(\mathrm{bare})}\sqrt{1 + \frac{|\triangle(3)|\,\alpha_{\mathrm{fs}}}{\pi\,\kappa^2}} = \frac{v}{2}\sqrt{1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}} \approx 125{,}31\text{ ГэВ}, \qquad
m_t^{(\mathrm{bare})} = \kappa\,v = \frac{v}{\sqrt{2}}.
$$

## Доказательство (`Text`): [Вывод электрослабой полки Этажа 2 и масс v, m_H, m_t](../proofs/electroweak-scale-and-higgs-mass-ladder-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

1.  Из $9$-битного регистра за вычетом старшего бита занятости остаётся $|\triangle(3)| = 8$ битовых ступеней ослабления амплитуды, каждая из которых вносит фактор $\alpha_{\mathrm{fs}}$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md)), а переход к гауссовой огибающей на слое $\mathcal{T}$ вносит $r_{\mathcal{M}}^{-1/2} = \sqrt{512/41}$, что даёт $\frac{v}{E_0} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8$.
2.  Умножение на $\kappa^2 = 1/2$ и $\kappa = 1/\sqrt{2}$ задаёт $m_H^{(\mathrm{bare})} = v/2$ и $m_t^{(\mathrm{bare})} = v/\sqrt{2}$, а однопетлевая поправка по $|\triangle(3)| = 8$ октантам даёт $m_H = m_H^{(\mathrm{bare})}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}$.

## Следствия

- [Безразмерная иерархия гравитации alpha_G через alpha_fs^20](gravitational-coupling-hierarchy-alpha-g.md)
- [Сверхтонкое расщепление водорода 21 см из лестницы масс и магнитного момента клики K_3](hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md)
- [Ступени масс протона и электрона и инфракрасная кулоновская лестница](proton-and-electron-mass-ladder.md)
- [Сводная шкала длин от планковской ячейки до макромира](scale-ladder-planck-to-macro.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

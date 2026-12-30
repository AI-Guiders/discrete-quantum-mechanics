# Фотон

!!! info "OKF / OSN Passport"
    - **Type:** `Entity` (`Particle`) · **Domain:** `electrodynamics` · **Status:** `stable` · **Language:** `ru-RU`
    - **Representation in sort M:** [Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
    - **Representation in sort T:** [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](../claims/16a-floor0-energy-ladder-ne.md)
    - **Wikidata / References:** [`Q35456`](https://www.wikidata.org/wiki/Q35456)

## Prerequisites

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Дискретный закон Фарадея на гранях решётки](../claims/12e-discrete-faraday-law.md)

**Фотон** — квант надпорогового фазового возбуждения: в сорте $\mathcal{M}$ плакетный поток квантуется тождеством $\Phi = 512\,n$ (A10, машинно: `plaquette_flux_eq_512_mul_winding` в `HolonomyMaxwell.lean`), а энергия возбуждения задаётся лестницей $E = n_E E_0$, $n_E = \lfloor |\Phi| / 41 \rfloor$ с квантом $E_0 = E_P/\sqrt{2}$; корпускулярный перенос — ветвь $q \in \{-1, 0, +1\}$ сдвига фазы, волновая часть — остаток $r \in (-256, 256]$ (корпускулярно-волновой дуализм как частное-остаток деления на 512). В сорте $\mathcal{T}$ — безмассовый переносчик электромагнитного взаимодействия; уравнения Максвелла при этом не постулируются, а получаются как точные тождества коцепного комплекса де Рама ($d_1 d_0 = 0$, $d_2 d_1 = 0$) со сдвинутым делением на 512: вторая пара распадается на гладкую волновую часть и целочисленные скачки ветви $k_e$, $n_f$ — источники поля суть целая часть фазовой арифметики регистра.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

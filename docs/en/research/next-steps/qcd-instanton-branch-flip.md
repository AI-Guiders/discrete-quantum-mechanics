# Сверка переброса фазовой ветви k_xy с КХД-инстантонами (ATLAS 3.5 sigma)

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Hypothesis`) · **Domain:** `electrodynamics` · **Sort:** `M` · **Status:** `draft` · **Language:** `ru-RU`
    - **Wikidata / References:** [инстантон (`Q1192916`)](https://www.wikidata.org/wiki/Q1192916) · [nLab](https://ncatlab.org/nlab/show/instanton)

## Prerequisites

- [Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
- [Теорема A11: топологическая устойчивость вихрей](../claims/12b-a11-vortex-stability.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Экспериментальный контекст (ATLAS, ноябрь 2026)

В работе коллаборации ATLAS (*Search for the low-mass isotropic signature of QCD instantons in $pp$ collisions at $\sqrt{s} = 13$ TeV*, [`arXiv:2611.22092v2`](https://arxiv.org/abs/2611.22092 "")) впервые выполнен прямой поиск КХД-инстантонов на БАК в данных низкой светимости ($1.6\ \text{nb}^{-1}$): зафиксирован избыток изотропных низкомассовых событий со статистической значимостью **$3.5\sigma$** (указание на сигнал до порога открытия $5\sigma$).


## Разграничение и точка стыковки с DQM

1.  **Устойчивый вихрь $n_f \in \mathbb{Z}$ ([12a](../claims/12a-a10-flux-quantization.md ""), [12b](../claims/12b-a11-vortex-stability.md "")) не является инстантоном:** из $\operatorname{div}_{\mathrm{cube}} n_f = 0$ следует, что $n_f \ne 0$ — это 3D-пространственная вихревая нить, живущая во времени как мировая трубка, а не 4D-локализованное туннельное событие.
2.  **Акт переброса ветви голономии — дискретный аналог инстантона:** когда реберная разность фаз перешагивает полуоборот Паули $256$, целочисленное неполное частное $k_{xy} \in \mathbb{Z}$ в $(d_0 \varphi)_e = 512\,k_e + A_e$ скачком меняется на $\pm 1$ и рождает (или аннигилирует) пару вихревых плакетов $n_f = \pm 1$ (`book/sources/chapters/08-invariant.tex`). Именно это локализованное в $(x, t)$ событие смены топологического сектора соответствует инстантонному переходу.


## Что нужно проверить

1.  Вывести распределение углов и множественности каскада плакетов при перебросе $k_{xy}$ на $12$-лучевой оболочке $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md "")) и сравнить с наблюдаемой изотропией низкомассовых событий в [`arXiv:2611.22092`](https://arxiv.org/abs/2611.22092 "").
2.  Оценить сечение / вероятность порождения пар плакетов при столкновении встречных волновых пакетов в модели $\mathbb{Z}_{512}$.

*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[QCD]: Quantum Chromodynamics

# Динамика сдвига шага чтения кодона (2, 4, 5 оснований) на автомате

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Hypothesis`) · **Domain:** `genetics` · **Sort:** `M` · **Status:** `draft` · **Language:** `ru-RU`

## Prerequisites

- [Синонимичность 14/16 стеблей и сохранение октетов Румера](../claims/z4-rumer-synonymy-14-of-16.md)
- [Сверка DQM с Catalog I (Claude Conjectures: генетические коды и сплайсинг)](claude-conjectures-catalog1.md)

## Постановка

В каноническом выводе длина кодона равна $d = 3$. При этом в реальных биологических системах (и в гипотезах **II, VII, XII, XV, XX, XXI, XXIII, XL** Catalog I) наблюдаются устойчивые режимы чтения по 2 (`CU`), 4 (`CGGN`, `UAG+1`, `C+GGG`) и 5 (`UUACC`) нуклеотидов.


## Что нужно вывести

1.  Показать, каким образом локальный сдвиг/пауза шага на решётке переключает триплетный шаг ($d=3$) на дублет ($2$, допустимый в Октете I) или на $4$–$5$-нуклеотидный сдвиг без нарушения обратимости.
2.  Зафиксировать результат в отдельном `claims/` и формализовать в `lean/MtCarrier/`.

*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

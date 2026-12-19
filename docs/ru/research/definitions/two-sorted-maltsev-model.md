# Двусортная алгебраическая система по А. И. Мальцеву (M -> T)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `model-theory` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [01. Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](../claims/01-no-external-observer.md)
- [02b. Неделимость ячейки и конечность локального регистра Z_{2^m}](../claims/02b-finite-cell-register.md)

Физическая природа $\mathfrak{U}$ едина и не делится на разные «носители» или субстанции. Вслед за А. И. Мальцевым на два сорта делится исключительно **математическая модель**:

$$
\mathfrak{A} = \langle \mathcal{M},\ \mathcal{T};\ \pi_{\mathcal{M}\to\mathcal{T}},\ \iota_{\mathcal{T}\to\mathcal{M}} \rangle,
$$

где:

- $\mathcal{M}$ — **сорт дискретных конечных регистров** (фундаментальная динамика на решётке, [02b](../claims/02b-finite-cell-register.md));
- $\mathcal{T}$ — **сорт гладких макропоказаний прибора**, образованного конечным числом $N_{\mathrm{scale}}$ ячеек (удобное непрерывное усреднение без выхода за пределы $\mathbb{Q}$);
- $\pi_{\mathcal{M}\to\mathcal{T}} : \mathcal{M} \to \mathcal{T}$ и $\iota_{\mathcal{T}\to\mathcal{M}} : \mathcal{T} \to \mathcal{M}$ — рациональная параметризация Вейерштрасса с общим знаменателем и линейная ретракция:

$$
\iota_{\mathcal{T}\to\mathcal{M}} \circ \pi_{\mathcal{M}\to\mathcal{T}} = \mathrm{id}_{\mathcal{M}},
$$

полностью выражаемые в целочисленной арифметике регистров $\mathcal{M}$ без обращения к $\mathbb{R}$.

## Следствия (где используется)

- [Световой конус](light-cone.md)

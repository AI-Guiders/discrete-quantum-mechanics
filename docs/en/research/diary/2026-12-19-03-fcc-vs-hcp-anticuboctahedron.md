# 2026-12-19: Развилка ГЦК (кубооктаэдр) против ГПУ (антикубооктаэдр)

!!! info "OKF / OSN Passport"
    - **Type:** `Note` (`Observation`) · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Prerequisites

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Изотропия второго момента и сцепление четвёртого момента на O_2(3)](../claims/07-cuboctahedron-laplacian-isotropy.md)
- [Теорема A2: локальность и центральная симметрия O_2(3)](../claims/08b-a2-locality.md)

У трёхмерных плотных упаковок с $12$ ближайшими соседями есть два главных конкурента: ГЦК-кубооктаэдр $O_2(3)$ и скрученный антикубооктаэдр гексагональной плотной упаковки (ГПУ). На первый взгляд оба дают $z = 12$ и одинаковую плотность.


Но при попытке построить коцепной комплекс на рёбрах и антисимметричное расщепление связности $k_{-e} = -k_e$ выяснилось, что локальная электродинамика требует центральной инверсии оболочки ($e \in S \iff -e \in S$, разбиение на $6$ коллинеарных пар). В ГПУ центральная симметрия нарушена ($-N_{\mathrm{HCP}} \ne N_{\mathrm{HCP}}$), поэтому антикубооктаэдр отпал сам собой в пользу $O_2(3)$ ([08b](../claims/08b-a2-locality.md "")).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

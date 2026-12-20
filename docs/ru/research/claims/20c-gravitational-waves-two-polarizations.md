# Две поперечные поляризации гравитационных волн (+, x)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `58/166` · **Язык:** `ru-RU`

## Предпосылки

- [Поляризационный базис гравитационной волны (e^+, e^×)](../definitions/gw-polarizations-plus-cross.md)
- [Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](20f-symmetric-strain-tensor-dof-lemma.md)
- [Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](20e-transverse-wave-momentum-lemma.md)
- [Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md)

## Утверждение

Число независимых физических поляризаций гравитационной волны в сорте $\mathcal{T}$ равно ровно двум поперечным модам с нулевым следом ($+, \times$):


$$
N_{\mathrm{GW}} = |\square| - d - 1 = 6 - 3 - 1 = 2.
$$

## Доказательство (`Text`): [Текстовое доказательство двух поляризаций гравитационных волн](../proofs/20c-gravitational-waves-two-polarizations-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

Рассмотрим плоскую гравитационную волну с ненулевым волновым вектором вдоль оси $z$, $\mathbf{k} = (0, 0, k)$:


$$
h_{ij}^{\mathrm{wave}}(x, t) = \operatorname{Re}\Bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\Bigr).
$$


По лемме [20f](../claims/20f-symmetric-strain-tensor-dof-lemma.md "") матрица амплитуд $A_{ij}$ симметрична ($A_{ij} = A_{ji}$) и образует $6$-мерное пространство с координатами $a = (A_{13}, A_{23}, A_{33}, A_{22}, A_{11}, A_{12})^T$ ($6 = |\square|$).


По лемме [20e](../claims/20e-transverse-wave-momentum-lemma.md "") на эти координаты накладываются три линейных уравнения поперечности:


$$
A_{13} = 0, \qquad A_{23} = 0, \qquad A_{33} = 0,
$$


а по лемме [20](../claims/20-incompressible-traceless-wave-lemma.md "") — условие нулевого следа:


$$
\operatorname{Tr}(A) = A_{11} + A_{22} + A_{33} = 0.
$$


Полученная однородная система $M a = 0$ решена в отдельной задаче [ядра матрицы связей гравитационной волны](../problems/gw-kernel-matrix-m.md ""): $\operatorname{rank} M = 4$, откуда размерность пространства допустимых амплитуд равна


$$
N_{\mathrm{GW}} = \dim\ker M = |\square| - d - 1 = 6 - 3 - 1 = 2,
$$


а общее решение параметризуется двумя свободными координатами $(A_{11}, A_{12})$ в [поляризационном базисе ($e^+, e^\times$)](../definitions/gw-polarizations-plus-cross.md ""):


$$
A = A_{11}\,e^+ + A_{12}\,e^\times.
$$

## Следствия

- [2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи](../diary/2026-12-20-10-gravity-gw-polarizations-and-halo.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Общая теория относительности (уравнения Эйнштейна)](../theories/general-relativity.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

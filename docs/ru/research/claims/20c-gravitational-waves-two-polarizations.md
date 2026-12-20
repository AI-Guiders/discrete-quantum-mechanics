# 20c. Две поперечные поляризации гравитационных волн (+, x)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [Поляризационный базис гравитационной волны (e^+, e^×)](../definitions/gw-polarizations-plus-cross.md)
- [20f. Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](20f-symmetric-strain-tensor-dof-lemma.md)
- [20e. Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](20e-transverse-wave-momentum-lemma.md)
- [20. Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md)

## Утверждение

Число независимых физических поляризаций гравитационной волны в сорте $\mathcal{T}$ равно ровно двум поперечным модам с нулевым следом ($+, \times$):

$$
N_{\mathrm{GW}} = |\square| - d - 1 = 6 - 3 - 1 = 2.
$$

## Доказательство (`Text`): [Текстовое доказательство двух поляризаций гравитационных волн](../proofs/20c-gravitational-waves-two-polarizations-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

Рассмотрим плоскую гравитационную волну $h_{ij}^{\mathrm{wave}}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ с ненулевым волновым вектором, направленным вдоль оси $z$: $\mathbf{k} = (0, 0, k)$.

По лемме [20f](../claims/20f-symmetric-strain-tensor-dof-lemma.md) матрица амплитуд $A_{ij}$ симметрична ($A_{ij} = A_{ji}$) и образует $6$-мерное пространство с координатами $(A_{13}, A_{23}, A_{33}, A_{22}, A_{11}, A_{12})$ ($6 = |\square|$).

По лемме [20e](../claims/20e-transverse-wave-momentum-lemma.md) ($k_j A_{ij} = 0$) на эти координаты накладываются три линейных уравнения:

$$
A_{13} = 0, \qquad A_{23} = 0, \qquad A_{33} = 0,
$$

а по лемме [20](../claims/20-incompressible-traceless-wave-lemma.md) ($\operatorname{Tr}(h^{\mathrm{wave}}) = 0 \implies \operatorname{Tr}(A) = 0$) — ещё одно линейное уравнение:

$$
A_{11} + A_{22} + A_{33} = 0.
$$

Четыре полученных уравнения линейно независимы: в упорядоченном базисе $(A_{13}, A_{23}, A_{33}, A_{22}, A_{11}, A_{12})$ система имеет ступенчатый вид ранга $4$ с решением

$$
A_{13} = A_{31} = 0, \qquad A_{23} = A_{32} = 0, \qquad A_{33} = 0, \qquad A_{22} = -A_{11}.
$$

Следовательно, пространство допустимых амплитуд волны имеет размерность

$$
N_{\mathrm{GW}} = |\square| - d - 1 = 6 - 3 - 1 = 2
$$

и параметризуется двумя свободными координатами $(A_{11}, A_{12})$ в [поляризационном базисе ($e^+, e^\times$)](../definitions/gw-polarizations-plus-cross.md): $A = A_{11}\,e^+ + A_{12}\,e^\times$.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [20f. Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](20f-symmetric-strain-tensor-dof-lemma.md) | [Окно ветвления сплайсинга интронов 12..42](splicing-branch-window-12-42.md) →

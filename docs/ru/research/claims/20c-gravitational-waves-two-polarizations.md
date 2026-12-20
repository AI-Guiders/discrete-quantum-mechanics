# 20c. Две поперечные поляризации гравитационных волн (+, x)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [20. Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md)
- [20e. Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](20e-transverse-wave-momentum-lemma.md)

## Утверждение

Число независимых физических поляризаций гравитационной волны в сорте $\mathcal{T}$ равно ровно двум поперечным модам с нулевым следом ($+, \times$):

$$
N_{\mathrm{GW}} = |\square| - d - 1 = 6 - 3 - 1 = 2.
$$

## Доказательство (`Text`): [Текстовое доказательство двух поляризаций гравитационных волн](../proofs/20c-gravitational-waves-two-polarizations-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. **Число степеней свободы симметричного тензора $h_{ij}$:** в размерности $d = 3$ пространственный симметричный тензор деформации $h_{ij} = h_{ji}$ имеет $\frac{d(d + 1)}{2} = 6$ независимых компонент, что совпадает с числом квадратных граней $|\square| = 6$ кубооктаэдра $O_2(3)$. Для плоской волны $h_{ij}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ выберем ось $z$ вдоль волнового вектора $\mathbf{k} = (0, 0, k)$.
2. **Исключение $d = 3$ продольных мод (лемма 20e):** по лемме [20e](../claims/20e-transverse-wave-momentum-lemma.md) закон сохранения импульса накладывает $d = 3$ независимых условия поперечности $k_j A_{ij} = 0$:

    $$
    A_{13} = A_{31} = 0, \qquad A_{23} = A_{32} = 0, \qquad A_{33} = 0.
    $$

3. **Исключение следа $\operatorname{Tr}(h^{\mathrm{wave}}) = 0$:** по лемме [20](../claims/20-incompressible-traceless-wave-lemma.md) при унитарном сохранении нормы ($A_3$) и потолке жёсткости $K_P$ ($A_7$) след безмассовой волны равен нулю:

    $$
    \operatorname{Tr}(A) = A_{11} + A_{22} + A_{33} = 0 \quad\stackrel{A_{33}=0}{\Longrightarrow}\quad A_{22} = -A_{11}.
    $$

4. **Две независимые моды ($+, \times$):** из $|\square| = 6$ компонент после наложения $3 + 1 = 4$ независимых линейных связей остаётся $N_{\mathrm{GW}} = 6 - 3 - 1 = 2$ физические степени свободы $(A_{11}, A_{12})$, образующие ортогональный базис поперечных мод с нулевым следом ($+, \times$):

    $$
    e^+ = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \qquad
    e^\times = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}.
    $$

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [20e. Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](20e-transverse-wave-momentum-lemma.md) | [Окно ветвления сплайсинга интронов 12..42](splicing-branch-window-12-42.md) →

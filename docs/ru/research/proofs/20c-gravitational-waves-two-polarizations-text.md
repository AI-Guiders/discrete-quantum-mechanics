# Текстовое доказательство двух поляризаций гравитационных волн

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [20c. Две поперечные поляризации гравитационных волн (+, x)](../claims/20c-gravitational-waves-two-polarizations.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. **Число компонент $h_{ij}$ (лемма 20f):** по лемме [20f](../claims/20f-symmetric-strain-tensor-dof-lemma.md) пространственный тензор деформации $h_{ij}$ симметричен и в $d = 3$ имеет ровно $6 = |\square|$ независимых компонент. Для плоской волны $h_{ij}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ выберем ось $z$ вдоль $\mathbf{k} = (0, 0, k)$.
2. **Исключение $d = 3$ продольных мод (лемма 20e):** по лемме [20e](../claims/20e-transverse-wave-momentum-lemma.md) из сохранения импульса следуют $3$ условия поперечности $k_j A_{ij} = 0$:

    $$
    A_{13} = A_{31} = 0, \qquad A_{23} = A_{32} = 0, \qquad A_{33} = 0.
    $$

3. **Исключение следа $\operatorname{Tr}(h^{\mathrm{wave}}) = 0$ (лемма 20):** по лемме [20](../claims/20-incompressible-traceless-wave-lemma.md) при унитарном сохранении нормы ($A_3$) и потолке жёсткости $K_P$ ($A_7$) след безмассовой волны равен нулю:

    $$
    \operatorname{Tr}(A) = A_{11} + A_{22} + A_{33} = 0 \quad\stackrel{A_{33}=0}{\Longrightarrow}\quad A_{22} = -A_{11}.
    $$

4. **Две независимые моды ($+, \times$):** из $|\square| = 6$ компонент после наложения $3 + 1 = 4$ независимых линейных связей остаётся $N_{\mathrm{GW}} = 6 - 3 - 1 = 2$ физические степени свободы $(A_{11}, A_{12})$, образующие ортогональный базис поперечных мод с нулевым следом ($+, \times$):

    $$
    e^+ = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \qquad
    e^\times = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}.
    $$

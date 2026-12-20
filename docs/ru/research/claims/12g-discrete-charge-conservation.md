# Тождественное сохранение вихревого заряда без внешних источников

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `32/183` · **Язык:** `ru-RU`

## Предпосылки

- [Вторая пара Максвелла как тождество скачков ветви k_e и n_f](12f-discrete-ampere-gauss-electric.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)
- [Сопряжённые кограничные операторы d_0^dagger, d_1^dagger (кодифференциалы)](../operators/codifferential-operators.md)

## Утверждение

На любой конфигурации поля $\varphi : \Lambda_{\mathrm{FCC}} \to \mathbb{Z}$ дивергенция вихревого тока $d_1^\dagger B$ тождественно обращается в нуль без привлечения внешних источников или граничных условий:


$$
d_0^\dagger(d_1^\dagger B) = 512\,(d_0^\dagger d_1^\dagger n) \equiv 0.
$$

## Доказательство (`Text`): [Текстовое доказательство сохранения вихревого заряда](../proofs/12g-discrete-charge-conservation-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  На дискретном комплексе коцепей $C^0 \xrightarrow{d_0} C^1 \xrightarrow{d_1} C^2$ со стандартным скалярным произведением $\langle \cdot, \cdot \rangle_k$ сопряжённые операторы $d_0^\dagger : C^1 \to C^0$ и $d_1^\dagger : C^2 \to C^1$ по определению удовлетворяют для любых финитных коцепей $\psi \in C^0$, $u \in C^1$, $v \in C^2$:
   
       $$
       \langle d_0^\dagger u,\; \psi \rangle_0 = \langle u,\; d_0 \psi \rangle_1, \qquad
       \langle d_1^\dagger v,\; u \rangle_1 = \langle v,\; d_1 u \rangle_2.
       $$
2.  Для произвольного узла $x \in \Lambda_{\mathrm{FCC}}$ возьмём в качестве пробной $0$-коцепи его индикатор $\psi = \mathbf{1}_x$ (локально финитный носитель) и применим двойственность дважды к $B = 512\,n$:
   
       $$
       \bigl(d_0^\dagger(d_1^\dagger B)\bigr)_x = \bigl\langle d_0^\dagger(d_1^\dagger B),\; \mathbf{1}_x \bigr\rangle_0 = \bigl\langle d_1^\dagger B,\; d_0 \mathbf{1}_x \bigr\rangle_1 = \bigl\langle B,\; d_1(d_0 \mathbf{1}_x) \bigr\rangle_2.
       $$
3.  В силу нильпотентности $d_1 \circ d_0 = 0$ ([12a](../claims/12a-a10-flux-quantization.md ""), телескопическая сумма $(d_1 d_0 \mathbf{1}_x)_f = 0$ на каждом плакете $f$) имеем $d_1(d_0 \mathbf{1}_x) \equiv 0$, откуда в каждом узле $x$ тождественно выполняется:
   
       $$
       \bigl(d_0^\dagger(d_1^\dagger B)\bigr)_x = 512\,\bigl(d_0^\dagger d_1^\dagger n\bigr)_x \equiv 0.
       $$

## Следствия

- [Классическая электродинамика (уравнения Максвелла)](../theories/classical-electrodynamics.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

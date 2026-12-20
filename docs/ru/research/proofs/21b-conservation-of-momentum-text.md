# Вывод закона сохранения импульса из трансляционной инвариантности FCC

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Закон сохранения импульса](../claims/21b-conservation-of-momentum.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/05-matter.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/05-matter.tex)

По [08b](../claims/08b-a2-locality.md "") оператор шага эволюции $g$ полностью локален на $13$-узловом ядре $B_1(3) = \{0\} \cup O_2(3)$ и одинаков во всех узлах ГЦК-решётки $\Lambda_{\mathrm{FCC}}$ (коммутирует с любым решёточным сдвигом $T_{\mathbf{a}} \Psi(x) := \Psi(x - \mathbf{a})$ при $\mathbf{a} \in \Lambda_{\mathrm{FCC}}$).


Поскольку $g$ и $T_{\mathbf{a}}$ перестановочны, собственные пространства оператора сдвига $T_{\mathbf{a}}$ инвариантны относительно эволюции $g$. В разложении по плоским волнам $e^{i\mathbf{k}\cdot\mathbf{x}}$ сдвиг $T_{\mathbf{a}}$ действует умножением на $e^{-i\mathbf{k}\cdot\mathbf{a}}$, где волновой вектор $\mathbf{k}$ определён однозначно лишь с точностью до векторов обратной решётки $\mathbf{G}_{\mathrm{FCC}}$ (условие $e^{i\mathbf{G}\cdot\mathbf{a}} = 1$). Отсюда на микроуровне $\mathcal{M}$ сохраняется полный квазиимпульс в первой зоне Бриллюэна:


$$
\mathbf{p} = n\,\mathbf{p}_0 + \hbar\mathbf{k}, \qquad \Delta_t \mathbf{p} \equiv \mathbf{0} \pmod{\mathbf{G}_{\mathrm{FCC}}}.
$$


При переходе в сорт $\mathcal{T}$ с помощью оператора $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md "")) на масштабах $\chi \ll 1$ мелкомасштабные моды переброса ($n \ne 0$) подавляются, а центральная симметрия $-O_2(3) = O_2(3)$ обнуляет нечётные моменты, оставляя дивергентную форму локального баланса импульса:


$$
\partial_t \pi_i + \partial_j \sigma_{ij} = 0.
$$

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка

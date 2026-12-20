# Закон сохранения импульса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `56/188` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A2: локальность и центральная симметрия O_2(3)](08b-a2-locality.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md)
- [Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md)

## Утверждение

В силу пространственной однородности ГЦК-решётки $\Lambda_{\mathrm{FCC}}$ и центральной симметрии $-O_2(3) = O_2(3)$ локального ядра $A_2$ ([08b](08b-a2-locality.md "")):


1.  в сорте $\mathcal{M}$ полный импульс замкнутой системы сохраняется с точностью до векторов обратной решётки (квазиимпульс в первой зоне Бриллюэна $|\mathbf{k}| \le \pi / dh$):
   
       $$
       \mathbf{p} = n\,\mathbf{p}_0 + \hbar\mathbf{k} \quad (n \in \mathbb{Z}^3), \qquad \Delta_t \mathbf{p} \equiv \mathbf{0} \pmod{\mathbf{G}_{\mathrm{FCC}}};
       $$
2.  в макропределе сорта $\mathcal{T}$ ($\chi \ll 1$, без процессов переброса) плотность импульса $\pi_i$ и тензор потока импульса $\sigma_{ij}$ в отсутствие внешних источников удовлетворяют локальному закону сохранения:
   
       $$
       \partial_t \pi_i + \partial_j \sigma_{ij} = 0.
       $$

## Доказательство (`Text`): [Вывод закона сохранения импульса из трансляционной инвариантности FCC](../proofs/21b-conservation-of-momentum-text.md)

*Источник:* [`book/sources/chapters/05-matter.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/05-matter.tex)

По [08b](../claims/08b-a2-locality.md "") оператор шага эволюции $g$ полностью локален на $13$-узловом ядре $B_1(3) = \{0\} \cup O_2(3)$ и одинаков во всех узлах ГЦК-решётки $\Lambda_{\mathrm{FCC}}$ (коммутирует с любым решёточным сдвигом $T_{\mathbf{a}} \Psi(x) := \Psi(x - \mathbf{a})$ при $\mathbf{a} \in \Lambda_{\mathrm{FCC}}$).


Поскольку $g$ и $T_{\mathbf{a}}$ перестановочны, собственные пространства оператора сдвига $T_{\mathbf{a}}$ инвариантны относительно эволюции $g$. В разложении по плоским волнам $e^{i\mathbf{k}\cdot\mathbf{x}}$ сдвиг $T_{\mathbf{a}}$ действует умножением на $e^{-i\mathbf{k}\cdot\mathbf{a}}$, где волновой вектор $\mathbf{k}$ определён однозначно лишь с точностью до векторов обратной решётки $\mathbf{G}_{\mathrm{FCC}}$ (условие $e^{i\mathbf{G}\cdot\mathbf{a}} = 1$). Отсюда на микроуровне $\mathcal{M}$ сохраняется полный квазиимпульс в первой зоне Бриллюэна:


$$
\mathbf{p} = n\,\mathbf{p}_0 + \hbar\mathbf{k}, \qquad \Delta_t \mathbf{p} \equiv \mathbf{0} \pmod{\mathbf{G}_{\mathrm{FCC}}}.
$$


При переходе в сорт $\mathcal{T}$ с помощью оператора $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md "")) на масштабах $\chi \ll 1$ мелкомасштабные моды переброса ($n \ne 0$) подавляются, а центральная симметрия $-O_2(3) = O_2(3)$ обнуляет нечётные моменты, оставляя дивергентную форму локального баланса импульса:


$$
\partial_t \pi_i + \partial_j \sigma_{ij} = 0.
$$

## Следствия

- [Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](20e-transverse-wave-momentum-lemma.md)
- [Закон сохранения момента импульса](21c-conservation-of-angular-momentum.md)
- [Дискретная теорема Нётер на решётке O_2(3) x Z_512](21d-discrete-noether-theorem.md)
- [Энергия Ферми и давление вырождения в длинноволновом пределе сорта T](fermi-energy-and-degeneracy-pressure.md)
- [Гидродинамический предел Навье–Стокса в сорте T](navier-stokes-hydrodynamic-limit.md)
- [Классическая (ньютоновская) механика](../theories/classical-mechanics-newton.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Гидродинамика (уравнения Навье–Стокса и Эйлера)](../theories/hydrodynamics-navier-stokes.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка

# Закон сохранения энергии

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `55/190` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)
- [Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md)
- [Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md)

## Утверждение

В однородной по времени $\Delta t$ обратимой динамике автомата $O_2(3) \times \mathbb{Z}_{512}$:


1.  в сорте $\mathcal{M}$ суммарная энергия возбуждений замкнутой системы квантуется на лестнице $E_0$ ([16a](16a-floor0-energy-ladder-ne.md ""), [18a](18a-natural-units-ladder.md "")) и сохраняется как точный симплектический инвариант шага Верле $A_{13}$ ([10](10-symplectic-verlet-a13.md "")):
   
       $$
       E = \sum_{x} n_E(x)\,E_0 \in E_0\cdot\mathbb{Z}, \qquad \Delta_t E = 0;
       $$
2.  в длинноволновом макропределе сорта $\mathcal{T}$ ($\chi \ll 1$ после осреднения $\mathcal{B}_N$, [14](14-measurement-commutativity-bn.md "")) плотность энергии $\mathcal{E}$ и вектор потока энергии $\mathbf{S}$ удовлетворяют локальному закону сохранения:
   
       $$
       \partial_t \mathcal{E} + \nabla \cdot \mathbf{S} = 0.
       $$

## Доказательство (`Text`): [Вывод закона сохранения энергии из шага Верле и квантовой лестницы](../proofs/21a-conservation-of-energy-text.md)

*Источник:* [`book/sources/chapters/05-matter.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/05-matter.tex)

По [10](../claims/10-symplectic-verlet-a13.md "") локальная эволюция без внешней памяти имеет вид двухшаговой схемы Верле на $\mathbb{Z}_{512}$ с постоянным тактом $\Delta t$ ([18a](../claims/18a-natural-units-ladder.md "")). Для линейной колебательной моды с упругой возвращающей силой $\Phi_t = -\omega^2 q_t$ закон шага $q_{t+1} - 2q_t + q_{t-1} = -\omega^2 q_t$ обладает точным дискретным инвариантом (модифицированным гамильтонианом):


$$
I(q_t, q_{t-1}) := \frac{1}{2}\,(q_t - q_{t-1})^2 + \frac{1}{2}\,\omega^2 q_t q_{t-1}.
$$


Вычисляя разность за один шаг, получаем тождественный нуль:


$$
I(q_{t+1}, q_t) - I(q_t, q_{t-1}) = \frac{1}{2}\,(q_{t+1} - q_{t-1})\bigl(q_{t+1} - 2q_t + q_{t-1} + \omega^2 q_t\bigr) = 0.
$$


На нелинейном затворе дискретности энергия каждого возбуждения квантуется целым числом пороговых ступеней $n_E(x) \in \mathbb{Z}_{\ge 0}$ с шагом $E_0$ ([16a](../claims/16a-floor0-energy-ladder-ne.md "")), а однородность такта $\Delta t$ (отсутствие явной зависимости правила $g$ от $t$) сохраняет суммарную энергию $E = \sum_x n_E(x)\,E_0$ в замкнутой системе.


При переходе к сорту $\mathcal{T}$ оператором осреднения $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md "")) в длинноволновом пределе $\chi \ll 1$ разность на ячейке переходит в производную по времени, а перенос по $12$ рёбрам звезды $O_2(3)$ — в дивергенцию вектора потока энергии $\mathbf{S}$, что даёт локальное уравнение непрерывности:


$$
\partial_t \mathcal{E} + \nabla \cdot \mathbf{S} = 0.
$$

## Следствия

- [Дискретная теорема Нётер на решётке O_2(3) x Z_512](21d-discrete-noether-theorem.md)
- [Классическая (ньютоновская) механика](../theories/classical-mechanics-newton.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

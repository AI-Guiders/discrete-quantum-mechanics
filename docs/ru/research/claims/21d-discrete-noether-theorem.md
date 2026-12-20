# Дискретная теорема Нётер на решётке O_2(3) x Z_512

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `60/188` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Закон сохранения энергии](21a-conservation-of-energy.md)
- [Закон сохранения импульса](21b-conservation-of-momentum.md)
- [Закон сохранения момента импульса](21c-conservation-of-angular-momentum.md)

## Утверждение

На дискретном носителе $O_2(3) \times \mathbb{Z}_{512}$ каждой симметрии обратимого локального закона эволюции $g$ однозначно отвечает сохраняющаяся величина (заряд или ток):


1.  глобальная $\mathrm{U}(1)$-инвариантность фазы ([11d](11d-a14-u1-cpt-symmetry.md "")) $\implies$ сохранение локальной нормы ([09b](09b-a3-unitarity.md "")) и электрического заряда $Q = \sum |z|^2$;
2.  однородность шага времени $\Delta t$ $\implies$ сохранение квантованной энергии $E \in E_0\cdot\mathbb{Z}$ ([21a](21a-conservation-of-energy.md ""));
3.  трансляционная инвариантность ГЦК-решётки $\Lambda_{\mathrm{FCC}}$ $\implies$ сохранение квазиимпульса $\mathbf{p}$ по модулю обратной решётки ([21b](21b-conservation-of-momentum.md ""));
4.  $\mathrm{SO}(3)$-изотропия второго момента оболочки $O_2(3)$ $\implies$ сохранение момента импульса $\mathbf{J}$ ([21c](21c-conservation-of-angular-momentum.md ""));
5.  целочисленность скачка ветви $k_e \in \mathbb{Z}$ на фазовом кольце $\mathbb{Z}_{512}$ $\implies$ сохранение топологического заряда $n_f \in \mathbb{Z}$ ([12a](12a-a10-flux-quantization.md "")).

## Доказательство (`Text`): [Доказательство дискретной теоремы Нётер на O_2(3) x Z_512](../proofs/21d-discrete-noether-theorem-text.md)

*Источник:* [`book/sources/chapters/05-matter.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/05-matter.tex)

Для дискретной обратимой системы на носителе $O_2(3) \times \mathbb{Z}_{512}$ каждая инвариантность закона эволюции $g$ относительно группы преобразований индуцирует сохраняющийся инвариант:


1.  Глобальный калибровочный сдвиг фаз $\mathrm{U}(1)$ ([11d](../claims/11d-a14-u1-cpt-symmetry.md "")) оставляет неизменной полярную норму в каждом узле ([09b](../claims/09b-a3-unitarity.md "")), что даёт сохранение суммарного заряда $Q = \sum |z|^2$.
2.  Инвариантность правила $g$ относительно сдвигов на целый такт времени $\Delta t$ фиксирует сохранение квантованной энергии $E \in E_0\cdot\mathbb{Z}$ ([21a](../claims/21a-conservation-of-energy.md "")).
3.  Инвариантность $g$ относительно решёточных трансляций $\Lambda_{\mathrm{FCC}}$ фиксирует сохранение квазиимпульса по модулю векторов обратной решётки ([21b](../claims/21b-conservation-of-momentum.md "")).
4.  $\mathrm{SO}(3)$-изотропия второго момента оболочки $O_2(3)$ в макропределе обеспечивает симметрию тензора напряжений и сохранение полного момента импульса $\mathbf{J}$ ([21c](../claims/21c-conservation-of-angular-momentum.md "")).
5.  Целочисленность скачка ветви $k_e \in \mathbb{Z}$ при расщеплении $(d_0\varphi)_e = 512\,k_e + A_e$ ([12a](../claims/12a-a10-flux-quantization.md "")) фиксирует сохранение топологического заряда $n_f \in \mathbb{Z}$.

## Следствия

- [2026-12-20: Макропредел, законы сохранения и границы применимости CQM](../diary/2026-12-20-09-macro-limit-bohm-and-cqm-boundaries.md)
- [Классическая (ньютоновская) механика](../theories/classical-mechanics-newton.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка

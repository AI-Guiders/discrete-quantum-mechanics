# Доказательство дискретной теоремы Нётер на O_2(3) x Z_512

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Дискретная теорема Нётер на решётке O_2(3) x Z_512](../claims/21d-discrete-noether-theorem.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/05-matter.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/05-matter.tex)

Для дискретной обратимой системы на носителе $O_2(3) \times \mathbb{Z}_{512}$ каждая инвариантность закона эволюции $g$ относительно группы преобразований индуцирует сохраняющийся инвариант:


1.  Глобальный калибровочный сдвиг фаз $\mathrm{U}(1)$ ([11d](../claims/11d-a14-u1-cpt-symmetry.md "")) оставляет неизменной полярную норму в каждом узле ([09b](../claims/09b-a3-unitarity.md "")), что даёт сохранение суммарного заряда $Q = \sum |z|^2$.
2.  Инвариантность правила $g$ относительно сдвигов на целый такт времени $\Delta t$ фиксирует сохранение квантованной энергии $E \in E_0\cdot\mathbb{Z}$ ([21a](../claims/21a-conservation-of-energy.md "")).
3.  Инвариантность $g$ относительно решёточных трансляций $\Lambda_{\mathrm{FCC}}$ фиксирует сохранение квазиимпульса по модулю векторов обратной решётки ([21b](../claims/21b-conservation-of-momentum.md "")).
4.  $\mathrm{SO}(3)$-изотропия второго момента оболочки $O_2(3)$ в макропределе обеспечивает симметрию тензора напряжений и сохранение полного момента импульса $\mathbf{J}$ ([21c](../claims/21c-conservation-of-angular-momentum.md "")).
5.  Целочисленность скачка ветви $k_e \in \mathbb{Z}$ при расщеплении $(d_0\varphi)_e = 512\,k_e + A_e$ ([12a](../claims/12a-a10-flux-quantization.md "")) фиксирует сохранение топологического заряда $n_f \in \mathbb{Z}$.

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

# Текстовое доказательство планковской сшивки с системой СИ

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [18b. Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](../claims/18b-planck-si-bridge.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. На ГЦК-решётке $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) изотропный сферический фронт вписан в однотактовый кубооктаэдр с отношением радиусов $\kappa = 1/\sqrt{2}$. Поэтому макроскопическая скорость света $c$ меньше тактовой скорости переноса по ребру $c_0 = \ell_P/dt$ в $\sqrt{2}$ раз: $c = \kappa\,c_0$.
2. Отсюда истинный такт автомата равен $dt = \ell_P / c_0 = \kappa\,(\ell_P/c) = \kappa\,t_P$, а первичный квант энергии равен $E_0 = \frac{\mathcal{A}_0}{dt} = \frac{\hbar/2}{t_P/\sqrt{2}} = \frac{1}{\sqrt{2}}\,\frac{\hbar}{t_P} = \kappa\,E_P$, что воспроизводит все размерности СИ $(\mathrm{L}, \mathrm{T}, \mathrm{M})$ через $(\ell_P, dt, \mathcal{A}_0)$ ([18a](../claims/18a-natural-units-ladder.md)).
3. Постоянная тонкой структуры $\alpha_{\mathrm{fs}}$ при этом остаётся безразмерной ($[\alpha_{\mathrm{fs}}] = 1$), а элементарный заряд $e_0$ ([определение](../definitions/fine-structure-constant-t.md)) играет роль переводного множителя от целого числа намотки $n \in \mathbb{Z}$ к кулонам.

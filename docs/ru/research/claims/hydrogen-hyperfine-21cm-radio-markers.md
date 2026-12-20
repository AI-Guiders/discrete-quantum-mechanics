# Сверхтонкая линия водорода 21 см, реликтовый квант и лунные радиореперы

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Prediction`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `154/189` · **Язык:** `ru-RU`

## Предпосылки

- [Сверхтонкое расщепление водорода 21 см из лестницы масс и магнитного момента клики K_3](hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md)
- [Первичный гелий BBN (Y_p = 51/208) и температура рекомбинации (3/160)](23d-bbn-helium-and-recombination.md)
- [Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](24a-hydrogen-bond-and-life-windows.md)

Для сверхтонкого перехода нейтрального водорода $\mathrm{HI}$ ([вывод из лестницы масс](hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md ""), $E_{\mathrm{HI}} / \mathrm{BE}_{\mathrm{H}} \approx 4{,}349 \times 10^{-7}$, эталон $f_{\mathrm{HI}} \approx 1420{,}406\text{ МГц}$):


1.  отношение современного теплового кванта реликтового излучения $\Theta_{\mathrm{CMB}}^{\mathrm{alg}} = \frac{3\alpha_{\mathrm{fs}}}{1280}\mathrm{BE}_{\mathrm{H}}$ ([23d](23d-bbn-helium-and-recombination.md "")) к $E_{\mathrm{HI}}$ по порядку величины близко к числу внешних рёберных каналов $d_{\mathrm{out}}(E)\,|\triangle| = 5 \cdot 8 = 40$:


$$
\frac{\Theta_{\mathrm{CMB}}^{\mathrm{alg}}}{E_{\mathrm{HI}}^{\mathrm{DQM}}}
= \frac{2925}{1\,372\,160\,\alpha_{\mathrm{fs}}^2\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}}\,\frac{(1 + m_e/m_p)^3}{1 + \alpha_{\mathrm{fs}}/(2\pi)}
\approx 39{,}33 \approx 40\ (-1{,}7\%);
$$


2.  деление $f_{\mathrm{HI}}$ на мощность причинного ядра $N_\varphi = 13$ и делитель водородной связи $N_{\mathrm{HB}} = 63$ ([24a](24a-hydrogen-bond-and-life-windows.md "")) предлагается в качестве целевых радиореперов для низкочастотных лунных интерферометров:


$$
f_{13} = \frac{f_{\mathrm{HI}}}{N_\varphi} \approx 109{,}26\text{ МГц}, \qquad
f_{63} = \frac{f_{\mathrm{HI}}}{N_{\mathrm{HB}}} \approx 22{,}546\text{ МГц}.
$$


## Открытый шаг (причина статуса `draft`)

Сам сверхтонкий квант $E_{\mathrm{HI}}/\mathrm{BE}_{\mathrm{H}}$ выведен без подгонок в [теореме о 21 см из лестницы масс](hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md ""), однако отношение $\Theta_{\mathrm{CMB}}^{\mathrm{alg}}/E_{\mathrm{HI}}^{\mathrm{DQM}} \approx 39{,}33$ не равно целому числу $40$ тождественно (ввиду множителя $\alpha_{\mathrm{fs}}^{-2}$), а физический механизм генерации селективных космологических спектральных особенностей на субгармониках $f_{\mathrm{HI}}/13$ и $f_{\mathrm{HI}}/63$ (например, при красном смещении $1 + z = 13$ или $63$ эпохи Космического Рассвета) требует прямого расчёта яркостной температуры $21\text{ см}$ спиновой связи Ваутхёйзена–Филда.

## Доказательство (`Text`): [Расчёт отношения реликтового кванта к линии 21 см и лунных радиореперов](../proofs/hydrogen-hyperfine-21cm-radio-markers-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch03.md)

1.  При современной температуре реликтового фона $T_{\mathrm{CMB}} \approx 2{,}725\text{ К}$ тепловой квант равен $\Theta_{\mathrm{CMB}} \approx 2{,}348 \times 10^{-4}\text{ эВ}$, а сверхтонкий квант водорода $21\text{ см}$ ($f_{\mathrm{HI}} \approx 1420{,}406\text{ МГц}$) равен $E_{\mathrm{HI}} = h f_{\mathrm{HI}} \approx 5{,}874 \times 10^{-6}\text{ эВ}$, откуда $\Theta_{\mathrm{CMB}} / E_{\mathrm{HI}} \approx 39{,}97 \approx 40 = d_{\mathrm{out}}(E)\,|\triangle|$.
2.  Деление наблюдаемой $f_{\mathrm{HI}}$ на инварианты $N_\varphi = 13$ и $N_{\mathrm{HB}} = 63$ ([24a](../claims/24a-hydrogen-bond-and-life-windows.md "")) даёт $f_{13} \approx 109{,}26\text{ МГц}$ и $f_{63} \approx 22{,}546\text{ МГц}$.

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

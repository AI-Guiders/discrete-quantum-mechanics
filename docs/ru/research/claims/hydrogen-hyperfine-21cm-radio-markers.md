# Сверхтонкая линия водорода 21 см, реликтовый квант и лунные радиореперы

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Prediction`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `116/187` · **Язык:** `ru-RU`

## Предпосылки

- [Энергия Ридберга водорода и переход Лайман-альфа](hydrogen-rydberg-and-lyman-alpha.md)
- [Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](24a-hydrogen-bond-and-life-windows.md)

Для сверхтонкого перехода нейтрального водорода $\mathrm{HI}$ ($21\text{ см}$, $f_{\mathrm{HI}} \approx 1420{,}406\text{ МГц}$, $E_{\mathrm{HI}} = h f_{\mathrm{HI}}$):


1.  современный тепловой квант реликтового излучения $\Theta_{\mathrm{CMB}}$ связан с $E_{\mathrm{HI}}$ через число внешних рёберных каналов $d_{\mathrm{out}}(E)\,|\triangle| = 5 \cdot 8 = 40$:


$$
\frac{\Theta_{\mathrm{CMB}}}{E_{\mathrm{HI}}} \approx d_{\mathrm{out}}(E)\,|\triangle| = 40;
$$


2.  деление $f_{\mathrm{HI}}$ на мощность причинного ядра $N_\varphi = 13$ и делитель водородной связи $N_{\mathrm{HB}} = 63$ ([24a](24a-hydrogen-bond-and-life-windows.md "")) выделяет целевые радиореперы для лунных интерферометров:


$$
f_{13} = \frac{f_{\mathrm{HI}}}{N_\varphi} \approx 109{,}26\text{ МГц}, \qquad
f_{63} = \frac{f_{\mathrm{HI}}}{N_{\mathrm{HB}}} \approx 22{,}546\text{ МГц}.
$$


*Открытый шаг:* вывести коэффициент $40$ и $f_{\mathrm{HI}}$ напрямую из спин-спинового взаимодействия ядра и электрона в $\mathcal{C}_{13}$ (сейчас опирается на наблюдаемую $f_{\mathrm{HI}}$).

## Доказательство (`Text`): [Расчёт отношения реликтового кванта к линии 21 см и лунных радиореперов](../proofs/hydrogen-hyperfine-21cm-radio-markers-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch03.md)

1.  При современной температуре реликтового фона $T_{\mathrm{CMB}} \approx 2{,}725\text{ К}$ тепловой квант равен $\Theta_{\mathrm{CMB}} \approx 2{,}348 \times 10^{-4}\text{ эВ}$, а сверхтонкий квант водорода $21\text{ см}$ ($f_{\mathrm{HI}} \approx 1420{,}406\text{ МГц}$) равен $E_{\mathrm{HI}} = h f_{\mathrm{HI}} \approx 5{,}874 \times 10^{-6}\text{ эВ}$, откуда $\Theta_{\mathrm{CMB}} / E_{\mathrm{HI}} \approx 39{,}97 \approx 40 = d_{\mathrm{out}}(E)\,|\triangle|$.
2.  Деление наблюдаемой $f_{\mathrm{HI}}$ на инварианты $N_\varphi = 13$ и $N_{\mathrm{HB}} = 63$ ([24a](../claims/24a-hydrogen-bond-and-life-windows.md "")) даёт $f_{13} \approx 109{,}26\text{ МГц}$ и $f_{63} \approx 22{,}546\text{ МГц}$.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

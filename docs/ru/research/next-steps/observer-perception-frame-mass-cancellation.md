# Сокращение массы в длительности кадра восприятия наблюдателя и межвидовой закон слияния мельканий

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [`Q186129`](https://www.wikidata.org/wiki/Q186129)

## Предпосылки

- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](../claims/18b-planck-si-bridge.md)
- [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](../claims/18c-two-speeds-c0-and-c.md)
- [Топологические фазы морфогенеза, шестислойная кортикальная колонка (42, 147, 41) и обратный компилятор фенотипа](morphogenesis-topologies-and-cortical-column-41.md)

Для когерентного макроскопического узла массы $M$ и причинного радиуса $R_{\mathrm{eff}}$ системный шаг $\Delta x_{\mathrm{sys}} = \frac{\hbar}{Mc}$ и системный такт $\Delta t_{\mathrm{sys}} = \frac{\Delta x_{\mathrm{sys}}}{c_0}$ ([две скорости](../claims/18c-two-speeds-c0-and-c.md)) обратно пропорциональны $M$, тогда как информационная ёмкость $I_{\max} = B_V \frac{R_{\mathrm{eff}}}{\Delta x_{\mathrm{sys}}}$ прямо пропорциональна $M$. В их произведении масса $M$ тождественно сокращается:

$$
\tau_{\mathrm{frame}} := I_{\max}\,\Delta t_{\mathrm{sys}} = B_V\,\frac{R_{\mathrm{eff}}}{\Delta x_{\mathrm{sys}}}\,\frac{\Delta x_{\mathrm{sys}}}{c_0} = B_V\,\kappa\,\frac{R_{\mathrm{eff}}}{c}, \qquad
\frac{f_{\mathrm{CFF}}^{(1)}}{f_{\mathrm{CFF}}^{(2)}} = \frac{\tau_{\mathrm{frame}}^{(2)}}{\tau_{\mathrm{frame}}^{(1)}} \approx \frac{R_{\mathrm{eff}}^{(2)}}{R_{\mathrm{eff}}^{(1)}}.
$$

## Открытый шаг (причина статуса `draft`)

Тождественное сокращение массы $M$ в $\tau_{\mathrm{frame}} = B_V \kappa R_{\mathrm{eff}} / c$ даёт световое время пробега масштаба пикосекунд, тогда как физиологическая длительность кадра ($4\text{–}15\text{ мс}$) определяется скоростью ионно-синаптической волны синхронизации $v_{\mathrm{syn}} \ll c$ в нервной ткани: требуется вывести коэффициент замедления $c / v_{\mathrm{syn}}$ из импеданса мембранно-синаптической сети и проверить инвариантность $v_{\mathrm{syn}}$ между таксонами.

## Доказательство (`Benchmark`): [CE-O-01: межвидовая сверка частоты слияния мельканий человека и Drosophila melanogaster](../proofs/observer-perception-frame-mass-cancellation-benchmark.md)

*Источник:* [`docs/ru/making-of/vol4-observer/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol4-observer/ch02.md)

*Погрешность / мера согласия:* R_eff ratio 2.3 / 0.63 = 3.65 vs CFF ratio 250 / (65..70) = 3.57..3.85

Сверка отношения причинных радиусов нервных доменов с электроретинографическими и психофизическими порогами слияния мельканий (`vol4-observer/ch02.md`, табл. `observer-system-quanta`):

- домен синхронизации зрительной коры человека ($R_{\mathrm{eff}} \approx 2{,}3\text{ мм}$): кадр $\tau_{\mathrm{frame}} \approx 13\text{–}15\text{ мс}$, $f_{\mathrm{CFF}} \approx 60\text{–}75\text{ Гц}$;
- оптическая доля плодовой мушки *Drosophila melanogaster* ($R_{\mathrm{eff}} \approx 0{,}63\text{ мм}$): кадр $\tau_{\mathrm{frame}} \approx 4{,}0\text{ мс}$, $f_{\mathrm{CFF}} \approx 250\text{ Гц}$;
- безразмерное отношение радиусов $2{,}3 / 0{,}63 \approx 3{,}65$ согласуется с обратным отношением частот $250 / 68 \approx 3{,}68$ при различии масс тел на $8$ порядков ($70\text{ кг}$ против $1\text{ мг}$).

## Доказательство (`Text`): [Алгебраический вывод сокращения массы в длительности кадра восприятия tau_frame](../proofs/observer-perception-frame-mass-cancellation-text.md)

*Источник:* [`docs/ru/making-of/vol4-observer/ch01.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol4-observer/ch01.md)

1.  Подставляя $\Delta x_{\mathrm{sys}} = \frac{\hbar}{Mc}$ и $\Delta t_{\mathrm{sys}} = \frac{\Delta x_{\mathrm{sys}}}{c_0}$ в $I_{\max} = B_V \frac{R_{\mathrm{eff}}}{\Delta x_{\mathrm{sys}}}$ при $c = \kappa c_0$ ([18c](../claims/18c-two-speeds-c0-and-c.md)), получаем $\tau_{\mathrm{frame}} = I_{\max}\Delta t_{\mathrm{sys}} = B_V \frac{R_{\mathrm{eff}}}{c_0} = B_V \kappa \frac{R_{\mathrm{eff}}}{c}$, где $M$ и $\hbar$ сократились тождественно.
2.  В ионно-мембранной сети нервной ткани при общей водной среде эффективная скорость волны синаптической синхронизации сокращается в межвидовом отношении двух нервных доменов, оставляя $\tau_{\mathrm{frame}}^{(1)} / \tau_{\mathrm{frame}}^{(2)} \approx R_{\mathrm{eff}}^{(1)} / R_{\mathrm{eff}}^{(2)}$ и $f_{\mathrm{CFF}} \propto R_{\mathrm{eff}}^{-1}$ (`Теорема 7.4(4)` в `book1-monograph/ch07.md` и `vol4-observer/ch01.md`–`ch02.md`).

## Следствия

- [Природная механотрансдукция на одеяле Маркова и сопряжение континуальной биомеханики тела (T) с дискретным коннектомом (M)](mechanotransduction-markov-blanket-and-body-connectome-bridge.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

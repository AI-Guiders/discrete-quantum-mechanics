# Подавление бокового pi-перекрывания в третьем периоде

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `125/136` · **Язык:** `ru-RU`

## Предпосылки

- [Ковалентные радиусы первых трёх периодов и кратных связей](covalent-radii-periods-1-to-3.md)

При переходе от углерода ($Z = 6$) к кремнию ($Z = 14$) отношение энергий бокового $\pi$- и $\sigma$-перекрываний убывает как квадрат отношения ординарных ковалентных радиусов:


$$
\frac{E_\pi(\mathrm{Si})/E_\sigma(\mathrm{Si})}{E_\pi(\mathrm{C})/E_\sigma(\mathrm{C})} = \left(\frac{r_{\mathrm{cov}}^{(1)}(\mathrm{C})}{r_{\mathrm{cov}}^{(1)}(\mathrm{Si})}\right)^{\!2} = \left(\frac{9}{13}\right)^{\!2} = \frac{81}{169} < \frac{1}{2}.
$$

## Доказательство (`Text`): [Вывод подавления pi-связи при переходе от углерода к кремнию](../proofs/silicon-pi-bond-suppression-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch04.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch04.md)

Боковое $\pi$-перекрывание $p$-орбиталей относительно $\sigma$-перекрывания убывает обратно пропорционально квадрату длины связи. Из [теоремы о ковалентных радиусах](../claims/covalent-radii-periods-1-to-3.md "") $r_{\mathrm{cov}}^{(1)}(\mathrm{C}) = \frac{27}{13}\kappa a_0$ и $r_{\mathrm{cov}}^{(1)}(\mathrm{Si}) = \frac{39}{13}\kappa a_0$, откуда:


$$
\frac{E_\pi(\mathrm{Si})/E_\sigma(\mathrm{Si})}{E_\pi(\mathrm{C})/E_\sigma(\mathrm{C})} = \left(\frac{r_{\mathrm{cov}}^{(1)}(\mathrm{C})}{r_{\mathrm{cov}}^{(1)}(\mathrm{Si})}\right)^{\!2} = \left(\frac{27}{39}\right)^{\!2} = \left(\frac{9}{13}\right)^{\!2} = \frac{81}{169} \approx 0{,}479 < \frac{1}{2}.
$$

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

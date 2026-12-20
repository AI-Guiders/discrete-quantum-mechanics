# Валентные углы гидридов из кванта упаковки кубооктаэдра

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `101/136` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)

Для гидридов с числом неподелённых электронных пар $m_{\mathrm{LP}} \in \{0, 1, 2\}$ ($\mathrm{CH}_4, \mathrm{NH}_3, \mathrm{H}_2\mathrm{O}$) и квантом упаковки $\delta_{\mathrm{pack}} = \kappa^2 / N_{12} = 1/24$ валентный угол равен:


$$
\cos\theta(m_{\mathrm{LP}}) = -\frac{1}{d} + m_{\mathrm{LP}}\,\delta_{\mathrm{pack}} = -\frac{8 - m_{\mathrm{LP}}}{24}.
$$

## Доказательство (`Text`): [Вывод валентных углов гидридов из кванта упаковки 1/24](../proofs/hydride-bond-angles-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch03.md)

Для тетраэдрической конфигурации ($m_{\mathrm{LP}} = 0$, $\mathrm{CH}_4$) в $d = 3$ угол между связями удовлетворяет $\cos\theta(0) = -1/d = -1/3 = -8/24$. Каждая неподелённая электронная пара $m_{\mathrm{LP}} \in \{1, 2\}$ ($\mathrm{NH}_3, \mathrm{H}_2\mathrm{O}$) сжимает валентный угол на один квант упаковки кубооктаэдра $\delta_{\mathrm{pack}} = \kappa^2/N_{12} = (1/2)/12 = 1/24$, давая $\cos\theta(m_{\mathrm{LP}}) = -\frac{8 - m_{\mathrm{LP}}}{24}$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

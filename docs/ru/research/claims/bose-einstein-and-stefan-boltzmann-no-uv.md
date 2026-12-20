# Распределение Бозе–Эйнштейна, закон Стефана–Больцмана и снятие УФ-катастрофы

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `101/187` · **Язык:** `ru-RU`

## Предпосылки

- [Структурный фактор O_2(3) и устойчивый закон дисперсии в зоне Бриллюэна](brillouin-dispersion-o2-3-stability.md)
- [Ограниченный спектр оператора энергии в 6 квадратах](energy-operator-spectrum-0-to-6-squares.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)

В силу ограниченности волновых векторов первой зоной Бриллюэна $\Lambda_{\mathrm{FCC}}$ и дискретности квантов энергии излучения на ячейке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ ультрафиолетовая катастрофа отсутствует, а в тепловом равновесии на слое $\mathcal{T}$ воспроизводятся распределение Бозе–Эйнштейна и закон Стефана–Больцмана со знаменателем $d \cdot d_{\mathrm{out}}(E) = 3 \cdot 5 = 15$:


$$
\langle n(\omega) \rangle = \frac{1}{e^{\hbar\omega / (k_{\mathrm{B}}T)} - 1}, \qquad
u_{\mathrm{rad}}(T) = \frac{\pi^2}{d\cdot d_{\mathrm{out}}(E)}\,\frac{(k_{\mathrm{B}}T)^4}{(\hbar c)^3} = \frac{\pi^2}{15}\,\frac{(k_{\mathrm{B}}T)^4}{(\hbar c)^3}.
$$

## Доказательство (`Text`): [Вывод распределения Бозе–Эйнштейна и закона Стефана–Больцмана без УФ-катастрофы](../proofs/bose-einstein-and-stefan-boltzmann-no-uv-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch03.md)

1.  Ввиду конечности шага $\Delta x = \ell_P$ ([18b](../claims/18b-planck-si-bridge.md "")) спектр волновых векторов ограничен первой зоной Бриллюэна с дисперсией $\omega(\mathbf{q})$ ([устойчивая дисперсия](../claims/brillouin-dispersion-o2-3-stability.md "")), а энергия на ячейку квантована кратными ступенями ([спектр энергии](../claims/energy-operator-spectrum-0-to-6-squares.md "")), что отсекает УФ-расходимость классического интеграла Рэлея–Джинса.
2.  В длинноволновом пределе ($k_B T \ll E_0$) сумма по модам с двумя поперечными поляризациями даёт стандартное распределение Бозе–Эйнштейна и интеграл $\int_0^\infty \frac{x^3\,\mathrm{d}x}{e^x - 1} = \frac{\pi^4}{15}$, где $15 = d \cdot d_{\mathrm{out}}(E) = 3 \cdot 5$.

## Следствия

- [Классическая термодинамика и статистическая физика](../theories/classical-thermodynamics.md)

*[DAG]: Ориентированный ациклический граф
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

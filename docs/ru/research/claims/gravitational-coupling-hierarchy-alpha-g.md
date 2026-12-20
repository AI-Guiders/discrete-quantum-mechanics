# Безразмерная иерархия гравитации alpha_G через alpha_fs^20

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Prediction`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `100/140` · **Язык:** `ru-RU`

## Предпосылки

- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)

Из иерархии масштабов электрослабого сектора ($\frac{v}{E_0} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8$, $\frac{m_H^{(\mathrm{bare})}}{v} = \frac{1}{2}$, $\frac{m_e}{m_H} = \frac{\alpha_{\mathrm{fs}}^2}{13}$) и планковской сшивки $E_0 = E_P / \sqrt{2}$ ([18b](18b-planck-si-bridge.md "")) отношение массы электрона к планковской массе и гравитационная постоянная тонкой структуры $\alpha_G := \frac{G m_e^2}{\hbar c} = \left(\frac{m_e}{m_P}\right)^2$ имеют вид:


$$
\frac{m_e}{m_P} = \frac{8}{13\sqrt{41}}\,\alpha_{\mathrm{fs}}^{10} \approx 4{,}115 \times 10^{-23}, \qquad
\alpha_G = \frac{64}{6929}\,\alpha_{\mathrm{fs}}^{20} \approx 1{,}694 \times 10^{-45}.
$$


*Открытый шаг:* вывести соотношение $\frac{v}{E_0} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8$ и одевающую поправку к затравочному отношению $m_H^{(\mathrm{bare})}/v = 1/2$ ($\approx 1{,}7\%$ по $m_e/m_P$) в графе `research/`.

## Доказательство (`Benchmark`): [Сверка alpha_G и m_e / m_P с данными CODATA-2022](../proofs/gravitational-coupling-hierarchy-alpha-g-empirical.md)

*Погрешность / мера согласия:* -1.68% on m_e / m_P (-3.32% on alpha_G) at bare m_H/v = 1/2

При $\alpha_{\mathrm{fs}}^{-1} = 137{,}035999187$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md "")):


| Величина | Модель (затравочная $m_H/v = 1/2$) | CODATA-2022 | Отклонение |
| :--- | :---: | :---: | :---: |
| $m_e / m_P$ | $4{,}1154 \times 10^{-23}$ | $4{,}1855 \times 10^{-23}$ | $-1{,}68\%$ |
| $\alpha_G = G m_e^2 / (\hbar c)$ | $1{,}6936 \times 10^{-45}$ | $1{,}7518 \times 10^{-45}$ | $-3{,}32\%$ |

## Доказательство (`Text`): [Алгебраический вывод alpha_G ~ alpha_fs^20 из шкалы v/E_0 и массы электрона](../proofs/gravitational-coupling-hierarchy-alpha-g-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

Из `docs/ru/books/book1-monograph/ch05.md` (уравнения (177), (192) и раздел 5) и планковской сшивки [18b](../claims/18b-planck-si-bridge.md "") ($E_0 = E_P/\sqrt{2} = m_P c^2/\sqrt{2}$):


$$
\frac{m_e}{m_P}
= \frac{m_e}{m_H}\cdot\frac{m_H^{(\mathrm{bare})}}{v}\cdot\frac{v}{E_0}\cdot\frac{E_0}{E_P}
= \frac{\alpha_{\mathrm{fs}}^2}{13}\cdot\frac{1}{2}\cdot\sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8\cdot\frac{1}{\sqrt{2}}
= \frac{16}{26\sqrt{41}}\,\alpha_{\mathrm{fs}}^{10}
= \frac{8}{13\sqrt{41}}\,\alpha_{\mathrm{fs}}^{10}.
$$


Возведение в квадрат даёт $\alpha_G = (m_e/m_P)^2 = \frac{64}{169 \cdot 41}\,\alpha_{\mathrm{fs}}^{20} = \frac{64}{6929}\,\alpha_{\mathrm{fs}}^{20}$.

## Следствия

- [Атомный эталон времени через период Ридберга водорода без G и цезия-133](rydberg-clock-ticks-without-g.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

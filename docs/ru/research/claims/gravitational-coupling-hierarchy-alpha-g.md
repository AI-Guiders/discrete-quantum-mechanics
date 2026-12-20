# Безразмерная иерархия гравитации alpha_G через alpha_fs^20

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `145/175` · **Язык:** `ru-RU`

## Предпосылки

- [Электрослабая полка Этажа 2 и лестница масс v, m_H, m_t](electroweak-scale-and-higgs-mass-ladder.md)
- [Ступени масс протона и электрона и инфракрасная кулоновская лестница](proton-and-electron-mass-ladder.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)

Из электрослабой полки $v/E_0 = \sqrt{512/41}\,\alpha_{\mathrm{fs}}^8$ ([Этаж 2](electroweak-scale-and-higgs-mass-ladder.md "")), ступени массы электрона $m_e = \frac{\alpha_{\mathrm{fs}}^2 m_H}{13}$ ([лестница масс](proton-and-electron-mass-ladder.md "")) и планковской сшивки $E_0 = E_P / \sqrt{2}$ ([18b](18b-planck-si-bridge.md "")) отношение массы электрона к планковской массе и гравитационная постоянная тонкой структуры $\alpha_G := \frac{G m_e^2}{\hbar c} = \left(\frac{m_e}{m_P}\right)^2$ равны:


$$
\frac{m_e}{m_P} = \frac{8}{13\sqrt{41}}\sqrt{1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}}\,\alpha_{\mathrm{fs}}^{10} \approx 4{,}1911 \times 10^{-23},
$$


$$
\alpha_G = \frac{64}{6929}\left(1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}\right)\alpha_{\mathrm{fs}}^{20} \approx 1{,}7566 \times 10^{-45}.
$$

## Доказательство (`Benchmark`): [Сверка alpha_G и m_e / m_P с данными CODATA-2022](../proofs/gravitational-coupling-hierarchy-alpha-g-empirical.md)

*Погрешность / мера согласия:* +0.136% on m_e / m_P (+0.27% on alpha_G)

При $\alpha_{\mathrm{fs}}^{-1} = 137{,}035999187$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md "")):


| Величина | Модель (однопетлевая $m_H$) | CODATA-2022 | Отклонение |
| :--- | :---: | :---: | :---: |
| $m_e / m_P$ | $4{,}1911 \times 10^{-23}$ | $4{,}1855 \times 10^{-23}$ | $+0{,}136\%$ |
| $\alpha_G = G m_e^2 / (\hbar c)$ | $1{,}7566 \times 10^{-45}$ | $1{,}7518 \times 10^{-45}$ | $+0{,}27\%$ |

## Доказательство (`Text`): [Вывод alpha_G ~ alpha_fs^20 из лестницы этажей v/E_0 и массы электрона](../proofs/gravitational-coupling-hierarchy-alpha-g-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

Подстановка $\frac{v}{E_0} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8$, $\frac{m_H}{v} = \frac{1}{2}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}$ ([Этаж 2](../claims/electroweak-scale-and-higgs-mass-ladder.md "")), $\frac{m_e}{m_H} = \frac{\alpha_{\mathrm{fs}}^2}{13}$ ([лестница масс](../claims/proton-and-electron-mass-ladder.md "")) и $E_0 = E_P/\sqrt{2}$ ([18b](../claims/18b-planck-si-bridge.md "")) даёт:


$$
\frac{m_e}{m_P}
= \frac{m_e}{m_H}\cdot\frac{m_H}{v}\cdot\frac{v}{E_0}\cdot\frac{E_0}{E_P}
= \frac{8}{13\sqrt{41}}\sqrt{1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}}\,\alpha_{\mathrm{fs}}^{10}.
$$


Возведение в квадрат даёт $\alpha_G = \frac{64}{6929}\left(1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}\right)\alpha_{\mathrm{fs}}^{20}$.

## Следствия

- [Атомный эталон времени через период Ридберга водорода без G и цезия-133](rydberg-clock-ticks-without-g.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

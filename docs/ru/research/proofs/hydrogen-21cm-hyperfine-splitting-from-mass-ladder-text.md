# Вывод безразмерного сверхтонкого отношения E_HI / BE_H = (1072/975) alpha_fs^3 sqrt(1 + 16 alpha_fs / pi)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Сверхтонкое расщепление водорода 21 см из лестницы масс и магнитного момента клики K_3](../claims/hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

1.  В $s$-состоянии водорода с приведённой массой $\mu_{\mathrm{red}} = m_e / (1 + m_e/m_p)$ контактный матричный элемент спин-спинового взаимодействия Ферми между триплетом ($F = 1$) и синглетом ($F = 0$) равен:


$$
E_{\mathrm{HI}} = \frac{8\pi}{3}\,\frac{\mu_0}{4\pi}\,g_e \mu_B\,g_p \mu_N\,|\psi_{1s}(0)|^2
= \frac{4}{3}\,g_p\,\frac{m_e}{m_p}\,\alpha_{\mathrm{fs}}^4 m_e c^2\,\frac{1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}}{\bigl(1 + \frac{m_e}{m_p}\bigr)^3},
$$


где $g_e/2 = 1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}$ — однопетлевой аномальный момент Швингера, а $\mathrm{BE}_{\mathrm{H}} = \frac{1}{2}\alpha_{\mathrm{fs}}^2 m_e c^2 / (1 + m_e/m_p)$ (либо в отношении к $c R_{\mathrm{H}}$ остаётся куб приведённой массы в волновой функции).


2.  Из [электрослабой ступени](../claims/electroweak-scale-and-higgs-mass-ladder.md "") $m_H = \frac{v}{2}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}$ и [лестницы масс протона и электрона](../claims/proton-and-electron-mass-ladder.md "") $m_p = \frac{25}{48}\alpha_{\mathrm{fs}} v$, $m_e = \frac{\alpha_{\mathrm{fs}}^2 m_H}{13}$ следует:


$$
\frac{m_e}{m_p} = \frac{\frac{1}{26}\alpha_{\mathrm{fs}}^2 v \sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}}{\frac{25}{48}\alpha_{\mathrm{fs}} v} = \frac{24}{325}\,\alpha_{\mathrm{fs}}\sqrt{1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}}.
$$


3.  Подстановка $g_p = 2\,\frac{\mu_p}{\mu_N} = 2 \cdot \frac{67}{24} = \frac{67}{12}$ ([17c](../claims/17c-baryon-clique-k3-and-ckm.md "")) в $\frac{8}{3} g_p \frac{m_e}{m_p} \alpha_{\mathrm{fs}}^2$ даёт рациональный коэффициент $\frac{8}{3} \cdot \frac{67}{12} \cdot \frac{24}{325} = \frac{16 \cdot 67}{975} = \frac{1072}{975}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

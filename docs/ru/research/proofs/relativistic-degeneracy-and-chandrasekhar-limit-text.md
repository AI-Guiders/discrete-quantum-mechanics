# Вывод релятивистского давления вырождения, масштаба Чандрасекара и паулиевской остановки

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Релятивистский предел вырождения, масштаб Чандрасекара и остановка коллапса на потолке A7](../claims/relativistic-degeneracy-and-chandrasekhar-limit.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

1.  При $k_F \gg m_f c / \hbar$ и $k_F \Delta x \ll 1$ закон дисперсии равен $E(\mathbf{k}) = \hbar c |\mathbf{k}|$ ([дисперсия O_2(3)](../claims/brillouin-dispersion-o2-3-stability.md "")). Интегрирование по сфере Ферми с $g_s = 2$ даёт $U = 2\frac{V}{(2\pi)^3}\int_0^{k_F} \hbar c k \cdot 4\pi k^2\,\mathrm{d}k = \frac{3}{4} N_f E_F \propto V^{-1/3}$, откуда $P_{\mathrm{deg}}^{(\mathrm{rel})} = -\left(\frac{\partial U}{\partial V}\right)_{N_f} = \frac{1}{3}\frac{U}{V} = \frac{1}{4} n E_F$.
2.  Из [лестницы масс](../claims/proton-and-electron-mass-ladder.md "") и [Этажа 2](../claims/electroweak-scale-and-higgs-mass-ladder.md "") имеем $\frac{m_p}{m_P} = \frac{25}{48}\alpha_{\mathrm{fs}}\sqrt{\frac{512}{41}}\alpha_{\mathrm{fs}}^8\frac{1}{\sqrt{2}} = \frac{25}{3\sqrt{41}}\alpha_{\mathrm{fs}}^9$, откуда чистый масштаб Чандрасекара равен $\frac{m_P^3}{m_p^2} = \frac{9 \cdot 41}{625}\,\alpha_{\mathrm{fs}}^{-18}\,m_P = \frac{369}{625}\,\alpha_{\mathrm{fs}}^{-18}\,m_P \approx 1{,}877\,M_\odot$ (в макропределе сорта $\mathcal{T}$ интегрирование сферического равновесия шара при $P \propto \rho^{4/3}$ вводит стандартный геометрический фактор $\approx 3{,}098 / \mu_e^2$).
3.  При дальнейшем сжатии до $\Delta x = \ell_P$ плотность на ячейке ограничена потолком $A_7$ ($K_P^2 = 4096$), а превышение [полупорога Паули](../definitions/pauli-density-threshold.md "") $2048$ переводит ядро в несингулярное состояние $D_{\min} = 8192$ ([ядро чёрной дыры](../claims/nonsingular-pauli-black-hole-core.md "")).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

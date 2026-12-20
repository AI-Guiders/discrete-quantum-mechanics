# Релятивистский предел вырождения, масштаб Чандрасекара и остановка коллапса на потолке A7

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `159/187` · **Язык:** `ru-RU`

## Предпосылки

- [Энергия Ферми и давление вырождения в длинноволновом пределе сорта T](fermi-energy-and-degeneracy-pressure.md)
- [Структурный фактор O_2(3) и устойчивый закон дисперсии в зоне Бриллюэна](brillouin-dispersion-o2-3-stability.md)
- [Ступени масс протона и электрона и инфракрасная кулоновская лестница](proton-and-electron-mass-ladder.md)
- [Несингулярное паулиевское ядро чёрной дыры и фактор сжатия 833](nonsingular-pauli-black-hole-core.md)
- [Полупорог плотности Паули P_Pauli(3) = 2048](../definitions/pauli-density-threshold.md)

1.  В ультрарелятивистском режиме ($m_f c / \hbar \ll k_F \ll \pi / \Delta x$) с дисперсией $\omega = c|\mathbf{k}|$ ([устойчивая дисперсия](brillouin-dispersion-o2-3-stability.md "")) давление вырожденного ферми-газа равно:


$$
E_F = \hbar c\,(3\pi^2 n)^{1/3}, \qquad
P_{\mathrm{deg}}^{(\mathrm{rel})} = \frac{1}{4}\,n\,E_F = \frac{(3\pi^2)^{1/3}}{4}\,\hbar c\,n^{4/3};
$$


2.  Баланс гравитационной энергии с $P_{\mathrm{deg}}^{(\mathrm{rel})}$ и отношение $m_p / m_P = \frac{25}{3\sqrt{41}}\,\alpha_{\mathrm{fs}}^9$ ([лестница масс](proton-and-electron-mass-ladder.md "")) задают масштаб Чандрасекара без $G$ через $\alpha_{\mathrm{fs}}^{-18}$:


$$
M_{\mathrm{scale}} = \frac{m_P^3}{m_p^2} = \frac{369}{625}\,\alpha_{\mathrm{fs}}^{-18}\,m_P \approx 3{,}732 \times 10^{30}\text{ кг} \approx 1{,}88\,M_\odot;
$$


3.  При сжатии выше $M_{\mathrm{Ch}}$ до планковского шага $\Delta x = \ell_P$ коллапс не уходит в сингулярность $R \to 0$, а останавливается потолком плотности $A_7$ ($\rho_q \le 4096$) и переключением [полупорога плотности Паули](../definitions/pauli-density-threshold.md "") $P_{\mathrm{Pauli}}(3) = 2048$ ($\mu \ge 46$) в несингулярное ядро с $D_{\min} = \varepsilon(3) = 8192$ ([ядро чёрной дыры](nonsingular-pauli-black-hole-core.md "")).

## Доказательство (`Text`): [Вывод релятивистского давления вырождения, масштаба Чандрасекара и паулиевской остановки](../proofs/relativistic-degeneracy-and-chandrasekhar-limit-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

1.  При $k_F \gg m_f c / \hbar$ и $k_F \Delta x \ll 1$ закон дисперсии равен $E(\mathbf{k}) = \hbar c |\mathbf{k}|$ ([дисперсия O_2(3)](../claims/brillouin-dispersion-o2-3-stability.md "")). Интегрирование по сфере Ферми с $g_s = 2$ даёт $U = 2\frac{V}{(2\pi)^3}\int_0^{k_F} \hbar c k \cdot 4\pi k^2\,\mathrm{d}k = \frac{3}{4} N_f E_F \propto V^{-1/3}$, откуда $P_{\mathrm{deg}}^{(\mathrm{rel})} = -\left(\frac{\partial U}{\partial V}\right)_{N_f} = \frac{1}{3}\frac{U}{V} = \frac{1}{4} n E_F$.
2.  Из [лестницы масс](../claims/proton-and-electron-mass-ladder.md "") и [Этажа 2](../claims/electroweak-scale-and-higgs-mass-ladder.md "") имеем $\frac{m_p}{m_P} = \frac{25}{48}\alpha_{\mathrm{fs}}\sqrt{\frac{512}{41}}\alpha_{\mathrm{fs}}^8\frac{1}{\sqrt{2}} = \frac{25}{3\sqrt{41}}\alpha_{\mathrm{fs}}^9$, откуда чистый масштаб Чандрасекара равен $\frac{m_P^3}{m_p^2} = \frac{9 \cdot 41}{625}\,\alpha_{\mathrm{fs}}^{-18}\,m_P = \frac{369}{625}\,\alpha_{\mathrm{fs}}^{-18}\,m_P \approx 1{,}877\,M_\odot$ (в макропределе сорта $\mathcal{T}$ интегрирование сферического равновесия шара при $P \propto \rho^{4/3}$ вводит стандартный геометрический фактор $\approx 3{,}098 / \mu_e^2$).
3.  При дальнейшем сжатии до $\Delta x = \ell_P$ плотность на ячейке ограничена потолком $A_7$ ($K_P^2 = 4096$), а превышение [полупорога Паули](../definitions/pauli-density-threshold.md "") $2048$ переводит ядро в несингулярное состояние $D_{\min} = 8192$ ([ядро чёрной дыры](../claims/nonsingular-pauli-black-hole-core.md "")).

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

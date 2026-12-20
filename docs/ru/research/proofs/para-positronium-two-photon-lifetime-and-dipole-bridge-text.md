# Вывод масштабного отношения tau_M / tau(1S0) ~ 10^-33 и строгой цепочки лестницы масс без смешения входов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Двухфотонное время жизни пара-позитрония и масштабный мост аннигиляции M -> T (серия CE-A)](../claims/para-positronium-two-photon-lifetime-and-dipole-bridge.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol2-floors/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch07.md)

1.  В связанном состоянии $^1S_0$ электрон-позитронной пары приведённая масса равна $m_e / 2$, боровский радиус удвоен ($R_{\mathrm{Ps}} = 2a_0 = 2N_{a0}\ell_P$), откуда ведущая ширина двухфотонного распада равна $\Gamma_{^1S_0} = \frac{1}{2}\alpha_{\mathrm{fs}}^5 m_e c^2 / \hbar$ и $\tau_{^1S_0} = 1/\Gamma_{^1S_0} = \frac{2\hbar}{m_e c^2 \alpha_{\mathrm{fs}}^5}$.
2.  Отношение времени прямого решёточного контакта $\tau_M = n_{\mathrm{ticks}}\Delta t$ к $\tau_{^1S_0}$ пропорционально $\frac{m_e}{m_P}\alpha_{\mathrm{fs}}^5 \sim 10^{-33}$, что разделяет микроскопические часы столкновения в $\mathcal{M}$ и распад инфракрасного связанного состояния в $\mathcal{T}$.
3.  По протоколу GUM подстановка модельных $m_e$ и $\alpha_{\mathrm{fs}}$ из единой лестницы этажей сохраняет согласованную неопределённость $\frac{u(\tau)}{\tau} \approx \frac{u(m_e)}{m_e} + 5\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}$, тогда как подстановка внешнего эталона CODATA-$m_e$ внутрь ведущего порядка без петлевых поправок некорректно смешивает входы (`vol2-floors/ch07.md`, `CE-A-02`–`CE-A-03`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

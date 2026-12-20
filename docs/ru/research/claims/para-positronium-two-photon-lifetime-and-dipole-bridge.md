# Двухфотонное время жизни пара-позитрония и масштабный мост аннигиляции M -> T (серия CE-A)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `155/190` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [позитроний (`Q624990`)](https://www.wikidata.org/wiki/Q624990) · [БРЭ](https://old.bigenc.ru/text/pozitronii-24dbec)

## Предпосылки

- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)
- [Ступени масс протона и электрона и инфракрасная кулоновская лестница](proton-and-electron-mass-ladder.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

1.  **Двухфронтовый дипольный мост $\mathcal{M} \to \mathcal{T}$:** локальная аннигиляция противоположных топологических зарядов $Q = (+1, -1) \to (0, 0)$ на решётке ГЦК после биномиального огрубления $\mathcal{B}_N$ ([прибор $\mathcal{B}_N$](../operators/measurement-operator-bn.md "")) формирует в сорте $\mathcal{T}$ двухпиковый встречный фронт $\Delta|\Phi|$ с коллинеарностью оси по модулю $\pi$ (отсутствующий в одноимённом контроле `pp_nn`).
2.  **Время жизни синглетного пара-позитрония $^1S_0$ и разделение часов $\tau_M \leftrightarrow \tau_{^1S_0}$:** прямое тактовое столкновение ядер на шаге $\ell_P$ занимает $\tau_M = n_{\mathrm{ticks}}\Delta t$, тогда как в связанном атомном состоянии радиуса $2a_0 = 2N_{a0}\ell_P$ волновое размытие $|\psi(0)|^2 \propto (2a_0)^{-3}$ и фактор $\alpha_{\mathrm{fs}}^5$ ([15b](15b-fine-structure-alpha-q-sqrt2.md "")) растягивают время жизни на $33$ порядка до формулы по строгой лестнице масс ([лестница масс](proton-and-electron-mass-ladder.md "")):


$$
\tau_{^1S_0} = \frac{2\hbar}{m_e c^2\,\alpha_{\mathrm{fs}}^5} \approx 125\text{ пс} \qquad \left(\frac{\tau_M}{\tau_{^1S_0}} \approx 4{,}88 \times 10^{-33}\right).
$$

## Доказательство (`Benchmark`): [CE-A-01 / CE-A-02 / CE-A-03: проверка дипольного моста аннигиляции и сверка tau(para-Ps) с PDG](../proofs/para-positronium-two-photon-lifetime-and-dipole-bridge-benchmark.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch07.md)

*Погрешность / мера согласия:* delta_tau / tau = 9.20e-3, GUM score E_n^(up) = 2.04; dipole axis error 0.0637 +- 0.0103 rad

Результаты серии `CE-A` (`python verify_principles.py --suite sm`, `mt_ca/annihilation_m_t_bundle.py`, табл. `exp-ce-a-02`, `exp-ce-a-03`):


-  **CE-A-01 (`pm_nn` vs `pp_nn` на `VACUUM_BOIL`):** после аннигиляции `pm_nn` огрублённое поле $\Delta|\Phi|$ в средней плоскости даёт $\ge 2$ встречных пика и устойчивую ось диполя (в контроле `pp_nn` ложный диполь отсутствует);
-  **CE-A-02 (ансамбль $n = 12$ ориентаций в $\mathcal{T}$):** средняя угловая невязка коллинеарности $\bar\varepsilon_\pi = 6{,}37 \times 10^{-2}\text{ рад}$ ($\mathrm{SEM} = 1{,}03 \times 10^{-2}\text{ рад}$), $\tau_M / \tau_{\mathrm{PDG}} = 4{,}88 \times 10^{-33}$;
-  **CE-A-03 (время жизни пара-позитрония $^1S_0$ против PDG):** по строгому маршруту лестницы $\delta\tau / \tau = 9{,}20 \times 10^{-3}$, показатель согласия GUM $E_n^{(\mathrm{up})} = 2{,}04$ (`PASS`, в отличие от контрольного смешения с внешним CODATA-$m_e$, где $E_n = 22{,}0$).

## Доказательство (`Text`): [Вывод масштабного отношения tau_M / tau(1S0) ~ 10^-33 и строгой цепочки лестницы масс без смешения входов](../proofs/para-positronium-two-photon-lifetime-and-dipole-bridge-text.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch07.md)

1.  В связанном состоянии $^1S_0$ электрон-позитронной пары приведённая масса равна $m_e / 2$, боровский радиус удвоен ($R_{\mathrm{Ps}} = 2a_0 = 2N_{a0}\ell_P$), откуда ведущая ширина двухфотонного распада равна $\Gamma_{^1S_0} = \frac{1}{2}\alpha_{\mathrm{fs}}^5 m_e c^2 / \hbar$ и $\tau_{^1S_0} = 1/\Gamma_{^1S_0} = \frac{2\hbar}{m_e c^2 \alpha_{\mathrm{fs}}^5}$.
2.  Отношение времени прямого решёточного контакта $\tau_M = n_{\mathrm{ticks}}\Delta t$ к $\tau_{^1S_0}$ пропорционально $\frac{m_e}{m_P}\alpha_{\mathrm{fs}}^5 \sim 10^{-33}$, что разделяет микроскопические часы столкновения в $\mathcal{M}$ и распад инфракрасного связанного состояния в $\mathcal{T}$.
3.  По протоколу GUM подстановка модельных $m_e$ и $\alpha_{\mathrm{fs}}$ из единой лестницы этажей сохраняет согласованную неопределённость $\frac{u(\tau)}{\tau} \approx \frac{u(m_e)}{m_e} + 5\frac{u(\alpha_{\mathrm{fs}})}{\alpha_{\mathrm{fs}}}$, тогда как подстановка внешнего эталона CODATA-$m_e$ внутрь ведущего порядка без петлевых поправок некорректно смешивает входы (`vol2-floors/ch07.md`, `CE-A-02`–`CE-A-03`).

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка

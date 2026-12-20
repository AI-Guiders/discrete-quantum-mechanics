# CE-A-01 / CE-A-02 / CE-A-03: проверка дипольного моста аннигиляции и сверка tau(para-Ps) с PDG

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Двухфотонное время жизни пара-позитрония и масштабный мост аннигиляции M -> T (серия CE-A)](../claims/para-positronium-two-photon-lifetime-and-dipole-bridge.md)
    - **Вид доказательства:** `Benchmark`
    - **Файл:** [`docs/ru/making-of/vol2-floors/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch07.md)
    - **Погрешность / мера согласия:** delta_tau / tau = 9.20e-3, GUM score E_n^(up) = 2.04; dipole axis error 0.0637 +- 0.0103 rad
    - **Набор данных:** `PDG para-positronium 1S0 lifetime & mt_ca/annihilation_m_t_bundle.py (n = 12 rotated head-on ensemble + floor1 pm_nn)`

Результаты серии `CE-A` (`python verify_principles.py --suite sm`, `mt_ca/annihilation_m_t_bundle.py`, табл. `exp-ce-a-02`, `exp-ce-a-03`):


-  **CE-A-01 (`pm_nn` vs `pp_nn` на `VACUUM_BOIL`):** после аннигиляции `pm_nn` огрублённое поле $\Delta|\Phi|$ в средней плоскости даёт $\ge 2$ встречных пика и устойчивую ось диполя (в контроле `pp_nn` ложный диполь отсутствует);
-  **CE-A-02 (ансамбль $n = 12$ ориентаций в $\mathcal{T}$):** средняя угловая невязка коллинеарности $\bar\varepsilon_\pi = 6{,}37 \times 10^{-2}\text{ рад}$ ($\mathrm{SEM} = 1{,}03 \times 10^{-2}\text{ рад}$), $\tau_M / \tau_{\mathrm{PDG}} = 4{,}88 \times 10^{-33}$;
-  **CE-A-03 (время жизни пара-позитрония $^1S_0$ против PDG):** по строгому маршруту лестницы $\delta\tau / \tau = 9{,}20 \times 10^{-3}$, показатель согласия GUM $E_n^{(\mathrm{up})} = 2{,}04$ (`PASS`, в отличие от контрольного смешения с внешним CODATA-$m_e$, где $E_n = 22{,}0$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

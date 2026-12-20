# Сверка водородного эталона времени N_Ry * nu_Ry с sqrt(2) / t_P

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Атомный эталон времени через период Ридберга водорода без G и цезия-133](../claims/rydberg-clock-ticks-without-g.md)
    - **Вид доказательства:** `Benchmark`
    - **Погрешность / мера согласия:** -0.135% relative to sqrt(2) / t_P
    - **Набор данных:** `CODATA-2022 (nu_Ry = c R_inf = 3.2898419602508e15 Hz, t_P = 5.391247e-44 s)`

При $\alpha_{\mathrm{fs}}^{-1} = 137{,}035999187$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md "")) и $\nu_{\mathrm{Ry}} = c R_\infty = 3{,}289842 \times 10^{15}\text{ Гц}$:


-  число тактов на один период Ридберга водорода: $N_{\mathrm{Ry}} \approx 7{,}96274 \times 10^{27}$;
-  тактовая частота без $G$: $N_{\mathrm{Ry}}\,\nu_{\mathrm{Ry}} \approx 2{,}61961 \times 10^{43}\text{ с}^{-1}$ (против $\sqrt{2}/t_P \approx 2{,}62317 \times 10^{43}\text{ с}^{-1}$, отклонение **$-0{,}135\%$**).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

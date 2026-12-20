# Вывод алгебры Клиффорда–Паули на полярной ячейке

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Алгебра Клиффорда–Паули на полярной ячейке](../claims/pauli-clifford-algebra-polar-cell.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)

На нормированной полярной ячейке $(\mu_0, \varphi_0, \mu_1, \varphi_1)$:


1.  оператор $\sigma_1$ переставляет спинорные компоненты $(\mu_0, \varphi_0) \leftrightarrow (\mu_1, \varphi_1)$, откуда $\sigma_1^2 = I$ и $\mu_0^2 + \mu_1^2$ инвариантно;
2.  оператор $\sigma_3$ сдвигает фазу второй компоненты на $\Phi_{\mathrm{Pauli}} = 256 \pmod{512}$, а $R_\pi$ — обе компоненты на $256 \pmod{512}$, откуда $\sigma_3^2 = I$, $R_\pi^2 = I$ и $\sigma_1 \sigma_3 = R_\pi \sigma_3 \sigma_1$;
3.  поскольку амплитуды $|\mu_0|, |\mu_1|$ и фазовые остатки сохраняются в пределах четверть-диска, предикат потолка $A_7$ инвариантен под действием $\sigma_1, \sigma_2, \sigma_3$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

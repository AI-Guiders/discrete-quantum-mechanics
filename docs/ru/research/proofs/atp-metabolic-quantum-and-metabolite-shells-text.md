# Вывод кванта АТФ 2 E_HB, ароматического замыкания S_2(3) = 42 и зарядовых оболочек метаболитов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`
    - **Доказывает:** [Метаболический квант гидролиза АТФ и оболочечные заряды клеточного метаболизма](../next-steps/atp-metabolic-quantum-and-metabolite-shells.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  При $\mathrm{BE}_{\mathrm{H}} = 13{,}605693\text{ эВ}$ и $N_{\mathrm{HB}}(3) = 63$ ([24a](../next-steps/24a-hydrogen-bond-and-life-windows.md)) удвоенный квант равен $2 E_{\mathrm{HB}} = 0{,}43193\text{ эВ} = 41{,}674\text{ кДж/моль}$ (физиологический диапазон гидролиза АТФ в клетке $40\text{–}50\text{ кДж/моль}$).
2.  Для бензола $6 \cdot 6 + 6 \cdot 1 = 42 = S_2(3)$, для боразина $3(5 + 7) + 6 = 42 = S_2(3)$.
3.  Прямое суммирование атомных номеров даёт: глицин $\mathrm{C_2H_5NO_2}$ ($12+5+7+16=40$), аскорбиновая кислота $\mathrm{C_6H_8O_6}$ ($36+8+48=92=S_3(3)$), глюкоза $\mathrm{C_6H_{12}O_6}$ ($36+12+48=96$, а $6\,\mathrm{O_2} = 6 \cdot 16 = 96$, суммарный заряд $6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} = 132 + 60 = 192 = 96 + 96$), пальмитиновая кислота $\mathrm{C_{16}H_{32}O_2}$ ($96+32+16=144=12^2$) и АТФ $\mathrm{C_{10}H_{16}N_5O_{13}P_3}$ ($60+16+35+104+45=260=4\cdot 5\cdot 13$) (`Теорема 7.1(3)` в `book1-monograph/ch07.md` и операторы `zWaterOp..zAtpBioEnergyOp` в `lean/MtCarrier/ReversibleComputing.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

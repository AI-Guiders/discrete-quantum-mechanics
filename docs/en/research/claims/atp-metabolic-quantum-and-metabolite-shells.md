# Метаболический квант гидролиза АТФ и оболочечные заряды клеточного метаболизма

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Hypothesis`) · **Domain:** `biology` · **Sort:** `M->T` · **Status:** `draft` · **DAG order:** `140/190` · **Language:** `ru-RU`
    - **Wikidata / References:** [аденозинтрифосфат (`Q80863`)](https://www.wikidata.org/wiki/Q80863)

## Prerequisites

- [Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](24a-hydrogen-bond-and-life-windows.md)
- [Диофантов отбор полимерных хребтов Z_1 + Z_2 = 13](peptide-backbone-diophantine-13.md)
- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)

1.  **Универсальный метаболический квант АТФ:** при $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}} / 63 \approx 0{,}2160\text{ эВ}$ ($20{,}84\text{ кДж/моль}$, [24a](24a-hydrogen-bond-and-life-windows.md "")) удвоение кванта задаёт свободную энергию гидролиза терминальной фосфатной связи АТФ:


$$
\Delta G_{\mathrm{ATP}} = 2\,E_{\mathrm{HB}} \approx 0{,}432\text{ эВ} \approx 41{,}67\text{ кДж/моль}.
$$


2.  **Ароматическое замыкание на второй сфере $S_2(3) = 42$:** тримеризация диофантовых остовов $Z(\mathrm{C})+Z(\mathrm{N}) = Z(\mathrm{B})+Z(\mathrm{O}) = 13 = N_\varphi(3)$ ([пептидный хребет](peptide-backbone-diophantine-13.md "")) в гексагональном сечении $O_2(3)$ замыкает вторую координационную сферу ([07b](07b-cuboctahedron-spheres-and-surface.md "")):


$$
Z(\mathrm{C_6H_6}) = Z(\mathrm{B_3N_3H_6}) = 42 = S_2(3).
$$


3.  **Канонические зарядовые оболочки метаболитов:** суммарные ядерные заряды базовых молекул метаболизма совпадают с инвариантами $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$: $Z(\mathrm{H_2O}) = Z(\mathrm{NH_3}) = Z(\mathrm{CH_4}) = 10 = Z(\mathrm{Ne})$, $Z(\mathrm{CO_2}) = 22$, $Z(\mathrm{NaCl}) = 28$, мочевина $32 = K_P/2$, глицин $40 = \Delta\varphi_{\mathrm{disc}} - 1$, аланин $48 = 4 \cdot 12$, аскорбиновая кислота $92 = S_3(3)$, глюкоза $Z(\mathrm{C_6H_{12}O_6}) = 12 \cdot 8 = 96 = \widehat{M}(3) - 1$ ($24$ атома, симметричное деление фотосинтеза $6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \to 192 = 96 + 96$), пальмитиновая кислота $144 = |O_2(3)|^2$ и АТФ $Z(\mathrm{C_{10}H_{16}N_5O_{13}P_3}) = 4 \cdot 5 \cdot 13 = 260$.


## Открытый шаг (причина статуса `draft`)

Суммы атомных номеров молекул метаболизма являются комбинаторными инвариантами состава и сами по себе не объясняют динамический отбор этих соединений: требуется вывести энергетический выигрыш гидролиза пирофосфатного мостика $\mathrm{P\text{--}O\text{--}P}$ ($2 E_{\mathrm{HB}}$) и селективность сборки указанных молекул непосредственно из минимума билинейного оператора химической связи на $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$.

## Proof (`Text`): [Вывод кванта АТФ 2 E_HB, ароматического замыкания S_2(3) = 42 и зарядовых оболочек метаболитов](../proofs/atp-metabolic-quantum-and-metabolite-shells-text.md)

*Source:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  При $\mathrm{BE}_{\mathrm{H}} = 13{,}605693\text{ эВ}$ и $N_{\mathrm{HB}}(3) = 63$ ([24a](../claims/24a-hydrogen-bond-and-life-windows.md "")) удвоенный квант равен $2 E_{\mathrm{HB}} = 0{,}43193\text{ эВ} = 41{,}674\text{ кДж/моль}$ (физиологический диапазон гидролиза АТФ в клетке $40\text{–}50\text{ кДж/моль}$).
2.  Для бензола $6 \cdot 6 + 6 \cdot 1 = 42 = S_2(3)$, для боразина $3(5 + 7) + 6 = 42 = S_2(3)$.
3.  Прямое суммирование атомных номеров даёт: глицин $\mathrm{C_2H_5NO_2}$ ($12+5+7+16=40$), аскорбиновая кислота $\mathrm{C_6H_8O_6}$ ($36+8+48=92=S_3(3)$), глюкоза $\mathrm{C_6H_{12}O_6}$ ($36+12+48=96$, а $6\,\mathrm{O_2} = 6 \cdot 16 = 96$, суммарный заряд $6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} = 132 + 60 = 192 = 96 + 96$), пальмитиновая кислота $\mathrm{C_{16}H_{32}O_2}$ ($96+32+16=144=12^2$) и АТФ $\mathrm{C_{10}H_{16}N_5O_{13}P_3}$ ($60+16+35+104+45=260=4\cdot 5\cdot 13$) (`Теорема 7.1(3)` в `book1-monograph/ch07.md` и операторы `zWaterOp..zAtpBioEnergyOp` в `lean/MtCarrier/ReversibleComputing.lean`).

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

# Вывод условий бесфононного согласования тетрацен–оксид–кремний и окна Френеля 288/289

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `condensed-matter` · **Sort:** `M->T` · **Status:** `draft` · **Language:** `ru-RU`
    - **Proves:** [Бесфононная кремниевая фотовольтаика: деление синего кванта 441 -> 2 x 882 нм, замок тетрацена 128 и пассивация Паули](../next-steps/singlet-fission-silicon-photovoltaics-128-lock.md)
    - **Proof kind:** `Text`
    - **File:** [`docs/ru/books/book2-laboratory/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book2-laboratory/ch02.md)

1.  Для шва $\Delta\varphi_{\mathrm{seam}}(3) = \lfloor 256/12 \rfloor = 21$ квадрат равен $441$, удвоение даёт $882 = 6 \cdot 147 = 18 \cdot 49$, а край зоны кремния $3^3 \cdot 41 = 1107$ оставляет запас $1107 - 882 = 225 = (3 \cdot 5)^2 > 0$. Так как $21 < 41$, квантовое число потерь равно $\hat{n}_E(21) = \lfloor 21/41 \rfloor = 0$.
2.  Заряд тетрацена $\mathrm{C_{18}H_{12}}$ равен $18 \cdot 6 + 12 = 120$ (для пентацена $\mathrm{C_{22}H_{14}}$ — $22 \cdot 6 + 14 = 146 = B_3(3) - 1$, что проваливает энергетический порог кремния); добавление атома кислорода $Z(\mathrm{O}) = 8$ даёт $120 + 8 = 128 = Q_\square(3)$, где связывающая задержка $\mathcal{C}_3(128) = 0$ и ток инжекции максимален $\mathcal{S}_3(128) = +128$.
3.  Для непассивированного $\mathrm{AlO_4}$ имеем $(13+32)^2 = 2025 < 2048$ (утечка рекомбинации), тогда как для $\mathrm{SiO_4}$ и водородно-пассивированного $[\mathrm{AlO_4H}]$ заряд равен $46$ и $46^2 = 2116 > 2048$ (включение репульсивного зеркала Паули). Для окна Френеля $(9 + 8)^2 = 17^2 = 289$ и $8 \cdot 4 \cdot 9 = 288 = 289 - 1$ (`book2-laboratory/ch02.md` и `HardwarePhotovoltaics.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

# Текстовое доказательство полупериода Паули A6 (256 тиков)

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](../claims/11b-a6-pauli-ceiling-mixing.md)
    - **Proof kind:** `Text`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Главный симметричный интервал группы $\mathbb{Z}/512\mathbb{Z}$:** для $9$-битного регистра ($N_{\mathrm{ring}} = 2^9 = 512$, [04a](../claims/04a-z512-phase-ring.md)) старший бит нечётности знака имеет вес $2^8 = 256 = N_{\mathrm{ring}} / 2$.

2.  **Потолок направленного сдвига:** каждый элемент группы однозначно представляется представителем со знаком в главном интервале $(-256, +256]$, поэтому максимальный модуль кратчайшего направленного сдвига равен:
    $$|\Phi| \le \Phi_{\mathrm{Pauli}}(3) = \frac{N_{\mathrm{ring}}}{2} = 256.$$

3.  **Обратимое перемешивание:** сдвиг на величину $\Phi_{\mathrm{Pauli}} = 256$ является инволюцией ($a \mapsto a + 256 \pmod{512}$, дважды применимая даёт тождество). В связке с симплектическим шагом Верле ([10](../claims/10-symplectic-verlet-a13.md)) надпороговые вклады закручивают фазу по всему кольцу $\mathbb{Z}_{512}$ без потери информации, порождая обратимое фазовое перемешивание.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

# Вывод двухщелевой интерференции из волнового остатка и порога 41

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Двухщелевая интерференция в пороговом и дифракционном режимах](../claims/double-slit-interference-threshold.md)
    - **Proof kind:** `Text`
    - **File:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

1.  Пока разность фаз остаётся в главном интервале $|r(\delta)| \le 256$, возмущение распространяется по рёбрам $O_2(3)$ как безысточниковая волна ([дуализм](../claims/wave-particle-duality-quotient-remainder.md "")) и линейно складывается на экране: $\Psi_{12} = \Psi_1 + \Psi_2$.
2.  При подпороговой амплитуде одной щели ($I_1 = I_2 = 0$ после порогового затвора $41$) удвоенная синфазная амплитуда $\Psi_1 + \Psi_2$ пересекает порог $41$, давая $I_{12}^{\mathrm{th}} = 46^2 = 2116 > 2048$.
3.  В надпороговом режиме с амплитудой щели $43$ имеем $I_1^{\mathrm{diff}} = 43^2 = 1849$, при синфазном сложении (до потолка $K_P = 64$) $I_{12}^{(0)} = 64^2 = 4096$, при противофазном — $\Psi_1 - \Psi_2 = 0 \implies I_{12}^{(\pi)} = 0$.
4.  Пробник с импульсом $< 41$ тик обнуляется мёртвой зоной затвора ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")) и не разрушает когерентность, тогда как срабатывание детектора пути в одной щели сбрасывает фазу и уничтожает интерференцию.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

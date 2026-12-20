# Вывод ограниченного спектра энергии в 6 квадратах

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Ограниченный спектр оператора энергии в 6 квадратах](../claims/energy-operator-spectrum-0-to-6-squares.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)

1.  Из порогового затвора ворот ($|\Phi_{\mathrm{gate}}| \le \Phi_{\mathrm{Pauli}} = 256$) и делимости $256 / 41 = 6$ с остатком $10$ следует верхняя граница $n_E(\Phi_{\mathrm{gate}}) = \lfloor |\Phi_{\mathrm{gate}}| / 41 \rfloor \le 6 = |\square|$.
2.  В силу мёртвой зоны Гейзенберга ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")) либо $\Phi_{\mathrm{gate}} = 0$, либо $|\Phi_{\mathrm{gate}}| \ge 41$, откуда $n_E(\Phi_{\mathrm{gate}}) = 0 \iff \Phi_{\mathrm{gate}} = 0$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

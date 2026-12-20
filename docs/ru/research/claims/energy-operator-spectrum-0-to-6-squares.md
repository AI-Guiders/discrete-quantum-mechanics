# Ограниченный спектр оператора энергии в 6 квадратах

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `101/191` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)
- [Пороговый затвор Гейзенберга–Паули Phi_gate и оператор энергии n_E](../operators/heisenberg-pauli-gate-and-energy-operator.md)

Для фазового отклика ворот $\Phi_{\mathrm{gate}}$ на $\mathbb{Z}/512\mathbb{Z}$ дискретное энергетическое число $n_E(\Phi_{\mathrm{gate}}) = \lfloor |\Phi_{\mathrm{gate}}| / \Delta\varphi_{\mathrm{disc}} \rfloor$ удовлетворяет:

$$
0 \le n_E(\Phi_{\mathrm{gate}}) \le |\square| = 6, \qquad
n_E(\Phi_{\mathrm{gate}}) = 0 \iff \Phi_{\mathrm{gate}} = 0.
$$

## Доказательство (`Machine`): [Формальная верификация спектра оператора энергии 0..6 в Lean 4](../proofs/energy-operator-spectrum-0-to-6-squares-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `energy_operator_spectrum_0_to_6_squares`

## Доказательство (`Text`): [Вывод ограниченного спектра энергии в 6 квадратах](../proofs/energy-operator-spectrum-0-to-6-squares-text.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)

1.  Из порогового затвора ворот ($|\Phi_{\mathrm{gate}}| \le \Phi_{\mathrm{Pauli}} = 256$) и делимости $256 / 41 = 6$ с остатком $10$ следует верхняя граница $n_E(\Phi_{\mathrm{gate}}) = \lfloor |\Phi_{\mathrm{gate}}| / 41 \rfloor \le 6 = |\square|$.
2.  В силу мёртвой зоны Гейзенберга ([11c](../claims/11c-a8-heisenberg-deadband-41.md)) либо $\Phi_{\mathrm{gate}} = 0$, либо $|\Phi_{\mathrm{gate}}| \ge 41$, откуда $n_E(\Phi_{\mathrm{gate}}) = 0 \iff \Phi_{\mathrm{gate}} = 0$.

## Следствия

- [Распределение Бозе–Эйнштейна, закон Стефана–Больцмана и снятие УФ-катастрофы](bose-einstein-and-stefan-boltzmann-no-uv.md)
- [Полное квантование фазового пространства и всех наблюдаемых в сорте M](complete-quantization-phase-space-and-observables.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)
- [Теория возмущений (квантовая механика)](../theories/perturbation-theory.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

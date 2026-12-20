# 24d. Аллометрическая лестница (k - 1)/k для режимов метаболизма

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [24b. Автономный отбор шести биометаллов в тетрапиррольной клетке N_4](24b-tetrapyrrole-biometal-selection.md)

## Утверждение

Геометрическая лестница $(k - 1)/k$ на трёх симплициальных параметрах $k \in \{d,\, d_{\mathrm{in}}(\square),\, d_{\mathrm{out}}(E)\} = \{3, 4, 5\}$ задаёт три базовых режима метаболического скейлинга ($B \propto M^{\beta_{\mathrm{met}}}$):

$$
\beta_{\mathrm{met}}(3) = \frac{2}{3}\ (\text{поверхностный}), \qquad
\beta_{\mathrm{met}}(4) = \frac{3}{4}\ (\text{сосудистый Клайбера}), \qquad
\beta_{\mathrm{met}}(5) = \frac{4}{5}\ (\text{высоконагруженный}).
$$

## Доказательство (`Machine`): [Формальная верификация аллометрической лестницы (k-1)/k в Lean 4](../proofs/24d-allometry-scaling-ladder-lean4.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean) · `generative_biometal_discovery_and_multi_regime_allometry_operator`



## Доказательство (`Text`): [Вывод аллометрической лестницы (k - 1)/k для k = 3, 4, 5](../proofs/24d-allometry-scaling-ladder-text.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean)

В трёхмерном кластере $O_2(3)$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) естественными числами каналов переноса выступают пространственная размерность $d = 3$, внутреннее ветвление квадратной грани $d_{\mathrm{in}}(\square) = 4$ и внешнее рёберное ветвление $d_{\mathrm{out}}(E) = 5$.

Для $k$-канальной транспортной сети доля активных несопряжённых потоков, задающая показатель масштабирования $B \propto M^{(k - 1)/k}$, при $k \in \{3, 4, 5\}$ принимает значения:

$$
\frac{3 - 1}{3} = \frac{2}{3}, \qquad
\frac{4 - 1}{4} = \frac{3}{4}, \qquad
\frac{5 - 1}{5} = \frac{4}{5}.
$$

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [24c. Нуклеосома хроматина B_3 = 147 и несовпадение с капсидами Каспара–Клуга](24c-chromatin-nucleosome-147-and-capsids.md) | [25a. Границы применимости непрерывной квантовой механики (CQM)](25a-cqm-applicability-hoare-triple.md) →

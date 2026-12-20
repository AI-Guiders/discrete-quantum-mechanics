# Аллометрическая лестница (k - 1)/k для режимов метаболизма

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `133/183` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Автономный отбор шести биометаллов в тетрапиррольной клетке N_4](24b-tetrapyrrole-biometal-selection.md)

Геометрическая лестница $(k - 1)/k$ на трёх симплициальных параметрах $k \in \{d,\, d_{\mathrm{in}}(\square),\, d_{\mathrm{out}}(E)\} = \{3, 4, 5\}$ сопоставляется трём режимам метаболического скейлинга ($B \propto M^{\beta_{\mathrm{met}}}$):


$$
\beta_{\mathrm{met}}(3) = \frac{2}{3}\ (\text{поверхностный}), \qquad
\beta_{\mathrm{met}}(4) = \frac{3}{4}\ (\text{сосудистый Клайбера}), \qquad
\beta_{\mathrm{met}}(5) = \frac{4}{5}\ (\text{высоконагруженный}).
$$


## Открытый шаг (причина статуса `draft`)

Показатель $2/3$ следует из евклидова отношения поверхности к объёму в $d = 3$, однако показатели $3/4$ и $4/5$ требуют гидродинамического вывода из минимизации диссипации в иерархической ветвящейся транспортной сети (аналог модели Уэста–Брауна–Энквиста), а не прямого подставления степеней графа $d_{\mathrm{in}}(\square) = 4$ и $d_{\mathrm{out}}(E) = 5$.

## Доказательство (`Machine`): [Формальная верификация аллометрической лестницы (k-1)/k в Lean 4](../proofs/24d-allometry-scaling-ladder-lean4.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean) · `generative_biometal_discovery_and_multi_regime_allometry_operator`

## Доказательство (`Text`): [Вывод аллометрической лестницы (k - 1)/k для k = 3, 4, 5](../proofs/24d-allometry-scaling-ladder-text.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean)

В трёхмерном кластере $O_2(3)$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")) естественными числами каналов переноса выступают пространственная размерность $d = 3$, внутреннее ветвление квадратной грани $d_{\mathrm{in}}(\square) = 4$ и внешнее рёберное ветвление $d_{\mathrm{out}}(E) = 5$.


Для $k$-канальной транспортной сети доля активных несопряжённых потоков, задающая показатель масштабирования $B \propto M^{(k - 1)/k}$, при $k \in \{3, 4, 5\}$ принимает значения:


$$
\frac{3 - 1}{3} = \frac{2}{3}, \qquad
\frac{4 - 1}{4} = \frac{3}{4}, \qquad
\frac{5 - 1}{5} = \frac{4}{5}.
$$

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

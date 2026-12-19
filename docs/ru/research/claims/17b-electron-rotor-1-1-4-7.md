# 17b. Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)
    - **Источник в монографии:** [`book/sources/chapters/12-floor2.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/12-floor2.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Вихрь (сорт M)](../definitions/vortex-m.md)
- [Спинор (сорт M)](../definitions/spinor-m.md)

## Утверждение

Элементарный заряженный лептон (электрон в основном состоянии) в дискретном сорте $\mathcal{M}$ представляет собой спинорный вихрь с единичным числом намотки $|n| = 1$ без замкнутой барионной клики $K_3$ ($B = 0$, класс $K_1$), распределённый по $13$-узловому кластеру $\mathcal{C}_{13}$ в каноническом слоевом разбиении относительно опорной вершины $v_0 \in O_2(3)$:

$$
N_\varphi = 1_{\mathrm{core}} + d_{\mathrm{in}}(V) + d_{\mathrm{same}}(V) + d_{\mathrm{out}}(V) = 1 + 1 + 4 + 7 = 13.
$$

## Доказательство (`TextProof`)

1. Для фиксированной опорной вершины $v_0 = (0, 1, 1) \in O_2(3)$ операторы `electronRotorSelfLayerOp`, `electronRotorSameLayerOp` и `electronRotorOutLayerOp` в `lean/MtCarrier/ParticleSpectrum.lean` строго разбивают $12$ вершин оболочки $O_2(3)$ по квадрату расстояния $\|u - v_0\|_2^2$:
    - $d_{\mathrm{in}}(V) = 1$ — сама опорная вершина ($\|u - v_0\|_2^2 = 0$);
    - $d_{\mathrm{same}}(V) = 4$ — ближайшие соседи $v_0$ на оболочке ($\|u - v_0\|_2^2 = 2$);
    - $d_{\mathrm{out}}(V) = 7 = |\triangle| - 1$ — несмежные внешние вершины ($\|u - v_0\|_2^2 > 2$).
2. С добавлением центрального узла $1_{\mathrm{core}}$ ([17a](17a-c13-clique-atlas-k4-k5.md)) полная ёмкость лептонного ротора равна $N_\varphi = 1 + 1 + 4 + 7 = 13$.
3. Вращение амплитудной тройки по $d = 3$ ортогональным осям ротора ($g \in \{0, 1, 2\}$) порождает три поколения заряженных лептонов $(e, \mu, \tau)$ с точным инвариантом Коидэ $Q_{\mathrm{Koide}} = (d - 1)/d = 2/3$, а доли слоёв вершинного канала $V = (1, 4, 7)$ в $N_\varphi = 13$ и третьей координационной сфере $N_{\mathrm{shell}}(3) = 92$ фиксируют углы нейтринного смешивания PMNS:

    $$
    \sin^2\theta_{12}^{\mathrm{PMNS}} = \frac{4}{13}, \qquad \sin^2\theta_{23}^{\mathrm{PMNS}} = \frac{7}{13}, \qquad \sin^2\theta_{13}^{\mathrm{PMNS}} = \frac{1 + 1}{92} = \frac{1}{46}.
    $$

---

← [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md) | [Окно ветвления сплайсинга интронов 12..42](splicing-branch-window-12-42.md) →

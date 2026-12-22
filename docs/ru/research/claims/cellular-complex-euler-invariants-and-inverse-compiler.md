# Эйлеровы инварианты трёх клеточных комплексов {2, 0, 41} и аналитический правый обратный компилятор

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `100/187` · **Язык:** `ru-RU`

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Трёхсферный шар кубооктаэдра B_3(3) = 147 и диофантово несовпадение с оболочками 10k^2 + 2](cuboctahedron-ball-147-and-shell-parity-mismatch.md)

Для безветвевого оператора клеточных комплексов `ontogenyGenesisInEnvOp(3, m_genome, sigma_axis, sigma_Ig, m_env, Phi_env, R)` с эйлеровой характеристикой $\chi_{2\mathrm{D}}(V, E, F_{2\mathrm{D}}, N_{K_4}) = V - E + F_{2\mathrm{D}}$ при $d = 3$ ([03](03-catalan-equation.md)) выполняются точные соотношения:

1.  **Покоящееся состояние при закрытых затворах:** при $m_{\mathrm{genome}} \ne m_{\mathrm{env}}$ либо $|\Phi_{\mathrm{env}}| < \Delta\varphi_{\mathrm{disc}}(3) = 41$ ([11c](11c-a8-heisenberg-deadband-41.md)) оператор возвращает $(1, 0, 0, 0)$.

2.  **Три инварианта $\chi_{2\mathrm{D}} \in \{2, 0, 41\}$ при открытых затворах ($m_{\mathrm{genome}} = m_{\mathrm{env}}$, $|\Phi_{\mathrm{env}}| \ge 41$):**
    
    - $(\sigma_{\mathrm{axis}}, \sigma_{\mathrm{Ig}}) = (0, 0)$: оболочечный комплекс $(V, E, F_{2\mathrm{D}}, N_{K_4}) = (12, 24, 14, 0)$ с $\chi_{2\mathrm{D}} = 2 = (c_0/c)^2$;
    - $(\sigma_{\mathrm{axis}}, \sigma_{\mathrm{Ig}}) = (1, 0)$: трубчатый комплекс $(6R,\; 16R - 10,\; 10(R - 1),\; 0)$ с $\chi_{2\mathrm{D}} \equiv 0$ тождественно для любого $R \in \mathbb{Z}$;
    - $(\sigma_{\mathrm{axis}}, \sigma_{\mathrm{Ig}}) = (1, 1)$: $6$-слойный комплекс $(42, 147, 146, 30)$ с $V = S_2(3) = 42$ ([07b](07b-cuboctahedron-spheres-and-surface.md)), $E = B_3(3) = 147$ ([шар $147$](cuboctahedron-ball-147-and-shell-parity-mismatch.md)) и
    
    $$
    \chi_{2\mathrm{D}} = 42 - 147 + 146 = 41 = 147 - 42 - 64 = \Delta\varphi_{\mathrm{disc}}(3).
    $$

3.  **Точная правая обратимость компилятора:** индикаторные отображения $\sigma_{\mathrm{axis}} = 1 - \delta(\chi_{\mathrm{target}}, 2)$, $\sigma_{\mathrm{Ig}} = \delta(\chi_{\mathrm{target}}, 41)$ в `compilePhenotypeInEnvOp` восстанавливают $\chi_{2\mathrm{D}} = \chi_{\mathrm{target}}$ для всех $\chi_{\mathrm{target}} \in \{2, 0, 41\}$, всех окон $m_{\mathrm{env}} \in \{-1, 0, +1\}$ и всех $R \in \mathbb{Z}$.

## Доказательство (`Machine`): [Формальная верификация обратного компилятора фенотипа во всех трёх окнах среды в Lean 4](../proofs/inverse-phenotype-to-genome-compiler-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `inverse_phenotype_to_genome_compiler_operator`

## Доказательство (`Machine`): [Формальная верификация оператора онтогенеза, кортикальной колонки и обратного компилятора в Lean 4](../proofs/morphogenesis-topologies-and-cortical-column-41-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `closed_form_organism_genesis_in_environment_operator`

## Доказательство (`Text`): [Вывод эйлеровых инвариантов клеточных комплексов {2, 0, 41} и правой инверсии компилятора](../proofs/morphogenesis-topologies-and-cortical-column-41-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  После удаления центрального узла $13$-узлового кластера остаётся оболочка $O_2(3)$ с $V = 12$, $E = 24$, $F_{2\mathrm{D}} = 8 + 6 = 14$, откуда $\chi_{2\mathrm{D}} = 12 - 24 + 14 = 2$.
2.  Для трубки из $R$ гексагональных колец имеем $V = 6R$, $E = 6R + 10(R - 1) = 16R - 10$ и $F_{2\mathrm{D}} = 10(R - 1)$, откуда $\chi_{2\mathrm{D}} = 6R - (16R - 10) + 10R - 10 \equiv 0$ для любого $R \in \mathbb{Z}$.
3.  В $6$-слойном комплексе из $7$-узловых слоёв $V = 6 \cdot 7 = 42 = S_2(3)$; каждый из $6$ слоёв несёт $12$ внутрислойных связей ($72$), а каждый из $5$ межслойных переходов — $d \cdot d_{\mathrm{out}}(E) = 3 \cdot 5 = 15$ связей ($75$), итого $E = 72 + 75 = 147 = B_3(3)$ ([шар $147$](../claims/cuboctahedron-ball-147-and-shell-parity-mismatch.md)). Число $2\mathrm{D}$-граней равно $6 \cdot 6 + 22 \cdot 5 = 36 + 110 = 146$, откуда $\chi_{2\mathrm{D}} = 42 - 147 + 146 = 41 = 147 - 42 - 64$ ([порог Гейзенберга](../claims/11c-a8-heisenberg-deadband-41.md)).
4.  Индикаторные формулы $\sigma_{\mathrm{axis}} = 1 - \delta(\chi_{\mathrm{target}}, 2)$ и $\sigma_{\mathrm{Ig}} = \delta(\chi_{\mathrm{target}}, 41)$ взаимно однозначно отображают $\{2, 0, 41\}$ на $\{(0,0), (1,0), (1,1)\}$ (`OntogenyMutagenesis.lean`).

## Следствия

- [Трёхрежимный пороговый оператор инволюций на Z_4, синонимический буфер 15/16 и противофазное гашение нечётного тока](z4-threshold-mutation-regimes-and-counterphase-current-cancellation.md)
- [Топологические фазы морфогенеза, шестислойная кортикальная колонка (42, 147, 41) и обратный компилятор фенотипа](../next-steps/morphogenesis-topologies-and-cortical-column-41.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

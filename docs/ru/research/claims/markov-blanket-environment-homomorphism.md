# Аддитивный гомоморфизм многокомпонентной внешней среды и достаточность одеяла Маркова

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `biology` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `165/187` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [`Q3001792`](https://www.wikidata.org/wiki/Q3001792)

## Предпосылки

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Билинейные операторы многочастичного окружения](multibody-holonomy-bilinear-operators.md)
- [Открытие каталитических ворот в инкапсулированном 3D-автомате](encapsulated-3d-catalytic-gate.md)

Для любой внутренней подсистемы $\mathcal{E}_{\mathrm{sys}}$ с центральным весом $\mu_x$ и произвольных многокомпонентных внешних сред $\mathcal{E}_1, \mathcal{E}_2$ на каналах $O_2(3)$ ([билинейные операторы голономии](multibody-holonomy-bilinear-operators.md)):

1.  **Аддитивный гомоморфизм и достаточность одеяла Маркова:** граничная тройка $(\Sigma_\mu, \mathcal{Z}_{\mathrm{real}}, \mathcal{Z}_{\mathrm{imag}})$ аддитивна при конкатенации списков потоков среды:

$$
\bigl(\Sigma_\mu, \mathcal{Z}_{\mathrm{real}}, \mathcal{Z}_{\mathrm{imag}}\bigr)(\mathcal{E}_1 \mathbin{++} \mathcal{E}_2) = \bigl(\Sigma_\mu, \mathcal{Z}_{\mathrm{real}}, \mathcal{Z}_{\mathrm{imag}}\bigr)(\mathcal{E}_1) + \bigl(\Sigma_\mu, \mathcal{Z}_{\mathrm{real}}, \mathcal{Z}_{\mathrm{imag}}\bigr)(\mathcal{E}_2),
$$

и любые две сколь угодно сложные внешние среды с совпадающей граничной тройкой порождают тождественно равные импеданс $D_{\mathrm{open}}$ и импульс эволюции затвора $\Phi_{\mathrm{open}}$.

2.  **Сквозное управление средой при фиксированной подсистеме:** открытие порога среды $|\Phi_{\mathrm{env}}| \ge 41$ ([11c](11c-a8-heisenberg-deadband-41.md)) переводит квадрат коррелятора CHSH из квантового потолка Цирельсона $|\triangle(3)| = 8$ в классический предел Белла $d_{\mathrm{in}}(\square) = 4$, ненулевой вакуумный фон $\mu_{\mathrm{env}} = \mu_{\mathrm{vac}} = 1$ формирует гравитационный ореол голономии, а замена растворителя на когерентный каталитический карман на $|O_2(3)| - 1 = 11$ каналах открывает реакционный затвор за седло $|\Phi_{\mathrm{open}}| > Q_\square = 128$ ([3D-затвор катализа](encapsulated-3d-catalytic-gate.md)).

## Доказательство (`Machine`): [Формальная верификация гомоморфизма одеяла Маркова внешней среды в Lean 4](../proofs/markov-blanket-environment-homomorphism-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `multi_component_environment_homomorphism_and_markov_blanket`

## Доказательство (`Text`): [Вывод гомоморфизма граничной тройки и достаточности одеяла Маркова](../proofs/markov-blanket-environment-homomorphism-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Суммы $\sum \mu_e$, $\sum \mu_e C(\Delta\varphi_e)$ и $\sum \mu_e S(\Delta\varphi_e)$ индукцией по длине списка распадаются в сумму по $\mathcal{E}_1$ и $\mathcal{E}_2$, а умножение на $\mu_x$ сохраняет аддитивность по дистрибутивности в $\mathbb{Z}$.
2.  Поскольку $D_{\mathrm{open}}$ и $\Phi_{\mathrm{open}}$ зависят от внешней среды $\mathcal{E}_{\mathrm{env}}$ исключительно через суммы $\Sigma_\mu(\mathcal{E}_{\mathrm{sys}}) + \Sigma_\mu(\mathcal{E}_{\mathrm{env}})$, $\mathcal{Z}_{\mathrm{real}}(\mathcal{E}_{\mathrm{sys}}) + \mathcal{Z}_{\mathrm{real}}(\mathcal{E}_{\mathrm{env}})$ и $\mathcal{Z}_{\mathrm{imag}}(\mathcal{E}_{\mathrm{sys}}) + \mathcal{Z}_{\mathrm{imag}}(\mathcal{E}_{\mathrm{env}})$, равенство граничных троек двух сред влечёт побитовое совпадение $D_{\mathrm{open}}$ и $\Phi_{\mathrm{open}}$ (`Теорема 7.4(2)` и `OntogenyMutagenesis.lean`).

## Доказательство (`Machine`): [Формальная верификация сквозного управления внешней средой (CHSH, ореол, катализ) в Lean 4](../proofs/universal-environment-coupling-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `universal_environment_coupling_across_quantum_chemistry_cosmology`

## Следствия

- [Трёхрежимный пороговый оператор инволюций на Z_4, синонимический буфер 15/16 и противофазное гашение нечётного тока](z4-threshold-mutation-regimes-and-counterphase-current-cancellation.md)
- [Природная механотрансдукция на одеяле Маркова и сопряжение континуальной биомеханики тела (T) с дискретным коннектомом (M)](../next-steps/mechanotransduction-markov-blanket-and-body-connectome-bridge.md)
- [Три режима насыщения мутагенеза, эпигенетический сдвиг CpG и противофазная терапия Bio-CAD](../next-steps/saturation-mutagenesis-and-counterphase-bio-cad.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

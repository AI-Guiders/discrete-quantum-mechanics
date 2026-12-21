# Трёхрежимный пороговый оператор инволюций на Z_4, синонимический буфер 15/16 и противофазное гашение нечётного тока

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `172/172` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Синонимичность 14/16 стеблей и сохранение октетов Румера](z4-rumer-synonymy-14-of-16.md)
- [Аддитивный гомоморфизм многокомпонентной внешней среды и достаточность одеяла Маркова](markov-blanket-environment-homomorphism.md)
- [Эйлеровы инварианты трёх клеточных комплексов {2, 0, 41} и аналитический правый обратный компилятор](cellular-complex-euler-invariants-and-inverse-compiler.md)

1.  **Три пороговых режима инволюций на $\mathbb{Z}_4$:** безветвевой оператор `envDrivenBaseMutationOp(3, b, Phi_env)` с порогами $\Delta\varphi_{\mathrm{disc}}(3) = 41$ ([11c](11c-a8-heisenberg-deadband-41.md)) и $Q_\square(3) = 128$ делит все значения $\Phi_{\mathrm{env}} \in \mathbb{Z}$ на три точные инволюции на $b \in \mathbb{Z}_4$:
    
    - $|\Phi_{\mathrm{env}}| < 41$: $b \mapsto b$ (неподвижная точка для всех $b \in \mathbb{Z}_4$);
    - $41 \le |\Phi_{\mathrm{env}}| < 128$: $b \mapsto b \oplus 1$ (инволюция младшего бита, при которой сдвиг первого основания стебля $s \mapsto s \oplus 4$ переводит $7 \leftrightarrow 3$, а число буферизованных по третьей позиции триплетов равно $d_{\mathrm{out}}(E)\,|O_2(3)| = 5 \cdot 12 = 60$ из $64$, т.е. $15/16$, [синонимичность Румера](z4-rumer-synonymy-14-of-16.md));
    - $|\Phi_{\mathrm{env}}| \ge 128$: $b \mapsto b \oplus 2 = \mathrm{comp}(b)$ (инволюция старшего бита).

2.  **Противофазное обнуление нечётного тока на одеяле Маркова:** конкатенация списка потоков среды $\mathcal{E}$ с противофазным списком `therapeuticCounterEnvOp` (`(mu_e, dphi_e) ↦ (mu_e, -dphi_e)`) по аддитивному гомоморфизму ([одеяло Маркова](markov-blanket-environment-homomorphism.md)) тождественно обращает в нуль суммарный нечётный ток $\mathcal{Z}_{\mathrm{imag}}(\mathcal{E} \mathbin{++} \mathcal{E}_{\mathrm{counter}}) = 0$ и затвор `openMultiEnvGateOp = 0`.

## Доказательство (`Machine`): [Формальная верификация противофазной терапии Bio-CAD и эпигенетического сброса CpG в Lean 4](../proofs/applied-bio-cad-therapeutic-redifferentiation-lean4.md)

*Lean 4:* [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean) · `applied_bio_cad_therapeutic_redifferentiation_and_epigenetic_reset_operator`

## Доказательство (`Machine`): [Формальная верификация трёх режимов мутагенеза и буфера 15/16 в Lean 4](../proofs/saturation-mutagenesis-and-counterphase-bio-cad-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `predictive_mutagenesis_and_epigenetic_saturation_operator`

## Доказательство (`Text`): [Вывод трёх режимов пороговой инволюции на Z_4, буфера 60/64 и противофазного обнуления тока](../proofs/saturation-mutagenesis-and-counterphase-bio-cad-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Индикаторы $\gamma_{\mathrm{Ti}} = [|\Phi_{\mathrm{env}}| \ge 41]$ и $\gamma_{\mathrm{Tv}} = [|\Phi_{\mathrm{env}}| \ge 128]$ задают побитовую маску $\gamma_{\mathrm{Ti}}(1 - \gamma_{\mathrm{Tv}}) + 2\gamma_{\mathrm{Tv}} \in \{0, 1, 2\}$, поэтому $b \mapsto b \oplus \mathrm{mask}$ является точной инволюцией в каждом из трёх интервалов насыщения. Для стебля `CpG` ($s = 8 - 1 = 7$) дезаминирование первого основания $s \mapsto s \oplus 4$ переводит $7 \leftrightarrow 3$ (`TpG`), а число буферизованных к транзициям третьей позиции кодонов равно $5 \cdot 12 = 60$ из $64$ ($15/16$).
2.  Из нечётности $S(-\Delta\varphi) = -S(\Delta\varphi)$ на главном интервале следует $\mathcal{Z}_{\mathrm{imag}}(\mathcal{E}_{\mathrm{stress}} \mathbin{++} \mathcal{E}_{\mathrm{counter}}) = 0$, что закрывает патологический затвор $\Phi_{\mathrm{open}} = 0$ и переводит окружающие здоровые клетки в режим $|\Phi_{\mathrm{env}}| = 0 < 41$ с нулевым числом мутаций (`Теорема 7.4(2)`, `OntogenyMutagenesis.lean` и `SuperconductorBioCad.lean`).

## Следствия

- [Три режима насыщения мутагенеза, эпигенетический сдвиг CpG и противофазная терапия Bio-CAD](../next-steps/saturation-mutagenesis-and-counterphase-bio-cad.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

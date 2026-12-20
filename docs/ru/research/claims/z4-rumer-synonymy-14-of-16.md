# Синонимичность 14/16 стеблей и сохранение октетов Румера

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `166/171` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [генетический код (`Q180618`)](https://www.wikidata.org/wiki/Q180618)

## Предпосылки

- [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](../definitions/z4-base-register-and-rumer-octets.md)
- [Биомолекулярные операторы инволюции Румера на Z_4 / Z_16 и укладки в пазы K_4](../operators/rumer-z4-k4-folding-operators.md)

## Утверждение

В каноническом генетическом коде (NCBI-1) синонимичность транзиции 3-й позиции $b_3 \mapsto b_3 \oplus 1$ равна $14/16$ стеблей ($60/64$ кодонов), а биекция порога $\Delta\varphi_{\mathrm{disc}} = 41$ на решётке $4 \times 16$ строго сохраняет октеты Румера ($12/16$).

## Доказательство (`Text`): [Текстовое доказательство синонимичности 14/16 и сохранения октетов Румера](../proofs/z4-rumer-synonymy-14-of-16-text.md)

*Источник:* [`book/sources/chapters/06-stage6-biology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-stage6-biology.tex)

1.  В [определении регистра оснований и октетов Румера](../definitions/z4-base-register-and-rumer-octets.md) $8$ стеблей Октета I полностью вырождены по 3-й букве.
2.  В Октете II пурин/пиримидиновый сдвиг $b_3 \mapsto b_3 \oplus 1$ сохраняет смысл для $6$ из $8$ стеблей (исключения — `AU*` и `UG*`), что в сумме даёт $14/16$ стеблей ($60/64$ кодонов).
3.  Под действием шага $41$ на циклической таблице $4 \times 16$ инволюция $R(s) = s \oplus 15$ сохраняет октетную принадлежность на $12/16$ стеблей, задавая наблюдаемую асимметрию расщепления 3-й позиции исключительно внутри Октета II.

## Следствия

- [Префиксные перестройки Крафта–Макмиллана для переменного шага чтения кодона (2, 3, 4, 5) на Z_4^* и критерий Октета I Румера](kraft-mcmillan-variable-step-codon-surgery.md)
- [Трёхрежимный пороговый оператор инволюций на Z_4, синонимический буфер 15/16 и противофазное гашение нечётного тока](z4-threshold-mutation-regimes-and-counterphase-current-cancellation.md)
- [Сверка DQM с Catalog I (Claude Conjectures: генетические коды и сплайсинг)](../next-steps/claude-conjectures-catalog1.md)
- [Динамика сдвига шага чтения кодона (2, 4, 5 оснований) на автомате](../next-steps/dynamic-codon-step-length.md)
- [Три режима насыщения мутагенеза, эпигенетический сдвиг CpG и противофазная терапия Bio-CAD](../next-steps/saturation-mutagenesis-and-counterphase-bio-cad.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

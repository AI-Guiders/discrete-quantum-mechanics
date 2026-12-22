# Теорема A16: стационарность фермионного запрета Паули

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `25/181` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [Принцип Паули (`Q131594`)](https://www.wikidata.org/wiki/Q131594) · [nLab](<https://ncatlab.org/nlab/show/Pauli exclusion principle>) · [БРЭ](https://old.bigenc.ru/text/printsip-pauli-c24b81)

## Предпосылки

- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

## Утверждение

Фермионный предикат запрета Паули стационарен вдоль траекторий эволюции и вносит постоянный сдвиг полуоборота $\Phi_{\mathrm{Pauli}} = 256$ тиков ($A_{16}$).

## Доказательство (`Machine`): [Машинное доказательство A16 (PolarVerletParabola.lean)](../proofs/11e-a16-pauli-exclusion-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean) · `pauli_predicate_time_invariant`

## Доказательство (`Text`): [Текстовое доказательство стационарности запрета Паули A16](../proofs/11e-a16-pauli-exclusion-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Стационарность предиката Паули:** на $9$-битном фазовом кольце $\mathbb{Z}_{512}$ действие одного такта эволюции в полярном регистре сохраняет обе амплитуды $\mu_0' = \mu_0$, $\mu_1' = \mu_1$ ([09b](../claims/09b-a3-unitarity.md)) и сдвигает обе спинорные фазы на одинаковую величину, сохраняя разность $\varphi_1' - \varphi_0' \equiv \varphi_1 - \varphi_0 \pmod{512}$ ([09c](../claims/09c-a4-spinor-coherence.md)). Следовательно, оба условия предиката Паули — порог плотности компонент $\mu_0^2 > 2048,\ \mu_1^2 > 2048$ и когерентность фаз $|\mathrm{wrap}_{512}(\varphi_1 - \varphi_0)| < 41$ — инвариантны во времени.

2.  **Антисимметрия при полупериоде $\Phi_{\mathrm{Pauli}} = 256$:** добавление половины периода кольца $\Phi_{\mathrm{Pauli}} = 256$ тиков к фазе $\varphi$ меняет знак обеих проекций квадратной грани ([04c](../claims/04c-square-face-l1-identity.md)). В самом деле, для $a = \mathrm{wrap}_{512}(\varphi) \in (-256, 256]$:
    
    - при $a > 0$ имеем $\mathrm{wrap}_{512}(a + 256) = a - 256 \in (-256, 0]$, откуда $C(a + 256) = 128 - (256 - a) = -(128 - a) = -C(a)$;
    - при $a \le 0$ имеем $\mathrm{wrap}_{512}(a + 256) = a + 256 \in (0, 256]$, откуда $C(a + 256) = 128 - (a + 256) = -(128 + a) = -C(a)$.
        Поскольку $S(\varphi) = C(\varphi - 128)$, аналогично выполняется $S(\varphi + 256) = -S(\varphi)$, что воспроизводит фермионную смену знака $e^{i\pi} = -1$, а повторный сдвиг возвращает исходное состояние ($256 + 256 \equiv 0 \pmod{512}$).

## Следствия

- [Астрофизические биосигнатуры трёх окон и реперные частоты SETI](chem-biosignatures-seti.md)
- [Энергия Ферми и давление вырождения в длинноволновом пределе сорта T](fermi-energy-and-degeneracy-pressure.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

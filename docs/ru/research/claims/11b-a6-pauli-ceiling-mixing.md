# Теорема A6: полупериод насыщения 256 и фазовое перемешивание

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `22/202` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)

## Утверждение

На кольце $\mathbb{Z}_{512}$ направленный фазовый сдвиг ограничен полупериодом $\Phi_{\mathrm{Pauli}}(3) = 256$, выше которого наступает фазовое перемешивание при сохранении обратимости ($A_6$).

## Доказательство (`Machine`): [Машинное доказательство A6 в Lean 4 (WorldTrajectory.lean)](../proofs/11b-a6-pauli-ceiling-mixing-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean) · `a6_gate_pauli_ceiling_256`

## Доказательство (`Text`): [Текстовое доказательство полупериода Паули A6 (256 тиков)](../proofs/11b-a6-pauli-ceiling-mixing-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Главный симметричный интервал группы $\mathbb{Z}/512\mathbb{Z}$:** для $9$-битного регистра ($N_{\mathrm{ring}} = 2^9 = 512$, [04a](../claims/04a-z512-phase-ring.md)) старший бит нечётности знака имеет вес $2^8 = 256 = N_{\mathrm{ring}} / 2$.

2.  **Потолок направленного сдвига:** каждый элемент группы однозначно представляется представителем со знаком в главном интервале $(-256, +256]$, поэтому максимальный модуль кратчайшего направленного сдвига равен:
    $$|\Phi| \le \Phi_{\mathrm{Pauli}}(3) = \frac{N_{\mathrm{ring}}}{2} = 256.$$

3.  **Обратимое перемешивание:** сдвиг на величину $\Phi_{\mathrm{Pauli}} = 256$ является инволюцией ($a \mapsto a + 256 \pmod{512}$, дважды применимая даёт тождество). В связке с симплектическим шагом Верле ([10](../claims/10-symplectic-verlet-a13.md)) надпороговые вклады закручивают фазу по всему кольцу $\mathbb{Z}_{512}$ без потери информации, порождая обратимое фазовое перемешивание.

## Следствия

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Второе и третье начала термодинамики при обратимой микродинамике](21e-second-and-third-laws-of-thermodynamics.md)
- [Синглетная корреляция Белла–Вернама на кольце Z/512Z](bell-vernam-singlet-correlation.md)
- [Куперовский 2e-ротатор на фазовом кольце Z/512Z](cooper-pair-2e-rotator.md)
- [Ограниченный спектр оператора энергии в 6 квадратах](energy-operator-spectrum-0-to-6-squares.md)
- [Конечность суммы по путям Фейнмана на решётке без УФ-расходимостей](feynman-path-sum-finiteness-2048.md)
- [Канальный потолок времени удержания возбуждений на Этаже 1](floor1-excitation-channel-lifetime-ceiling.md)
- [Тепловая смерть M-слоя невозможна](heat-death-impossible-m-layer.md)
- [Двухэпоховое прохождение затравки IV(3) = 263 через полупериодное горлышко Паули t = 256 (CE-C-04)](iv263-two-epoch-pauli-bottleneck.md)
- [Несингулярное паулиевское ядро чёрной дыры и фактор сжатия 833](nonsingular-pauli-black-hole-core.md)
- [Предел разрушения Паули и скачок дислокации Бюргерса](pauli-fracture-ceiling-and-burgers-jump.md)
- [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](post-completeness-and-3sat-channel-branching.md)
- [Ряд сферического сжатия Гаусса–Грина, межсферная ёмкость ГЦК и стенка отскока Паули](shell-compression-gauss-flux-and-pauli-rebound.md)
- [Инвариант относительной спинорной фазы Δφ = φ₁ − φ₀ и заморозка срабатываний Паули](spinor-relative-phase-invariant.md)
- [Полупорог плотности Паули P_Pauli(3) = 2048](../definitions/pauli-density-threshold.md)
- [Дискретный аналог критерия Лоусона из одного такта g (счёт 81/512 в M и переход к T)](../next-steps/discrete-lawson-criterion-on-m-from-g.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)
- [Пороговый затвор Гейзенберга–Паули Phi_gate и оператор энергии n_E](../operators/heisenberg-pauli-gate-and-energy-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка

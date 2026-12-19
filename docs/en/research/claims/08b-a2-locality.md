# 08b. Теорема A2: локальность и центральная симметрия O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)

## Утверждение

Оператор шага эволюции полностью локален на $13$-узловом ядре $B_1(3) = \{0\} \cup O_2(3)$ и инвариантен относительно центральной инверсии $-O_2(3) = O_2(3)$ ($A_2$).

## Доказательство (`MachineProof`): [Машинное доказательство центральной симметрии O_2(3) в Lean 4 (Spec.lean)](../proofs/08b-a2-locality-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

В `lean/MtCarrier/Spec.lean` теорема `fcc_cuboctahedron_centrosymmetric_and_planar_incidence` формально доказывает центральную инвариантность `-O_2(3) = O_2(3)` (разбиение на $6$ коллинеарных пар $\pm e$) и инцидентность рёбер граням кубооктаэдра.

## Доказательство (`TextProof`): [Текстовое доказательство локальности и центральной симметрии A2](../proofs/08b-a2-locality-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. В силу [08a](../claims/08a-a1-causality.md) состояние ячейки на шаге $t+1$ определяется исключительно состоянием самой ячейки и её $12$ соседей в $O_2(3)$ на шаге $t$ ($N_\phi(3) = 13$ узлов).
2. Требование центральной симметрии $-O_2(3) = O_2(3)$ (обратимость по направлению и антисимметричное расщепление связности) отсекает нецентрально-симметричный антикубооктаэдр (ГПУ) и фиксирует единый паспорт констант модели без свободных параметров.

## Следствия (где используется)

- [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md)
- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [2026-12-19: Развилка ГЦК (кубооктаэдр) против ГПУ (антикубооктаэдр)](../diary/2026-12-19-03-fcc-vs-hcp-anticuboctahedron.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md) | [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md) →

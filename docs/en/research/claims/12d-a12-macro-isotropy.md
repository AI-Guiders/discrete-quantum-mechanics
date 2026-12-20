# 12d. Теорема A12: макроизотропия дискретного лапласиана

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](07-cuboctahedron-laplacian-isotropy.md)
- [12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](12c-a9-discrete-cauchy-riemann.md)

## Утверждение

Дискретный лапласиан $\Delta_{O_2}$ на координационной оболочке $O_2(3)$ изотропен в макропределе и свободен от кубической анизотропии ($A_{12}$).

## Доказательство (`Machine`): [Машинное доказательство A12 (ContinuumPhysics.lean)](../proofs/12d-a12-macro-isotropy-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `cuboctahedron_second_moment_isotropy_tensor`

Формальная верификация изотропии тензора второго момента кубооктаэдра $O_2(d)$ по `CatalanLaw`.

## Доказательство (`Text`): [Текстовое доказательство макроизотропии дискретного лапласиана A12](../proofs/12d-a12-macro-isotropy-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. По [07](../claims/07-cuboctahedron-laplacian-isotropy.md) тензор второго момента оболочки $O_2(3)$ пропорционален единичной матрице $I_3$, а смешанный четвёртый момент обеспечивает согласованное сцепление осей.
2. Следовательно, разностный оператор $\Delta_{O_2}$ точен на всех квадратичных формах без выделенных координатных направлений.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12c. Теорема A9: дискретные условия Коши–Римана и пифагоров ротатор](12c-a9-discrete-cauchy-riemann.md) | [12e. Дискретный закон Фарадея на гранях решётки](12e-discrete-faraday-law.md) →

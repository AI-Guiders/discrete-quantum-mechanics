# Постоянная тонкой структуры α_fs (сорт M)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сущность:** [Постоянная тонкой структуры α_fs](../entities/fine-structure-constant.md)
    - **Парный сорт (T):** [Постоянная тонкой структуры α_fs (сорт T)](fine-structure-constant-t.md)
    - **Lean 4:** [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)
    - **Источник в монографии:** [`book/sources/chapters/07-alpha.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/07-alpha.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](cuboctahedron-o2-3.md)
- [Вихрь (сорт M)](vortex-m.md)
- [04a. Следствие: мощность фазового кольца N_ring = 512 (Z_512)](../claims/04a-z512-phase-ring.md)

**Постоянная тонкой структуры в сорте $\mathcal{M}$** — безразмерная доля первичного кванта силы $F_{\mathrm{prim}} = \mathcal{A}_0 / (\Delta x\,\Delta t)$, передаваемая между двумя единичными топологическими [вихрями](vortex-m.md) ($n_1 = n_2 = 1$) через однотактовый кубооктаэдр $O_2(3)$ и восьмибитную иерархию фазового регистра $\mathbb{Z}_{512}$.

Величина $\alpha_{\mathrm{fs}} \in \mathbb{Q}(\sqrt{2})$ определяется исключительно геометрическими и комбинаторными инвариантами решётки $O_2(3) \times \mathbb{Z}_{512}$ ($\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$, $z = 12$, $\mathrm{mod\_bits} = 9$) без привлечения размерных эталонов СИ.

## Следствия (где используется)

- [15a. Теорема M_hat = 97: полное число каналов кулоновской силы](../claims/15a-coulomb-force-channels-m97.md)
- [15b. Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](../claims/15b-fine-structure-alpha-q-sqrt2.md)
- [Постоянная тонкой структуры α_fs (сорт T)](fine-structure-constant-t.md)
- [2026-12-19: Почему отбросили полиномы от pi и вычет 1/(4pi) для α_fs](../diary/2026-12-19-05-alpha-rejecting-pi-polynomials.md)

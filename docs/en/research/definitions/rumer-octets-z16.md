# Октеты Румера на Z_16

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `genetics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/06-stage6-biology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-stage6-biology.tex)

## Prerequisites

- [Двухбитный регистр основания на Z_4](z4-base-register-and-rumer-octets.md)

На $4$-битном пространстве динуклеотидных стеблей $s = (b_1 \ll 2) \mid b_2 \in \mathbb{Z}_{16}$ (построенном из [двухбитного регистра основания $\mathbb{Z}_4$](z4-base-register-and-rumer-octets.md)) **инволюция Румера** $\mathcal{R}(s) = s \oplus 15 = 15 - s$ биективно разбивает $16$ стеблей на два октета:

- **Октет I ($8$ четырёхкратно вырожденных стеблей):** `UC*` ($1$), `CU*` ($4$), `CC*` ($5$), `CG*` ($7$), `AC*` ($9$), `GU*` ($12$), `GC*` ($13$), `GG*` ($15$);
- **Октет II ($8$ расщеплённых по 3-й позиции стеблей):** `UU*` ($0 \leftrightarrow 15$ `GG*`), `UA*` ($2 \leftrightarrow 13$ `GC*`), `UG*` ($3 \leftrightarrow 12$ `GU*`), `CA*` ($6 \leftrightarrow 9$ `AC*`), `AU*` ($8 \leftrightarrow 7$ `CG*`), `AA*` ($10 \leftrightarrow 5$ `CC*`), `AG*` ($11 \leftrightarrow 4$ `CU*`), `GA*` ($14 \leftrightarrow 1$ `UC*`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

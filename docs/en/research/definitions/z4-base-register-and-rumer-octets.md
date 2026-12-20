# Двухбитный регистр основания и октеты Румера на Z_4 / Z_16

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `genetics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/06-stage6-biology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-stage6-biology.tex)
    - **Wikidata / References:** [генетический код (`Q180618`)](https://www.wikidata.org/wiki/Q180618)

## Prerequisites

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)

1.  Нуклеотидное основание ДНК/РНК задаётся парой битов в $\mathbb{Z}_4$ — старшим битом числа колец $b_{\mathrm{ring}} \in \{0, 1\}$ ($0$ — пиримидин, $1$ — пурин) и младшим битом трёхдорожечной водородной вилки $b_{\mathrm{keto}} \in \{0, 1\}$ ($0$ — две связи, $1$ — три связи):

$$
b = 2\,b_{\mathrm{ring}} + b_{\mathrm{keto}} \in \mathbb{Z}_4, \qquad
\operatorname{Ti}(b) = b \oplus 1, \qquad
\operatorname{comp}(b) = b \oplus 2, \qquad
\mathcal{R}(b) = b \oplus 3.
$$

2.  При каноническом кодировании $U = 0\,(00)$, $C = 1\,(01)$, $A = 2\,(10)$, $G = 3\,(11)$ транзиция $\oplus 1$ действует внутри колец ($U \leftrightarrow C$, $A \leftrightarrow G$), комплементарность Уотсона–Крика $\oplus 2$ соединяет пары ($U \leftrightarrow A$, $C \leftrightarrow G$), а инволюция Румера $\mathcal{R}(s) = s \oplus 15 = 15 - s$ биективно отображает $16$ динуклеотидных стеблей $s = (b_1 \ll 2) \mid b_2 \in \mathbb{Z}_{16}$ между двумя октетами:
    
    - **Октет I ($8$ четырёхкратно вырожденных стеблей):** `UC*` ($1$), `CU*` ($4$), `CC*` ($5$), `CG*` ($7$), `AC*` ($9$), `GU*` ($12$), `GC*` ($13$), `GG*` ($15$);
    - **Октет II ($8$ расщеплённых по 3-й позиции стеблей):** `UU*` ($0 \leftrightarrow 15$ `GG*`), `UA*` ($2 \leftrightarrow 13$ `GC*`), `UG*` ($3 \leftrightarrow 12$ `GU*`), `CA*` ($6 \leftrightarrow 9$ `AC*`), `AU*` ($8 \leftrightarrow 7$ `CG*`), `AA*` ($10 \leftrightarrow 5$ `CC*`), `AG*` ($11 \leftrightarrow 4$ `CU*`), `GA*` ($14 \leftrightarrow 1$ `UC*`).

## Dependents

- [Водородно-стекинговый порог устойчивости динуклеотидного стебля и линейное разделение октетов Румера](../claims/codon-stem-hbond-stability-and-rumer-threshold.md)
- [Префиксные перестройки Крафта–Макмиллана для переменного шага чтения кодона (2, 3, 4, 5) на Z_4^* и критерий Октета I Румера](../claims/kraft-mcmillan-variable-step-codon-surgery.md)
- [Операторное замыкание 21 смыслового класса кода Румера на второй сфере S_2(3) = 42](../claims/rumer-21-classes-second-shell-catalan-equivalence.md)
- [Биективность четырёхслотового оператора чтения-синтеза на Z_4 и защита стыков кодонов от внефазового старта](../claims/z4-groove-barcode-bijection-and-frame-protection.md)
- [Синонимичность 14/16 стеблей и сохранение октетов Румера](../claims/z4-rumer-synonymy-14-of-16.md)
- [Геометрия двойной спирали B-ДНК и обратимость штрихкода большой бороздки](../next-steps/b-dna-helix-geometry-and-major-groove-barcode.md)
- [Биомолекулярные операторы инволюции Румера на Z_4 / Z_16 и укладки в пазы K_4](../operators/rumer-z4-k4-folding-operators.md)
- [Коридор точки ветвления лариатного сплайсинга между сферами S_1(3) = 12 и S_2(3) = 42](../predictions/splicing-branch-window-12-42.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

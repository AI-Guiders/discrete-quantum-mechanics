# Двухбитный регистр основания и октеты Румера на Z_4 / Z_16

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `genetics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/06-stage6-biology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-stage6-biology.tex)
    - **Wikidata / References:** [генетический код (`Q180618`)](https://www.wikidata.org/wiki/Q180618)

## Prerequisites

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)

1.  Нуклеотидное основание ДНК/РНК задаётся парой битов в $\mathbb{Z}_4$ (число колец $b_{\mathrm{ring}}$ и кето/амино-признак $b_{\mathrm{keto}}$):
   
       $$
       b = 2 b_{\mathrm{ring}} + b_{\mathrm{keto}} \in \mathbb{Z}_4, \qquad \mathrm{comp}(b) = b \oplus 2 \pmod 4.
       $$
2.  При кодировании $U=0\,(00),\ C=1\,(01),\ G=2\,(10),\ A=3\,(11)$ $16$ динуклеотидных стеблей $s = (b_1 \ll 2) \mid b_2 \in \mathbb{Z}_{16}$ разбиваются инволюцией Румера $R(s) = s \oplus 15$ на два октета:
   
   -  **Октет I (4-кратно вырожденный):** `AC*`, `UC*`, `CU*`, `GG*`, `GU*`, `GC*`, `CC*`, `CG*`;
   -  **Октет II (расщепляемый по 3-й позиции $b_{\mathrm{keto}}$):** `UG*` ($s=2 \leftrightarrow 13$ `AC*`), `AG*` ($s=14 \leftrightarrow 1$ `UC*`), `GA*` ($s=11 \leftrightarrow 4$ `CU*`), `AU*` ($s=12 \leftrightarrow 3$ `UA*`), `UU*`, `CA*`, `AA*`, `UA*`.

## Dependents

- [Геометрия двойной спирали B-ДНК и обратимость штрихкода большой бороздки](../claims/b-dna-helix-geometry-and-major-groove-barcode.md)
- [Префиксные перестройки Крафта–Макмиллана для переменного шага чтения кодона (2, 3, 4, 5) на Z_4^* и критерий Октета I Румера](../claims/kraft-mcmillan-variable-step-codon-surgery.md)
- [Эквивалентность Каталана для замыкания 21 смыслового класса Румера на второй сфере S_2(3) = 42](../claims/rumer-21-classes-second-shell-catalan-equivalence.md)
- [Синонимичность 14/16 стеблей и сохранение октетов Румера](../claims/z4-rumer-synonymy-14-of-16.md)
- [Биомолекулярные операторы инволюции Румера на Z_4 / Z_16 и укладки в пазы K_4](../operators/rumer-z4-k4-folding-operators.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

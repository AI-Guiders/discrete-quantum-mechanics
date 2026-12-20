---
type: Publication
title: "Многовинтовые каскады, голономия встречных волн Кэли–Вейерштрасса и конструктивные поля R и C"
description: "Матричный моноид многовинтовых каскадов с двухдуговым вронскианом Пиллаи и сохранением двойственного дрейфа, замок деструктивной интерференции Кэли–Вейерштрасса с тройной дихотомией каскада и конструктивное построение полей R и C через дерево Штерна–Броко и теорему Мальцева."
status: stable
tags: [publication, paper, multiscrew-cascade, counterwave-holonomy, stern-brocot, malcev, book5, dqm]
domain: foundations
sort: M
osn_kind: Publication
authors:
  - "Д. А. Каратаев"
venue: "Preprint"
date: "2026"
language: ru-RU
acknowledgments: "Формальная верификация в Lean 4 выполнена в модулях CollatzGearMonoid.lean, CollatzPlanetarySplice.lean, RiemannHolonomy.lean, MinkowskiCounterwaveCascade.lean и ModelTheoreticLimit.lean без неконструктивных аксиом (0 sorryAx, 0 Classical.choice)."
sections:
  - heading: "1. Верхнетреугольный моноид каскадов, двухдуговой вронскиан и двойственный дрейф"
    intro: "Построим гомоморфизм многовинтовых каскадов в кольце M_2(Z), перестановочную вилку дрейфа по коммутатору соседних ступеней, двухдуговой хордовый вронскиан и закон сохранения двойственного дрейфа нечётного ядра."
    include_proofs: true
    nodes:
      - claims/29a-multiscrew-monoid-and-extremal-drift-envelope.md
      - claims/two-arc-pillai-wronskian-and-dual-core-drift-splice.md
  - heading: "2. Голономия встречных волн Кэли–Вейерштрасса и тройная дихотомия каскада"
    intro: "Выведем замок деструктивной интерференции прямой и отражённой волн на Z_4q, бездивергентный 2D-ток вронскиана Коши–Римана, минимум энергии Парсеваля и модельно-теоретическую независимость нулевого сдвига."
    include_proofs: true
    nodes:
      - claims/cayley-weierstrass-counterwave-holonomy-and-parseval-minimum.md
      - claims/29b-counterwave-dichotomy-and-model-independence.md
  - heading: "3. Конструктивные поля R и C через дерево Штерна–Броко и теорема Мальцева"
    intro: "Построим поля R и C и единичную окружность S^1(C) как проективный предел целочисленных интервалов Штерна–Броко и докажем совпадение элементарной теории первого порядка по теореме Мальцева."
    include_proofs: true
    nodes:
      - claims/29c-constructive-reals-stern-brocot-and-malcev.md
    outro: "Таким образом, каскадная матричная алгебра, встречно-волновая голономия и проективный предел непрерывных полей R и C полностью формализованы без аксиомы выбора."
---

В статье завершается конструктивный математический аппарат проективного носителя: от матричных моноидов многовинтовых передач и голономии встречных волн Кэли–Вейерштрасса до построения полей $\mathbb{R}$ и $\mathbb{C}$ через дерево Штерна–Броко и фактор-теорему Мальцева.

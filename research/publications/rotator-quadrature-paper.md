---
type: Publication
title: "Проективное исчисление на Z_4Q: дискретный ротатор, постоянный вронскиан и замкнутые квадратуры"
description: "Пилотная сборка статьи из графа research/ (определение ротатора и теоремы 26a–26e с текстовыми и Lean 4 доказательствами)."
status: stable
tags: [publication, paper, rotator, z4q, book5, dqm]
domain: foundations
sort: M
osn_kind: Publication
authors:
  - "Д. А. Каратаев"
venue: "OSN Preprint (Pilot)"
date: "2026"
language: ru-RU
acknowledgments: "Формальная верификация в Lean 4 выполнена без неконструктивных аксиом (0 sorryAx, 0 Classical.choice)."
sections:
  - heading: "1. Дискретный ротатор на окружности в норме L^1"
    intro: "Определим базовый геометрический объект — кусочно-линейный ротатор на L^1-окружности S_{L^1}(Q) (топологическом квадрате)."
    include_proofs: false
    nodes:
      - definitions/polar-rotator-zq.md
  - heading: "2. Постоянный вронскиан и параметризация Вейерштрасса"
    intro: "На базе ротатора докажем постоянство разностного вронскиана и перейдём в однородные координаты без делителей нуля."
    include_proofs: true
    nodes:
      - claims/26a-constant-wronskian-and-newton-leibniz.md
      - claims/26b-weierstrass-circle-and-division-free-fields.md
  - heading: "3. Анализ без делений и замкнутые квадратуры"
    intro: "Построим высшие разностные производные частного, целочисленную полярную биекцию и выведем интегралы Френеля из квадратичных сумм Гаусса."
    include_proofs: true
    nodes:
      - claims/26c-quotient-derivative-tower.md
      - claims/26d-integer-polar-bijection-and-hyperbolic-inversion.md
      - claims/26f-simpson-cubature-on-o2d.md
      - claims/26e-discrete-fresnel-gauss-sums-and-parseval.md
    outro: "Таким образом, весь цикл квадратур и дифференциального исчисления замкнут в целых числах поверх ротатора Z_4Q."
---

В этой работе из единого графа утверждений и формальных доказательств собирается замкнутое проективное исчисление на циклическом фазовом кольце $\mathbb{Z}_{4Q}$ без иррациональных корней и рядов Тейлора.

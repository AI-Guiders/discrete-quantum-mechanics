---
type: Publication
title: "Проективное исчисление на Z_4Q: дискретный ротатор, постоянный вронскиан и замкнутые квадратуры"
description: "Замкнутое проективное исчисление на циклическом носителе Z/4QZ: постоянный вронскиан, параметризация Вейерштрасса, высшие разностные производные и квадратуры Френеля."
status: stable
tags: [publication, paper, rotator, z4q, book5, dqm]
domain: foundations
sort: M
osn_kind: Publication
authors:
  - "Д. А. Каратаев"
venue: "Preprint"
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
  - heading: "3. Высшие разностные производные и суммы Гаусса–Френеля"
    intro: "Построим высшие разностные производные частного и выведем интегралы Френеля из квадратичных сумм Гаусса."
    include_proofs: true
    nodes:
      - claims/26c-quotient-derivative-tower.md
      - claims/26e-discrete-fresnel-gauss-sums-and-parseval.md
    outro: "Таким образом, весь цикл квадратур и дифференциального исчисления замкнут в целых числах поверх ротатора на Z/4QZ."
  - heading: "4. Дискретное тождество Эйлера и рациональные вилки для числа pi"
    intro: "На той же L^1-окружности четвертьоборот реализует мнимую единицу i, полуоборот даёт дискретное тождество Эйлера, а удвоение многоугольников — строгую цепь рациональных оценок для pi."
    include_proofs: true
    nodes:
      - claims/discrete-euler-identity.md
      - claims/rational-pi-brackets.md
---

В статье строится замкнутое проективное разностное и интегральное исчисление на циклическом фазовом носителе $\mathbb{Z}/4Q\mathbb{Z}$ без иррациональных корней и рядов Тейлора.

---
type: Theory
title: "Метод функционала плотности (DFT Кон–Шэма)"
description: "Континуальная вариационная аппроксимация многоэлектронной задачи с эмпирическим E_xc[rho], замещаемая в DQM замкнутой операторной химией на решетке O_2(3) x Z/512Z."
status: stable
tags: [theory, dft, quantum-chemistry, continuum, hoare-triple, dqm]
domain: chemistry
sort: T
osn_kind: Theory
wikidata: "Q1048589"
hoare_pre: "Непрерывное R^3, базисы орбиталей и параметризованный обменно-корреляционный функционал E_xc[rho] вдали от сильных корреляций и перебросов ветви"
hoare_post: "Вариационные энергии и геометрии молекул в пределах калибровки функционала; в DQM заменяется безызъянной операторной химией на O_2(3) x Z/512Z"
depends_on:
  - theories/cqm.md
  - claims/node-screening-zeff-and-ionization.md
  - claims/covalent-radii-periods-1-to-3.md
  - claims/multibody-holonomy-bilinear-operators.md
  - claims/encapsulated-3d-catalytic-gate.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:30:00Z"
---

Метод функционала плотности Кон–Шэма (DFT) — стандартная континуальная аппроксимация многоэлектронной химии в сорте $\mathcal{T}$, прячущая многочастичную геометрию в эмпирический функционал $E_{\mathrm{xc}}[\rho]$.

В [DQM](dqm.md) роль этого сектора полностью закрывается без $E_{\mathrm{xc}}[\rho]$ и без подгоночных параметров через аналитические инварианты сфер ГЦК ($Z_{\mathrm{eff}}$, $r_{\mathrm{cov}}$, углы гидридов), точные билинейные операторы окружения ($\zeta_{\mathrm{real}}, \zeta_{\mathrm{imag}}$) и 3D-автомат катализа (см. публикацию [Квантовая химия без DFT](../publications/quantum-chemistry-without-dft-paper.md)).

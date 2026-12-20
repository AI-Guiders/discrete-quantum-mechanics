---
type: Proof
title: "Вывод гидродинамического предела Навье–Стокса в сорте T"
description: "Разложение Маделунга с оценкой квантового давления Бома O(eta chi)."
status: stable
tags: [proof, text-proof, quantum-dynamics, navier-stokes, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/navier-stokes-hydrodynamic-limit.md"
file: "docs/ru/making-of/vol2-floors/ch01.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:52:00Z"
---

В разложении Маделунга $\Phi = \sqrt{\rho}\,e^{iS/\hbar}$ уравнения движения для плотности $\rho$ и скорости $\mathbf{v} = \nabla S / m_{\mathrm{eff}}$ совпадают с квантовым уравнением Эйлера, отличающимся от классической гидродинамики только добавкой градиента квантового давления Бома $\partial_x Q_{\mathrm{Bohm}}$. По [лемме Бома](../claims/19-bohm-pressure-lemma.md) $|Q_{\mathrm{Bohm}}| = O(\eta\chi)$, откуда $|\partial_x Q_{\mathrm{Bohm}}| = O(\chi/\lambda) \to 0$ при $\chi \to 0$.

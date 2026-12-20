---
type: Proof
title: "Вывод телескопирования синдромов Паули–Вернама и компенсации джиттера каскада"
description: "Сокращение маски a + 256 в абелевой группе Z/512Z, инвариантность суммы квадратов при перестановке и индукция по списку задержек."
status: stable
tags: [proof, text-proof, quantum-dynamics, teleportation, vernam, pll, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/pauli-singlet-syndrome-teleportation-and-pll-jitter-cancellation.md"
file: "docs/ru/books/book3-engineering/ch09.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:42:00Z"
---

1. В кольце $\mathbb{Z}/512\mathbb{Z}$ маскирующий одноразовый ключ $a + 256$ сокращается в сумме $(a + 256) + (\psi_{\mathrm{src}} - a - 256) = \psi_{\mathrm{src}}$ (для цепочки промежуточных ретрансляторов $r_1, r_2$ телескопическая сумма $(r_2 + P) + (r_1 - r_2) + (a - r_1) + (\psi_{\mathrm{src}} - a - P) \equiv \psi_{\mathrm{src}}$ также не раскрывает $\psi_{\mathrm{src}}$ ни в одном промежуточном узле). Обмен $(\mu_{\mathrm{src}}, 1) \mapsto (1, \mu_{\mathrm{src}})$ сохраняет $\mu_A^2 + \mu_B^2$ и исключает дублирование состояния.
2. По индукции вдоль списка задержек $J = [j_1, \dots, j_m]$ имеем $(\varphi_{\mathrm{target}} - \sum J) + \sum J \equiv \varphi_{\mathrm{target}}$ и $(\varphi_{\mathrm{atom}} + \Delta\varphi_{\mathrm{mode}}) - \varphi_{\mathrm{atom}} \equiv \Delta\varphi_{\mathrm{mode}}$ (`book3-engineering/ch09.md`, `HardwarePhotovoltaics.lean` и `ReversibleComputing.lean`).

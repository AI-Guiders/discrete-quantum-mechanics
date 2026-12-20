---
type: Claim
title: "Трёхрежимный пороговый оператор инволюций на Z_4, синонимический буфер 15/16 и противофазное гашение нечётного тока"
description: "Безветвевой пороговый оператор на Z_4 расщепляет фазовый импульс на три точные инволюции (< 41 тождество, 41..127 сдвиг b xor 1 с буфером 60/64 = 15/16 и обменом стебля 7 <-> 3, >= 128 сдвиг b xor 2), а добавление противофазного потока на одеяле Маркова тождественно обнуляет нечётный ток и открытый затвор."
tags:
  - claim
  - theorem
  - genetics
  - z4-register
  - involution
  - markov-blanket
  - dqm
status: stable
domain: genetics
sort: M
osn_kind: Theorem
depends_on:
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/z4-rumer-synonymy-14-of-16.md
  - claims/markov-blanket-environment-homomorphism.md
  - claims/cellular-complex-euler-invariants-and-inverse-compiler.md
language: ru-RU
---

1. **Три пороговых режима инволюций на $\mathbb{Z}_4$:** безветвевой оператор `envDrivenBaseMutationOp(3, b, Phi_env)` с порогами $\Delta\varphi_{\mathrm{disc}}(3) = 41$ ([11c](11c-a8-heisenberg-deadband-41.md)) и $Q_\square(3) = 128$ делит все значения $\Phi_{\mathrm{env}} \in \mathbb{Z}$ на три точные инволюции на $b \in \mathbb{Z}_4$:
   - $|\Phi_{\mathrm{env}}| < 41$: $b \mapsto b$ (неподвижная точка для всех $b \in \mathbb{Z}_4$);
   - $41 \le |\Phi_{\mathrm{env}}| < 128$: $b \mapsto b \oplus 1$ (инволюция младшего бита, при которой сдвиг первого основания стебля $s \mapsto s \oplus 4$ переводит $7 \leftrightarrow 3$, а число буферизованных по третьей позиции триплетов равно $d_{\mathrm{out}}(E)\,|O_2(3)| = 5 \cdot 12 = 60$ из $64$, т.е. $15/16$, [синонимичность Румера](z4-rumer-synonymy-14-of-16.md));
   - $|\Phi_{\mathrm{env}}| \ge 128$: $b \mapsto b \oplus 2 = \mathrm{comp}(b)$ (инволюция старшего бита).
2. **Противофазное обнуление нечётного тока на одеяле Маркова:** конкатенация списка потоков среды $\mathcal{E}$ с противофазным списком `therapeuticCounterEnvOp` (`(mu_e, dphi_e) ↦ (mu_e, -dphi_e)`) по аддитивному гомоморфизму ([одеяло Маркова](markov-blanket-environment-homomorphism.md)) тождественно обращает в нуль суммарный нечётный ток $\mathcal{Z}_{\mathrm{imag}}(\mathcal{E} \mathbin{++} \mathcal{E}_{\mathrm{counter}}) = 0$ и затвор `openMultiEnvGateOp = 0`.

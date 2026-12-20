---
type: Claim
title: "Аддитивный гомоморфизм многокомпонентной внешней среды и достаточность одеяла Маркова"
description: "Граничная тройка открытой системы (Sigma_mu, Z_real, Z_imag) является точным аддитивным гомоморфизмом конкатенации потоков внешней среды, полностью определяя затвор Phi_open (голографическое одеяло Маркова) и управляя декогеренцией CHSH (8 -> 4), вакуумным ореолом и каталитическим открытием седла."
status: stable
tags: [claim, theorem, biology, markov-blanket, open-system, decoherence, catalysis, dqm]
domain: biology
sort: M
osn_kind: Theorem
wikidata: "Q3001792"
formula_id: "g06-020"
depends_on:
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/multibody-holonomy-bilinear-operators.md
  - claims/encapsulated-3d-catalytic-gate.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:10:00Z"
---

Для любой внутренней подсистемы $\mathcal{E}_{\mathrm{sys}}$ с центральным весом $\mu_x$ и произвольных многокомпонентных внешних сред $\mathcal{E}_1, \mathcal{E}_2$ на каналах $O_2(3)$ ([билинейные операторы голономии](multibody-holonomy-bilinear-operators.md)):

1. **Аддитивный гомоморфизм и достаточность одеяла Маркова:** граничная тройка $(\Sigma_\mu, \mathcal{Z}_{\mathrm{real}}, \mathcal{Z}_{\mathrm{imag}})$ аддитивна при конкатенации списков потоков среды:

$$
\bigl(\Sigma_\mu, \mathcal{Z}_{\mathrm{real}}, \mathcal{Z}_{\mathrm{imag}}\bigr)(\mathcal{E}_1 \mathbin{++} \mathcal{E}_2) = \bigl(\Sigma_\mu, \mathcal{Z}_{\mathrm{real}}, \mathcal{Z}_{\mathrm{imag}}\bigr)(\mathcal{E}_1) + \bigl(\Sigma_\mu, \mathcal{Z}_{\mathrm{real}}, \mathcal{Z}_{\mathrm{imag}}\bigr)(\mathcal{E}_2),
$$

и любые две сколь угодно сложные внешние среды с совпадающей граничной тройкой порождают тождественно равные импеданс $D_{\mathrm{open}}$ и импульс эволюции затвора $\Phi_{\mathrm{open}}$.

2. **Сквозное управление средой при фиксированной подсистеме:** открытие порога среды $|\Phi_{\mathrm{env}}| \ge 41$ ([11c](11c-a8-heisenberg-deadband-41.md)) переводит квадрат коррелятора CHSH из квантового потолка Цирельсона $|\triangle(3)| = 8$ в классический предел Белла $d_{\mathrm{in}}(\square) = 4$, ненулевой вакуумный фон $\mu_{\mathrm{env}} = \mu_{\mathrm{vac}} = 1$ формирует гравитационный ореол голономии, а замена растворителя на когерентный каталитический карман на $|O_2(3)| - 1 = 11$ каналах открывает реакционный затвор за седло $|\Phi_{\mathrm{open}}| > Q_\square = 128$ ([3D-затвор катализа](encapsulated-3d-catalytic-gate.md)).

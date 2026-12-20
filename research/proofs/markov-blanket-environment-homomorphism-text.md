---
type: Proof
title: "Вывод гомоморфизма граничной тройки и достаточности одеяла Маркова"
description: "Индукция по списку потоков среды, дистрибутивность умножения на mu_x и подстановка тройки в знаменатель и затвор."
status: stable
tags: [proof, text-proof, biology, markov-blanket, open-system, dqm]
domain: biology
sort: M
osn_kind: Proof
kind: Text
proves: "claims/markov-blanket-environment-homomorphism.md"
file: "docs/ru/books/book1-monograph/ch07.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:10:00Z"
---

1. Суммы $\sum \mu_e$, $\sum \mu_e C(\Delta\varphi_e)$ и $\sum \mu_e S(\Delta\varphi_e)$ индукцией по длине списка распадаются в сумму по $\mathcal{E}_1$ и $\mathcal{E}_2$, а умножение на $\mu_x$ сохраняет аддитивность по дистрибутивности в $\mathbb{Z}$.
2. Поскольку $D_{\mathrm{open}}$ и $\Phi_{\mathrm{open}}$ зависят от внешней среды $\mathcal{E}_{\mathrm{env}}$ исключительно через суммы $\Sigma_\mu(\mathcal{E}_{\mathrm{sys}}) + \Sigma_\mu(\mathcal{E}_{\mathrm{env}})$, $\mathcal{Z}_{\mathrm{real}}(\mathcal{E}_{\mathrm{sys}}) + \mathcal{Z}_{\mathrm{real}}(\mathcal{E}_{\mathrm{env}})$ и $\mathcal{Z}_{\mathrm{imag}}(\mathcal{E}_{\mathrm{sys}}) + \mathcal{Z}_{\mathrm{imag}}(\mathcal{E}_{\mathrm{env}})$, равенство граничных троек двух сред влечёт побитовое совпадение $D_{\mathrm{open}}$ и $\Phi_{\mathrm{open}}$ (`Теорема 7.4(2)` и `OntogenyMutagenesis.lean`).

---
type: Note
title: "2026-12-19: Разделение определений по сортам через Entity -> (M, T)"
description: "Архитектурное решение для OKF-бандла: единая сущность Entity с двумя рёбрами sort_m / sort_t и запрет зависимости sort: M от sort: T."
status: stable
tags: [diary, research-diary, okf, maltsev-model, architecture]
osn_kind: Observation
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - entities/light-cone.md
  - entities/vortex.md
  - entities/winding-number.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T20:20:00Z"
---

# Разделение определений по сортам через `Entity -> (M, T)`

1. **Проблема склейки в одном файле:** первоначально двойственные понятия (`light-cone`, `spinor`, `world-line`, `gauge-connection`, `holonomy`, `winding-number`, `vortex`) хранились едиными файлами `sort: M|T` с двумя внутренними секциями, из-за чего утверждения дискретного сорта $\mathcal{M}$ ссылались на файлы, содержащие континуальные интегралы сорта $\mathcal{T}$.
2. **Графовое решение `Entity -> (M, T)`:** каждое двойственное понятие оформлено как единый узел `type: Entity` в `research/entities/` с двумя исходящими рёбрами `sort_m` и `sort_t` на самостоятельные определения `sort: M` и `sort: T` в `research/definitions/`, а вихрь и число намотки разделены в отдельные атомарные сущности.
3. **Автоматизация и инвариант:** список представлений по сортам на странице `Entity` и перекрёстные ссылки парного сорта генерируются автоматически в `tools/research.csx`, а валидатор графа принудительно запрещает концептам с `sort: M` иметь `depends_on` на `sort: T` или `M->T`.

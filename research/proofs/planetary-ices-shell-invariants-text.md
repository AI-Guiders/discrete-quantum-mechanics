---
type: Proof
title: Вывод зарядовых инвариантов планетарных льдов
description: Пошаговая проверка изоэлектронных рядов 10 (CH4, NH3, H2O, Ne) и 14 (N2, CO, Si) для основных летучих соединений планетных систем.
tags:
  - proof
  - text-proof
  - cosmology
  - planetogenesis
  - ices
  - dqm
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:30:00Z"
status: draft
domain: cosmology
sort: M
osn_kind: Proof
kind: Text
proves: next-steps/planetary-ices-shell-invariants.md
file: lean/MtCarrier/PlanetogenesisAllometry.lean
language: ru-RU
---

1. **Изоэлектронная десятка ($Z = 10 = Z(\mathrm{Ne})$ — завершённый второй период):**
   - метан $\mathrm{CH}_4$: $Z(\mathrm{C}) + 4\,Z(\mathrm{H}) = 6 + 4 \cdot 1 = 10$;
   - аммиак $\mathrm{NH}_3$: $Z(\mathrm{N}) + 3\,Z(\mathrm{H}) = 7 + 3 \cdot 1 = 10$;
   - вода $\mathrm{H}_2\mathrm{O}$: $2\,Z(\mathrm{H}) + Z(\mathrm{O}) = 2 \cdot 1 + 8 = 10$.
   Все три основных гидридных льда несут по $10$ электронов, совпадая с закрытой оболочкой неона $Z(\mathrm{Ne}) = 10$ ($2 + 8$).
2. **Изоэлектронная четвёрка-десятка ($Z = 14 = Z(\mathrm{Si})$):**
   - азот $\mathrm{N}_2$: $2\,Z(\mathrm{N}) = 2 \cdot 7 = 14$;
   - угарный газ $\mathrm{CO}$: $Z(\mathrm{C}) + Z(\mathrm{O}) = 6 + 8 = 14$.
   Оба основных двухатомных летучих компонента внешних областей имеют одинаковое полное число электронов $14 = 2 \cdot 7 = Z(\mathrm{Si})$.
3. **Статус (`draft`):** арифметические совпадения точны и проверены в `lean/MtCarrier/PlanetogenesisAllometry.lean`; термодинамические линии конденсации (снеговые линии) и межмолекулярные взаимодействия в данной карточке не выведены.

---
type: ADR
title: Автоссылки на узлы графа в текстах карточек (шаг перед osn build)
description: "Шаг перед osn build находит упоминания узлов графа в текстах research/*.md и проставляет ссылки по title и aliases, не трогая фронтматтер, формулы, код, заголовки и существующие ссылки; создание карточек остаётся ручным."
tags:
  - adr
  - research
  - navigation
  - autolinking
  - okf
status: draft
schema_version: 2
language: ru-RU
aliases:
  - ADR-0001-graph-term-autolinking
dod:
  domain: research
  object: navigation
  decision: term-autolinking
boundaries:
  why: "Карточки research/*.md пишутся вручную, и связность графа держится на рукописных ссылках в теле карточек: покрытие нерегулярно — в definitions/two-sorted-maltsev-model.md термин «рациональная параметризация Вейерштрасса» был простым текстом при существующем узле claims/26b-weierstrass-circle-and-division-free-fields.md. osn validate body-ссылки не проверяет (проверено 2026-12-22: битая ссылка в proofs/04e прошла с нулём ошибок), их ловит только mkdocs build --strict; сам osn в CI не вызывается (проверено grep'ом по .github/workflows)."
  when: "Перед osn build при любой правке research/*.md; шаг детерминирован и идемпотентен, отдельный разовый запуск не обязателен. К книгам (LaTeX), статьям и глоссарию не применяется."
  where:
    include:
      - "research/*.md (тело карточек)"
    exclude:
      - фронтматтер
      - формулы $...$ и $$...$$
      - инлайн-код
      - заголовки
      - уже существующие ссылки
      - "books/**, papers/**, books/shared/glossary/**"
decision:
  what: "Ввести шаг tools/link_graph_terms.py: индекс имён строится из нормализованного title каждой карточки графа и поля aliases (точные имена объекта); по умолчанию dry-run с отчётом, запись только с --write; линкуется первое вхождение имени в теле карточки в формате [текст](../путь/к/карточке.md); имя, встречающееся в нескольких узлах графа, не линкуется и попадает в отчёт отдельным списком. Порядок: dry-run, --write, osn validate, osn build, mkdocs build --strict."
  trade_off: "Автоматика правит рукописные файлы (защита: dry-run по умолчанию, защищённые зоны, идемпотентность, обычное ревью диффа); без CI-проверки --check шаг остаётся локальной привычкой — забытый запуск не виден ни в CI, ни в валидаторе."
alternatives:
  - id: osn-build-autolink
    option: Автолинкование внутри osn build (AST-трансформация в OsnPortalGenerator.RenderConceptPage)
    why: "Единый тул и отдельного шага не нужно, но правка живёт в другом репозитории (open-science-network) со своим циклом релиза dotnet-тула; правила будут итерироваться часто. Кандидат на перенос после стабилизации."
  - id: docs-after-build
    option: Писать ссылки в docs/ после osn build
    why: "Исходники не трогаются, но ссылок нет в репозитории (читаешь карточку — не перейти), и каждый osn build перезаписывает docs/, поэтому порядок шагов приходится держать отдельно."
  - id: mkdocs-plugin
    option: "Плагин MkDocs, линкующий при рендере сайта"
    why: "Ссылки появляются только на портале — тот же минус, что у записи в docs/, плюс ещё одна точка расхождения между репозиторием и сайтом."
  - id: manual-links
    option: Расставлять ссылки руками (статус-кво)
    why: "Нерегулярно и зависит от дисциплины: именно так «Вейерштрасс» остался без ссылки."
invariants:
  - id: link.dry-run-default
    rule: Скрипт по умолчанию отчитывается и не изменяет файлы; запись выполняется только по явному --write.
    enforcement: test
  - id: link.protected-zones-unchanged
    rule: "Фронтматтер, формулы, инлайн-код, заголовки и уже существующие ссылки не изменяются."
    enforcement: test
  - id: link.unique-name-only
    rule: "Имя, встречающееся в нескольких узлах графа, не линкуется и попадает в отчёт отдельным списком."
    enforcement: test
  - id: link.idempotent-rerun
    rule: Повторный --write без новых алиасов не меняет ни одного файла (git diff пуст).
    enforcement: test
  - id: link.source-cards-stay-handwritten
    rule: Создание и содержание карточек остаётся ручным; автоматика добавляет только ссылки.
    enforcement: manual
---

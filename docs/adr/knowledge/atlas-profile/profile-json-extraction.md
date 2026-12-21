---
type: ADR
title: Вынос профиля атласа из кода в profile.json
description: "Захардкоженный atlas-профиль (KnowledgeProfile.FromType<AtlasProfileDto>) переносится в profile.json в корне бандла атласа; при подключении бандла MCP читает его конфиг."
tags:
  - adr
  - okf
  - profile
  - atlas
  - mcp
status: draft
schema_version: 2
language: ru-RU
dod:
  domain: knowledge
  object: atlas-profile
  decision: profile-json-extraction
boundaries:
  why: "Профиль атласа (набор extension-ключей) захардкожен в коде: CreateDefaultBundleValidator в NotesStorage.cs строит его рефлексией из AtlasProfileDto. Смена набора ключей требует пересборки и републиша MCP, хотя профиль описывает бандл атласа и по спеке OKF должен жить в самом бандле — как profile.json у research-бандла osn. Контекст шире: MCP становится generic OKF-бандл-движком — всё бандл-специфичное живёт в profile.json бандла."
  when: "При подключении MCP к бандлу и при валидации его концептов; действует, пока профиль атласа собирается из кода."
  where:
    include:
      - guiders-core NotesStorage.cs (CreateDefaultBundleValidator)
      - guiders-core AtlasProfile.fs (AtlasProfileDto)
      - guiders-core OkfBundleLocator.cs (LoadProfileForBundle)
      - корень бандла атласа (profile.json)
    exclude:
      - profile.json прочих бандлов (их данные)
      - TOML конфиг MCP
decision:
  what: "Профиль атласа выносится из кода в profile.json в корне бандла атласа: содержимое AtlasProfileDto становится полями файла (name, extension_keys и др. по спеке OKF), файл читается KnowledgeProfile.FromFile; MCP при подключении бандла читает его profile.json как источник профиля."
  trade_off: "Профиль становится данными на диске: правка не требует пересборки, но ошибка в файле видна только при подключении и валидации бандла."
alternatives:
  - id: keep-hardcode
    option: "Оставить FromType<AtlasProfileDto> в NotesStorage"
    why: "Не выбрано: смена ключей требует пересборки и републиша MCP, а профиль принадлежит бандлу, а не коду."
  - id: profile-in-mcp-toml
    option: Вынести профиль в TOML конфиг MCP
    why: "Не выбрано: TOML описывает MCP, а конфиг бандла живёт в бандле."
invariants:
  - id: profile.lives-in-bundle
    rule: "Профиль атласа живёт в profile.json в корне бандла атласа, а не в коде MCP."
    enforcement: manual
  - id: mcp.reads-bundle-profile
    rule: При подключении бандла MCP читает его profile.json и валидирует концепты этим профилем.
    enforcement: test
code_correspondence:
  anchors:
    - anchor:
        family: code
        file: src/AgentNotes.Core/NotesStorage.cs
        member: CreateDefaultBundleValidator
      role: subject
      invariants:
        - profile.lives-in-bundle
    - anchor:
        family: code
        file: src/AgentNotes.Modeling/AtlasProfile.fs
        member: AtlasProfileDto
      role: subject
      invariants:
        - profile.lives-in-bundle
    - anchor:
        family: code
        file: src/AgentNotes.Core/OkfBundleLocator.cs
        member: LoadProfileForBundle
      role: enforces
      invariants:
        - mcp.reads-bundle-profile
---

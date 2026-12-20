---
type: Proof
title: "CE-C-04: прямое 3D-моделирование двухэпохового каскада IV = 263 через горлышко t = 256"
description: "Побитовая проверка эволюции universe_iv_carrier_3d (36^3, эквивалентно 48^3..60^3) от t = 0 до t = 512 в verify_checks/cosmology.py."
status: stable
tags: [proof, computational, critical-experiment, ce-c-04, cosmology, iv263, dqm]
domain: cosmology
sort: M
osn_kind: Proof
kind: Computational
prover: "Python 3 / PyTorch"
proves: "claims/iv263-two-epoch-pauli-bottleneck.md"
file: "python-physics/verify_checks/cosmology.py"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T18:34:00Z"
---

Результаты прямого 3D-прогона `verify_checks.cosmology.check_iv263_two_epoch_bottleneck` на решётке ГЦК (`universe_iv_carrier_3d`, $L = 36^3$):

- тождество частного и остатка плакетного завихрения $n_A \equiv n_K$ выполняется побитово, число вихревых плакетов при $t = (0, 1, 2)$ равно $(0, 0, 20)$;
- при $t = 8$: $4$ барионных узла и $2456$ фотонных квантов $\hat{n}_E$; на пике первой эпохи $t = 64$: $5$ барионных узлов;
- в полупериодном горлышке $t = 256$: ровно $3 = d$ выживших барионных узла (смещение ядра `(0, -1, 0)`) в бане из $3735 > 2456$ фотонных квантов;
- во второй эпохе ($t = 272\dots 512$, шаг опроса $16$): распределение узлов по кратности намотки $\{|w|=1 : 60,\; |w|=2 : 18,\; |w|=3 : 3\}$ ($60 > 18 > 3$), выход $3$-квантового ядра $|w_{\max}| = 3{,}000$ при $t = 336$ и пик $6 = 2d$ барионных узлов при $t = 352$;
- перезапуск симулятора из контрольной точки `ckpt_256` до $t = 512$ побитово совпадает со сквозным прогоном (`checkpoint_256_resume_bit_exact = true`).

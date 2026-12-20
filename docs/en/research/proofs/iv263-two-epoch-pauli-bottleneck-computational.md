# CE-C-04: прямое 3D-моделирование двухэпохового каскада IV = 263 через горлышко t = 256

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `cosmology` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Двухэпоховое прохождение затравки IV(3) = 263 через полупериодное горлышко Паули t = 256 (CE-C-04)](../claims/iv263-two-epoch-pauli-bottleneck.md)
    - **Proof kind:** `Computational`
    - **Prover / verifier:** `Python 3 / PyTorch`
    - **File:** [`python-physics/verify_checks/cosmology.py`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/python-physics/verify_checks/cosmology.py)

Результаты прямого 3D-прогона `verify_checks.cosmology.check_iv263_two_epoch_bottleneck` на решётке ГЦК (`universe_iv_carrier_3d`, $L = 36^3$):


-  тождество частного и остатка плакетного завихрения $n_A \equiv n_K$ выполняется побитово, число вихревых плакетов при $t = (0, 1, 2)$ равно $(0, 0, 20)$;
-  при $t = 8$: $4$ барионных узла и $2456$ фотонных квантов $\hat{n}_E$; на пике первой эпохи $t = 64$: $5$ барионных узлов;
-  в полупериодном горлышке $t = 256$: ровно $3 = d$ выживших барионных узла (смещение ядра `(0, -1, 0)`) в бане из $3735 > 2456$ фотонных квантов;
-  во второй эпохе ($t = 272\dots 512$, шаг опроса $16$): распределение узлов по кратности намотки $\{|w|=1 : 60,\; |w|=2 : 18,\; |w|=3 : 3\}$ ($60 > 18 > 3$), выход $3$-квантового ядра $|w_{\max}| = 3{,}000$ при $t = 336$ и пик $6 = 2d$ барионных узлов при $t = 352$;
-  перезапуск симулятора из контрольной точки `ckpt_256` до $t = 512$ побитово совпадает со сквозным прогоном (`checkpoint_256_resume_bit_exact = true`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

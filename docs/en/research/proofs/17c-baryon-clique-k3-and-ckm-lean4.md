# Машинная проверка CKM и моментов нуклонов (ParticleSpectrum.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [17c. Барионная клика K_3, моменты нуклонов и матрица CKM из M_hat = 4^2 + 9^2](../claims/17c-baryon-clique-k3-and-ckm.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)
    - **Теорема:** `elementary_particles_electron_rotor_clique_complex_and_nucleon_moments_operator`

Формальная проверка гауссовой нормы `dInSquare^2 + (modBits d)^2 = mHat d` (`4^2 + 9^2 = 97`), параметров Вольфенштейна (`35/156`, `5/6`, `(4+9i)/26`) и моментов нуклонов (`67/24`, `23/12`, сумма `7/8`).

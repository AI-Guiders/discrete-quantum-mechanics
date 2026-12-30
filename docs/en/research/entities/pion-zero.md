# Пион π⁰

!!! info "OKF / OSN Passport"
    - **Type:** `Entity` (`Particle`) · **Domain:** `quantum-dynamics` · **Status:** `stable` · **Language:** `ru-RU`
    - **Representation in sort M:** [Целочисленные знаменатели слабых распадов без фактора pi^3](../claims/17e-weak-decay-channels-without-pi3.md)
    - **Representation in sort T:** [Целочисленные знаменатели слабых распадов без фактора pi^3](../claims/17e-weak-decay-channels-without-pi3.md)

## Prerequisites

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)

**Пион $\pi^0$** — нейтральный мезон: в сорте $\mathcal{M}$ его двухфотонный распад $\pi^0 \to 2\gamma$ задаётся целочисленным знаменателем фазового объёма — числом открытых каналов по $d_{\mathrm{in}}(\square) = 4$ каналам квадратной грани из $N_{\mathrm{ring}} = 512$ позиций за вычетом $2|\triangle| = 16$ бит спинорного заголовка:

$$
N_{\mathrm{open}}(\pi^0) = d_{\mathrm{in}}(\square)\,(N_{\mathrm{ring}} - 2|\triangle|) = 4 \times 496 = 1984
$$

— без континуального фактора $\pi^3$ (17e; машинная проверка `ParticleSpectrum.lean`). В сорте $\mathcal{T}$ — короткоживущий мезон, распадающийся преимущественно на два фотона.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

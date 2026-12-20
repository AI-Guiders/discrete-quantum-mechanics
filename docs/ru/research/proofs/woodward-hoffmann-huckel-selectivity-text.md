# Вывод селективности Хюккеля и Вудворда–Хоффмана из порога 41 и седла 128

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Селективность Хюккеля и Вудворда–Хоффмана на кольце Z_512](../claims/woodward-hoffmann-huckel-selectivity.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

1.  По [теореме о пороге дискретности](../claims/11c-a8-heisenberg-deadband-41.md "") минимальный надпороговый сдвиг равен $\Delta\varphi_{\mathrm{disc}} = 41$. Для трёх квантов $3 \cdot 41 = 123 < 128 \implies C(123) = 128 - 123 = +5 > 0$ (связывание сохраняется), а для четырёх квантов $4 \cdot 41 = 164 > 128 \implies C(164) = 128 - 164 = -36 < 0$ (переход через седло к разрыву связи).
2.  На замкнутом сопряжённом кольце из $N_\pi$ центров суммарная фаза $\Phi_{\mathrm{ring}}(N_\pi) \equiv 128\,N_\pi + 256 \pmod{512}$:
   
   -  при $N_\pi = 4n + 2$ ($6$-вершинный гексагональный срез $\{111\}$ кубооктаэдра, $[4+2]$): $\Phi_{\mathrm{ring}} \equiv 512n + 512 \equiv 0 \pmod{512}$, $C(0) = +128$;
   -  при $N_\pi = 4n$ ($4$-вершинная квадратная грань $\square$, $[2+2]$): $\Phi_{\mathrm{ring}} \equiv 512n + 256 \equiv 256 \pmod{512}$, $C(256) = -128$ (требуется фотохимическое возбуждение на $6$ квантов).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

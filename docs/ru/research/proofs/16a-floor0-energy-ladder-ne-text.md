# Текстовое доказательство лестницы энергии n_E в занятой ячейке

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](../claims/16a-floor0-energy-ladder-ne.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/10-floor0.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/10-floor0.tex)

1.  По [11c](../claims/11c-a8-heisenberg-deadband-41.md "") минимальный разрешённый фазовый скачок $\Delta\varphi_{\min} = 1/2$ рад на $512$-тиковом кольце соответствует дискретному порогу $\Delta\varphi_{\mathrm{disc}} = \lfloor 512 / (4\pi) \rfloor = 41$ тик, один скачок которого несёт один первичный квант энергии $E_0$.
2.  Возмущения с $|\Phi| < 41$ дают $n_E = 0$ (подпороговая зона без перехода), а полная энергия события считывается как целое число пороговых квантов $n_E = \lfloor |\Phi| / 41 \rfloor$.
3.  Оба регистра (импульсное кольцо $\mathbb{Z}_{512}$ и внутренняя $\mathrm{SU}(2)$-ориентация спинора) разделяют единый $9$-битный бюджет ячейки и подчиняются запрету Паули ($A_{16}$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

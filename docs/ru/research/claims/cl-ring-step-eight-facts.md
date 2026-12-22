# Шаг кольца mod 512: факты CL-1 – CL-8

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `93/187` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/03-evolution.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/03-evolution.tex)

## Предпосылки

- [Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)

## Утверждение

По модулю $N_{\mathrm{ring}} = 512$ шаг эволюции:

1.  обратим ([обратимость $A_3$](09b-a3-unitarity.md)) — формулировка обратного шага CL-1–CL-2;
2.  поворот фазы на половину кольца ($\Phi \mapsto \Phi + 256$) меняет знак спинора;
3.  энергия и импульс кратны кванту: $E \in E_0 \cdot \mathbb{Z}$, импульс — по модулю обратной решётки ([лестница $n_E$](16a-floor0-energy-ladder-ne.md));
4.  числа $41$ и $13$ порождают кольцо: полный однотактовый бюджет $533 = 13 \cdot 41$ ([порог 41](11c-a8-heisenberg-deadband-41.md)) замыкается на кольце $\mathbb{Z}_{512}$.

В книге доказательство раскладывает утверждение на восемь пунктов CL-1 – CL-8 (схема второго порядка, шаг кольца $2\pi/N_{\mathrm{ring}}$, кратность кванту, порождение кольца).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

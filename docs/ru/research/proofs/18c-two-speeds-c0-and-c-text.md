# Текстовое доказательство отношения c_0 / c = sqrt(2) и запрета доступа к c_0

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](../claims/18c-two-speeds-c0-and-c.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/01-carrier/sec-two-c.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/01-carrier/sec-two-c.tex)

1.  **Геометрическое отношение $c_0 / c = \sqrt{2}$:** за один такт $\Delta t$ локальное обновление состояния в сорте $\mathcal{M}$ переносится вдоль $12$ рёберных связей кубооктаэдра $O_2(3)$ с радиусом описанной сферы $R_{\mathrm{out}} = \sqrt{2}$ (в единицах полуцелочисленной ГЦК-сетки). Максимальный изотропный волновой фронт, вписанный в однотактовую оболочку $O_2(3)$, по лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md "") имеет радиус $R_{\mathrm{in}} = 1$, откуда $\kappa = R_{\mathrm{in}} / R_{\mathrm{out}} = 1/\sqrt{2}$. При сшивке с макроскопическим световым конусом ([18b](../claims/18b-planck-si-bridge.md "")):
   
       $$
       c = \kappa\,c_0 \quad\Longrightarrow\quad \frac{c_0}{c} = \frac{1}{\kappa} = \sqrt{2}.
       $$
2.  **Запрет сверхсветового доступа к $c_0$ из $\mathcal{T}$:** любой макроскопический прибор в сорте $\mathcal{T}$ извлекает наблюдаемые через линейный оператор осреднения $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md "")) на пространственных масштабах $N \gg 1$. Поскольку $\mathcal{B}_N$ усредняет по всем $12$ направлениям на каждом шаге и в силу каузальности $A_1$ ([08a](../claims/08a-a1-causality.md "")) ни одно изотропное возмущение не может выходить за вписанную сферу радиуса $c\,\Delta t$, групповая скорость переноса сигнала в $\mathcal{T}$ ограничена сверху величиной $c$: замена $c \mapsto c_0$ не входит в допустимые проекции $\pi_{\mathcal{M}\to\mathcal{T}}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка

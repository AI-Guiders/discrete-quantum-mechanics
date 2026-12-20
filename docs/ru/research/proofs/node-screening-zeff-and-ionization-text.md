# Вывод поузлового экранирования Z_eff и потенциалов ионизации 1–2 периодов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов](../claims/node-screening-zeff-and-ionization.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol5-chemistry/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch02.md)

1.  Для гелия ($Z = 2$, $k = 1$) второй электрон на $12$-вершинной сфере $O_2(3)$ перекрывает $\frac{1}{12}$ потока звезды и один кластерный шов $\frac{1}{N_{12}N_\varphi} = \frac{1}{156}$, оставляя открытой долю $1 - \frac{1}{12} - \frac{1}{156} = \frac{71}{78}$, откуда $\mathrm{IE}_1(\mathrm{He}) = 2 \cdot \frac{71}{78}\,\mathrm{BE}_{\mathrm{H}} = \frac{71}{39}\,\mathrm{BE}_{\mathrm{H}}$.
2.  На второй сфере ($k = 2$) два внутренних $1s$-электрона экранируют по $1 - \frac{1}{|\triangle|} = \frac{7}{8}$ заряда ядра, задавая $Z_{\mathrm{eff}}(\mathrm{Li}) = \frac{5}{4} + \frac{1}{156}$ и $Z_{\mathrm{eff}}(\mathrm{Be}) = \frac{5}{3} - \frac{1}{156}$ в канале вершин $V$ ($2s$).
3.  При последовательном заселении трёх ортогональных осей квадратной грани $\square$ ($2p^{1\dots 3}$: $\mathrm{B, C, N}$) старт равен $Z_{\mathrm{eff}}(\mathrm{B}) = (5/4)^2 = 25/16$, а шаг вдоль новой оси складывается из внутренней степени канала $\square$ ($1/d_{\mathrm{in}}(\square) = 1/4$) и кластерного шва $1/156$: $\Delta Z_\square = \frac{1}{4} + \frac{1}{156} = \frac{10}{39}$.
4.  При $Z = 8$ ($\mathrm{O}$) четвёртый $2p$-электрон впервые образует спиновую пару на уже занятой оси, и $6$ квадратных граней экранируют $\sigma(\mathrm{O}) = |\square| = 6$, откуда $Z_{\mathrm{eff}}(\mathrm{O}) = 8 - 6 = 2$ и $\mathrm{IE}_1(\mathrm{O}) = (2/2)^2\mathrm{BE}_{\mathrm{H}} = \mathrm{BE}_{\mathrm{H}}$; далее для $\mathrm{F, Ne}$ сохраняется шаг $\Delta Z_\square = \frac{10}{39}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

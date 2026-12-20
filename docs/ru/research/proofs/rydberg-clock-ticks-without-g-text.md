# Вывод числа тактов в периоде Ридберга водорода без G

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Атомный эталон времени через период Ридберга водорода без G и цезия-133](../claims/rydberg-clock-ticks-without-g.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

1.  Из [18a](../claims/18a-natural-units-ladder.md "") $E_0 = \frac{\hbar}{2\Delta t}$ и $\nu_{\mathrm{Ry}} = \frac{\mathrm{BE}_{\mathrm{H}}}{2\pi\hbar}$ следует $N_{\mathrm{Ry}} = \frac{1}{\nu_{\mathrm{Ry}}\Delta t} = \frac{4\pi E_0}{\mathrm{BE}_{\mathrm{H}}}$.
2.  Подставляя $\frac{\mathrm{BE}_{\mathrm{H}}}{E_0} = \frac{\alpha_{\mathrm{fs}}^2}{2}\cdot\frac{m_e c^2}{E_0}$ и $\frac{m_e c^2}{E_0} = \frac{\sqrt{512/41}}{26}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}\,\alpha_{\mathrm{fs}}^{10}$ ([иерархия гравитации](../claims/gravitational-coupling-hierarchy-alpha-g.md "")), получаем без $G$:


$$
N_{\mathrm{Ry}} = 8\pi\,\frac{26\sqrt{41}}{\sqrt{512}}\left(1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}\right)^{-1/2}\alpha_{\mathrm{fs}}^{-12}.
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network

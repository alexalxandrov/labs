#include <iostream>
#include <iostream>
bool GetRange(double&, double&, double&);
bool RegCikl(double, double, double, double&);
void PutMin(double);

int main()
{
    double a, b, h, yMin;
    if (!GetRange(a, b, h)) {
        std::cerr << "Не удалось прочитать параметры диапазона." << std::endl;
        return 1;
    }
    if (!RegCikl(a, b, h, yMin)) {
        std::cerr << "Невозможно построить таблицу: проверьте диапазон и шаг." << std::endl;
        return 1;
    }

    PutMin(yMin);
    return 0;
}

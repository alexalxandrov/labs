#include <cmath>
#include <iostream>
#include <cmath>
#include <iostream>
bool GetData(double&, double&, double&, int&);
double Razv(double, double, double, int&);
double Razm(double, double, double, int&);
void PutResult(double, int, int);

int main()
{
    double x, a, b, s;
    int choice, branch;

    if (!GetData(x, a, b, choice)) {
        std::cerr << "Не удалось прочитать исходные данные." << std::endl;
        return 1;
    }

    switch (choice) {
    case 1:
        s = Razv(x, a, b, branch);
        break;
    case 2:
        s = Razm(x, a, b, branch);
        break;
    default:
        std::cerr << "Неверный способ решения." << std::endl;
        return 1;
    }

    if (!std::isfinite(s)) {
        std::cerr << "Ошибка: результат вычисления не является конечным числом."
                  << std::endl;
        return 1;
    }

    PutResult(s, branch, choice);
    return 0;
}

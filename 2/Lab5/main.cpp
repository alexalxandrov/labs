#include <cmath>
#include <iostream>
#include <cmath>
#include <iostream>

bool GetLengths(double&, double&, double&);
void CompAreas(double, double, double, double&, double&, double&);
void PutAreas(double, double, double);

int main()
{
    double L1, L2, L3;
    double S1, S2, S3;

    if (!GetLengths(L1, L2, L3)) {
        std::cerr << "Ввод завершён до получения трёх длин." << std::endl;
        return 1;
    }

    CompAreas(L1, L2, L3, S1, S2, S3);
    if (!std::isfinite(S1) || !std::isfinite(S2) || !std::isfinite(S3)) {
        std::cerr << "Ошибка: площадь одного из кругов не помещается в double." << std::endl;
        return 1;
    }

    PutAreas(S1, S2, S3);
    return 0;
}

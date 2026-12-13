#include <iostream>
#include <iostream>
void GetGrid(double&, double&, double&, double&, double&, double&);
bool RegCikl2(double, double, double, double, double, double, double&, int&);
void PutResult(double, int);

int main()
{
    double a, b, h1, c, d, h2, sum;
    int count;

    GetGrid(a, b, h1, c, d, h2);
    if (!RegCikl2(a, b, h1, c, d, h2, sum, count)) {
        std::cerr << "Невозможно обработать заданную сетку: проверьте границы и шаги."
                  << std::endl;
        return 1;
    }

    PutResult(sum, count);
    return 0;
}

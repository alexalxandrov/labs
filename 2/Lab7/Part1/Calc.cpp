#include <iomanip>
#include <iostream>
double func(double x)
{
    return x + 1.0 / x;
}
void RegCikl(double a, double b, double h, double& minimum)
{
    minimum = func(a);
    std::cout << "x         y" << std::endl;
    for (double x = a; x <= b + 0.0000001; x += h) {
        double value = func(x);
        if (value < minimum) minimum = value;
        std::cout << std::fixed << std::setprecision(4) << x << "    " << value << std::endl;
    }
}

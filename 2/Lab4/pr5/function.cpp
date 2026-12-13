#include <cmath>
#include <iomanip>
#include <iostream>

double func5(double x, double y)
{
    const double pi = std::acos(-1.0);
    return 1.0 / (2.0 * pi) - x * 2500.0 * y * std::fabs(std::cos(x * x * x));
}

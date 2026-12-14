#include <cmath>
double func(double x, double y)
{
    const double pi = 3.141592653589793;
    return 1.0 / (2.0 * pi) - x * std::sqrt(2500.0 * y)
           * std::fabs(std::cos(x * x * x));
}

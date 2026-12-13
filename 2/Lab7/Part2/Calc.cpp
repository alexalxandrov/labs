#include <cmath>
#include <iomanip>
#include <iostream>
double f(double x, double y)
{
    if (x >= -1 && x <= 4 && y >= 1 && y <= 2) return std::sin(x * x * x) * std::sin(x * x * x) + y;
    if (x > -2 && x < -1 && y > 0 && y < 1) return x - 3 + y;
    return std::exp(x);
}
void RegCikl2(double a, double b, double h1, double c, double d, double h2, double& sum, int& count)
{
    sum = 0.0;
    count = 0;
    for (double x = a; x <= b + 0.0000001; x += h1) {
        for (double y = c; y <= d + 0.0000001; y += h2) {
            double z = f(x, y);
            if (std::fabs(z) > 0.1) {
                sum += z;
                count++;
            }
        }
    }
}

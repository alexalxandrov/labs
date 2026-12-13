#include <iomanip>
#include <iostream>
double func(double x)
{
    return x + 1.0 / x;
}
void RegCikl(double a, double b, double h, double& minimum)
{
    int n = static_cast<int>((b - a) / h + 0.5);
    minimum = func(a);
    std::cout << "x       y" << std::endl;
    std::cout << std::fixed << std::setprecision(4);
    for (int i = 0; i <= n; i++)
    {
        double x = a + i * h;
        double value = func(x);
        if (value < minimum)
            minimum = value;
        std::cout << x << "    " << value << std::endl;
    }
}

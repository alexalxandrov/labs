#include <cmath>
#include <iomanip>
#include <iostream>
double f(double x, double y)
{
    if (x >= -1 && x <= 4 && y >= 1 && y <= 2)
    {
        double value = std::sin(x * x * x);
        return value * value + y;
    }
    else if (x > -2 && x < -1 && y > 0 && y < 1)
        return x - 3 + y;
    else
        return std::exp(x);
}
void RegCikl2(double a, double b, double h1,
              double c, double d, double h2,
              double& sum, int& count)
{
    int nX = static_cast<int>((b - a) / h1 + 0.5);
    int nY = static_cast<int>((d - c) / h2 + 0.5);
    sum = 0.0;
    count = 0;
    std::cout << "Таблица значений функции:" << std::endl;
    std::cout << "x       y       z" << std::endl;
    std::cout << std::fixed << std::setprecision(3);
    for (int i = 0; i <= nX; i++)
    {
        double x = a + i * h1;
        for (int j = 0; j <= nY; j++)
        {
            double y = c + j * h2;
            double z = f(x, y);
            if (z > 0.1)
            {
                sum = sum + z;
                count = count + 1;
            }
            std::cout << x << "    " << y << "    " << z << std::endl;
        }
    }
}

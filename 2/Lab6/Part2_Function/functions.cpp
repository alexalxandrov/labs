#include <cmath>

double maxMy(double x, double y)
{
    if (x > y)
        return x;
    return y;
}

double minMy(double x, double y)
{
    if (x < y)
        return x;
    return y;
}

double Razv(double x, double a, double y, int& branch)
{
    if (x > 0)
    {
        branch = 1;
        return (1 + x * a) * maxMy(x, y);
    }
    else if (x * y < 2)
    {
        branch = 2;
        double first = x * x;
        double second = std::sin(y);
        double third = std::cos(a * y);
        double value = first;
        if (second < value)
            value = second;
        if (third < value)
            value = third;
        return value;
    }
    else
    {
        branch = 3;
        return x + a * a / y;
    }
}

double Razm(double x, double a, double y, int& branch)
{
    if (x > 0)
    {
        branch = 1;
        return (1 + x * a) * maxMy(x, y);
    }
    else if (x * y < 2)
    {
        branch = 2;
        return minMy(x * x,
                     minMy(std::sin(y), std::cos(a * y)));
    }
    else
    {
        branch = 3;
        return x + a * a / y;
    }
}

void Execute(double x, double a, double y, int method,
             double& result, int& branch)
{
    switch (method)
    {
    case 1:
        result = Razv(x, a, y, branch);
        break;
    case 2:
        result = Razm(x, a, y, branch);
        break;
    default:
        result = Razv(x, a, y, branch);
        break;
    }
}

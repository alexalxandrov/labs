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

double Razv(double x, double a, double b, int& branch)
{
    if (x < 2)
    {
        branch = 1;
        return a * std::sin(x) + b * std::cos(x);
    }
    else if (x > 3)
    {
        branch = 2;
        double value = x * x * x;
        if (std::exp(x) > value)
            value = std::exp(x);
        if (1000.0 > value)
            value = 1000.0;
        return value;
    }
    else
    {
        branch = 3;
        double first = std::sin(x) / x;
        double second = std::pow(a, x);
        if (x * x * x > second)
            second = x * x * x;
        double third = x * std::log(x) * std::log(x);

        double value = first;
        if (second < value)
            value = second;
        if (third < value)
            value = third;
        return value;
    }
}

double Razm(double x, double a, double b, int& branch)
{
    if (x < 2)
    {
        branch = 1;
        return a * std::sin(x) + b * std::cos(x);
    }
    else if (x > 3)
    {
        branch = 2;
        return maxMy(x * x * x, maxMy(std::exp(x), 1000.0));
    }
    else
    {
        branch = 3;
        return minMy(std::sin(x) / x,
                     minMy(maxMy(std::pow(a, x), x * x * x),
                           x * std::log(x) * std::log(x)));
    }
}

void Execute(double x, double a, double b, int method,
             double& result, int& branch)
{
    switch (method)
    {
    case 1:
        result = Razv(x, a, b, branch);
        break;
    case 2:
        result = Razm(x, a, b, branch);
        break;
    default:
        result = Razv(x, a, b, branch);
        break;
    }
}

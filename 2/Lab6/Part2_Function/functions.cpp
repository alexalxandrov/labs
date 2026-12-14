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
        double first = x * x * x;
        double second = std::exp(x);
        double third = 1000.0;
        if (second > first)
            first = second;
        if (third > first)
            first = third;
        return first;
    }
    else
    {
        branch = 3;
        double first = std::sin(x) / x;
        double second = maxMy(std::pow(a, x), x * x * x);
        double third = x * std::log(x) * std::log(x);
        if (second < first)
            first = second;
        if (third < first)
            first = third;
        return first;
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
        double second = maxMy(std::pow(a, x), x * x * x);
        double third = x * std::log(x) * std::log(x);
        return minMy(std::sin(x) / x, minMy(second, third));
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

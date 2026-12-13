#include <algorithm>
#include <cmath>
#include <algorithm>
#include <cmath>

double maxMy(double x, double y)
{
    if (x > y) return x;
    return y;
}

double minMy(double x, double y)
{
    if (x < y) return x;
    return y;
}

double Razv(double x, double a, double b, int& branch)
{
    if (x < 2) {
        branch = 1;
        return a * std::sin(x) + b * std::cos(x);
    }
    if (x > 3) {
        branch = 2;
        double v = x * x * x;
        double e = std::exp(x);
        if (e > v) v = e;
        if (1000.0 > v) v = 1000.0;
        return v;
    }
    branch = 3;
    double v1 = std::sin(x) / x;
    double v2 = std::pow(a, x);
    double v3 = x * x * x;
    if (v3 > v2) v2 = v3;
    double v4 = x * std::log(x) * std::log(x);
    double v = v1;
    if (v2 < v) v = v2;
    if (v4 < v) v = v4;
    return v;
}

double Razm(double x, double a, double b, int& branch)
{
    if (x < 2) {
        branch = 1;
        return a * std::sin(x) + b * std::cos(x);
    }
    if (x > 3) {
        branch = 2;
        return maxMy(x * x * x, maxMy(std::exp(x), 1000.0));
    }
    branch = 3;
    return minMy(std::sin(x) / x,
                 minMy(maxMy(std::pow(a, x), x * x * x), x * std::log(x) * std::log(x)));
}

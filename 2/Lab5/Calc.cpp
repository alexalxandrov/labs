#include <cmath>
#include <cmath>

double CircleArea(double);
void CompAreas(double, double, double, double&, double&, double&);

double CircleArea(double L)
{
    const double pi = std::acos(-1.0);
    const double radius = L / (2.0 * pi);
    return pi * radius * radius;
}

void CompAreas(double L1, double L2, double L3, double& S1, double& S2, double& S3)
{
    S1 = CircleArea(L1);
    S2 = CircleArea(L2);
    S3 = CircleArea(L3);
}

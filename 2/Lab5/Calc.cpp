#include <cmath>
double CircleArea(double length)
{
    const double pi = 3.141592653589793;
    const double radius = length / (2.0 * pi);
    return pi * radius * radius;
}
void CompAreas(double l1, double l2, double l3, double& s1, double& s2, double& s3)
{
    s1 = CircleArea(l1);
    s2 = CircleArea(l2);
    s3 = CircleArea(l3);
}

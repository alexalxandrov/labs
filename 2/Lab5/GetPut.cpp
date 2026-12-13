#include <iomanip>
#include <cmath>
#include <limits>
#include <iostream>
void GetLengths(double& l1, double& l2, double& l3)
{
    bool valid = false;
    do {
        std::cout << "Введите три положительные длины окружностей: ";
        if (std::cin >> l1 >> l2 >> l3) valid = std::isfinite(l1) && std::isfinite(l2) && std::isfinite(l3) && l1 > 0 && l2 > 0 && l3 > 0;
        else {
            std::cin.clear();
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        }
    } while (!valid);
}
void PutAreas(double s1, double s2, double s3)
{
    std::cout << std::fixed << std::setprecision(6);
    std::cout << "S1 = " << s1 << std::endl;
    std::cout << "S2 = " << s2 << std::endl;
    std::cout << "S3 = " << s3 << std::endl;
}

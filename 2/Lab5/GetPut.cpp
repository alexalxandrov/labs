#include <iostream>
#include <iomanip>
void GetLengths(double& l1, double& l2, double& l3)
{
    std::cout << "Введите три положительные длины окружностей: ";
    std::cin >> l1 >> l2 >> l3;
}
void PutAreas(double s1, double s2, double s3)
{
    std::cout << std::fixed << std::setprecision(6);
    std::cout << "S1 = " << s1 << std::endl;
    std::cout << "S2 = " << s2 << std::endl;
    std::cout << "S3 = " << s3 << std::endl;
}

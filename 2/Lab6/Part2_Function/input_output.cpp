#include <iostream>
void GetData(double& x, double& a, double& b, int& method)
{
    std::cout << "Введите x, a и b: " << std::endl;
    std::cin >> x >> a >> b;
    std::cout << "Способ вычисления (1 или 2): " << std::endl;
    std::cin >> method;
}
void PutResult(double result, int branch, int method)
{
    std::cout << "Способ: " << method << std::endl;
    std::cout << "Ветвь: " << branch << std::endl;
    std::cout << "s = " << result << std::endl;
}

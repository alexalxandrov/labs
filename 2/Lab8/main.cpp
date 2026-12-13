#include <iostream>
#include <iostream>
bool Get(int&);
int solve(int);
void Put(int);

int main()
{
    int n, result;
    if (!Get(n)) {
        std::cerr << "Не удалось прочитать целое n." << std::endl;
        return 1;
    }

    result = solve(n);
    Put(result);
    return 0;
}

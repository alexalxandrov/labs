#include <iostream>
#include <iostream>
constexpr int N_MAX = 100;
bool inputParameters(int&, int&, int&);
void fillArray(int[], int, int, int);
void printArray(const int[], int);
void analyzeArray(const int[], int);

int main()
{
    int N, a, b;
    int K[N_MAX];

    if (!inputParameters(N, a, b)) {
        std::cerr << "Не удалось прочитать параметры массива." << std::endl;
        return 1;
    }

    fillArray(K, N, a, b);
    printArray(K, N);
    analyzeArray(K, N);
    return 0;
}

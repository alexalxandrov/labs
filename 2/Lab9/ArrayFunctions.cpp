#include <cstdlib>
#include <iostream>
const int N_MAX = 100;
void FillArray(int k[], int n, int a, int b)
{
    std::srand(15);
    for (int i = 0; i < n; i++)
    {
        double value = a + (static_cast<double>(b) - a)
                           * std::rand() / RAND_MAX;
        k[i] = static_cast<int>(value);
    }
}
void AnalyzeArray(const int k[], int n)
{
    int leftMax[N_MAX];
    int rightMin[N_MAX];
    leftMax[0] = k[0];
    for (int i = 1; i < n; i++)
    {
        leftMax[i] = leftMax[i - 1];
        if (k[i] > leftMax[i])
            leftMax[i] = k[i];
    }
    rightMin[n - 1] = k[n - 1];
    for (int i = n - 2; i >= 0; i--)
    {
        rightMin[i] = rightMin[i + 1];
        if (k[i] < rightMin[i])
            rightMin[i] = k[i];
    }
    int saddleCount = 0;
    for (int i = 0; i < n; i++)
    {
        if (k[i] == leftMax[i] && k[i] == rightMin[i])
        {
            std::cout << "Седловая точка: K[" << i << "] = "
                      << k[i] << std::endl;
            saddleCount++;
        }
    }
    if (saddleCount == 0)
    {
        int best = 0;
        long long bestDeviation =
            std::abs(static_cast<long long>(k[0]) - leftMax[0]) +
            std::abs(static_cast<long long>(k[0]) - rightMin[0]);
        for (int i = 1; i < n; i++)
        {
            long long deviation =
                std::abs(static_cast<long long>(k[i]) - leftMax[i]) +
                std::abs(static_cast<long long>(k[i]) - rightMin[i]);
            if (deviation < bestDeviation)
            {
                bestDeviation = deviation;
                best = i;
            }
        }
        std::cout << "Седловых точек нет." << std::endl;
        std::cout << "Ближайший элемент: K[" << best << "] = "
                  << k[best] << std::endl;
        std::cout << "Сумма модулей отклонений: "
                  << bestDeviation << std::endl;
    }
    else
        std::cout << "Количество седловых точек: "
                  << saddleCount << std::endl;
}

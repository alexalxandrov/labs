#include <algorithm>
#include <iostream>
#include <random>
#include <algorithm>
#include <iostream>
#include <random>
constexpr int N_MAX = 100;

void fillArray(int K[], int N, int a, int b)
{
    if (K == nullptr || N < 1 || N > N_MAX || a > b) {
        std::cerr << "Невозможно заполнить массив: проверьте размер и границы." << std::endl;
        return;
    }

    std::mt19937 generator(15);
    std::uniform_int_distribution<int> distribution(a, b);
    for (int i = 0; i < N; i++) {
        K[i] = distribution(generator);
    }
}

void analyzeArray(const int K[], int N)
{
    if (K == nullptr || N < 1 || N > N_MAX) {
        std::cerr << "Невозможно обработать массив: неверный размер." << std::endl;
        return;
    }

    int leftMax[N_MAX];
    int rightMin[N_MAX];

    leftMax[0] = K[0];
    for (int i = 1; i < N; i++) {
        leftMax[i] = std::max(leftMax[i - 1], K[i]);
    }

    rightMin[N - 1] = K[N - 1];
    for (int i = N - 2; i >= 0; i--) {
        rightMin[i] = std::min(rightMin[i + 1], K[i]);
    }

    int count = 0;
    for (int i = 0; i < N; i++) {
        const long long deviation =
            static_cast<long long>(leftMax[i]) - static_cast<long long>(rightMin[i]);

        std::cout << "i=" << i << " K[i]=" << K[i] << " maxLeft=" << leftMax[i]
                  << " minRight=" << rightMin[i] << " отклонение=" << deviation << std::endl;

        if (K[i] == leftMax[i] && K[i] == rightMin[i]) {
            count++;
        }
    }

    if (count > 0) {
        std::cout << "Седловых точек: " << count << std::endl;
        for (int i = 0; i < N; i++) {
            if (K[i] == leftMax[i] && K[i] == rightMin[i]) {
                std::cout << "K[" << i << "] = " << K[i] << std::endl;
            }
        }
    } else {
        int bestIndex = 0;
        long long bestDeviation =
            static_cast<long long>(leftMax[0]) - static_cast<long long>(rightMin[0]);

        for (int i = 1; i < N; i++) {
            const long long deviation =
                static_cast<long long>(leftMax[i]) - static_cast<long long>(rightMin[i]);
            if (deviation < bestDeviation) {
                bestDeviation = deviation;
                bestIndex = i;
            }
        }

        std::cout << "Седловых точек нет." << std::endl;
        std::cout << "Ближайший элемент: K[" << bestIndex << "] = " << K[bestIndex] << std::endl;
        std::cout << "Суммарное отклонение: " << bestDeviation << std::endl;
    }
}

#include <iostream>
int Solve(int n)
{
    int i = 0;
    long long power = 1;
    while (power * 5 < n) {
        power *= 5;
        i++;
    }
    return i;
}

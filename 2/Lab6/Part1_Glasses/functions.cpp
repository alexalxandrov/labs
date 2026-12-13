#include <cmath>

bool Resh1(double x, double y)
{
    if ((x >= -2 && x <= -1 && y >= -0.5 && y <= 0.5) ||
        (x >= 1 && x <= 2 && y >= -0.5 && y <= 0.5) ||
        (x >= -1 && x <= 1 && y >= 0 &&
         std::fabs(x * x + y * y - 1) < 0.000001))
        return true;
    else
        return false;
}

bool Resh2(double x, double y)
{
    if (x >= -2)
    {
        if (x <= -1)
        {
            if (y >= -0.5)
            {
                if (y <= 0.5)
                    return true;
            }
        }
    }

    if (x >= 1)
    {
        if (x <= 2)
        {
            if (y >= -0.5)
            {
                if (y <= 0.5)
                    return true;
            }
        }
    }

    if (x >= -1)
    {
        if (x <= 1)
        {
            if (y >= 0)
            {
                if (std::fabs(x * x + y * y - 1) < 0.000001)
                    return true;
            }
        }
    }

    return false;
}

bool Resh3(double x, double y)
{
    return (x >= -2 && x <= -1 && y >= -0.5 && y <= 0.5) ||
           (x >= 1 && x <= 2 && y >= -0.5 && y <= 0.5) ||
           (x >= -1 && x <= 1 && y >= 0 &&
            std::fabs(x * x + y * y - 1) < 0.000001);
}

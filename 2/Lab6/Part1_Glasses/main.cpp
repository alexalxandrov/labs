bool GetXY(double&, double&);
void Put(bool, double, double, int);
bool Resh1(double, double);
bool Resh2(double, double);
bool Resh3(double, double);

int main()
{
    double x, y;
    if (!GetXY(x, y)) {
        return 1;
    }

    Put(Resh1(x, y), x, y, 1);
    Put(Resh2(x, y), x, y, 2);
    Put(Resh3(x, y), x, y, 3);
    return 0;
}

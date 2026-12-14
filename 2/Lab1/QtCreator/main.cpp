#include <QApplication>
#include <QLabel>
#include <QString>

int main(int argc, char *argv[])
{
    QApplication app(argc, argv);

    QLabel label(QString::fromUtf8(
        "Матвеев Олег Игоревич\nГруппа БКС-2604\nВариант 15\nHello, Qt!"));
    label.setAlignment(Qt::AlignCenter);
    label.resize(400, 250);
    label.setWindowTitle(QString::fromUtf8("LAB1_HELLO_QT"));
    label.show();

    return app.exec();
}

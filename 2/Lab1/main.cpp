// =======================================================
// Лабораторная работа №1
// GUI-приложение "Hello, Qt"
// =======================================================
#include <QApplication>
#include <QLabel>
#include <QString>

int main(int argc, char* argv[])
{
    QApplication app(argc, argv);
    QLabel label;
    label.setText(QString::fromUtf8("Матвеев О.И., группа БКС2604\nВариант 15\nHello, Qt!"));
    label.setAlignment(Qt::AlignCenter);
    label.resize(400, 250);
    label.setStyleSheet("font-size: 16px; font-weight: bold;");
    label.show();
    return app.exec();
}

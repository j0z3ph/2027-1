/**
 * @file herencia.cpp
 * @author Jose Luis Cruz (jlcruz@ipn.mx)
 * @brief Mi primer herencia
 * @version 0.1
 * @date 2026-12-03
 *
 * @copyright Copyright (c) 2026
 *
 */
#include <iostream>

using namespace std;

class Figura
{
protected:
    double base;
    double altura;

public:
    // Setters
    void setBase(double base) { this->base = base; }
    void setAltura(double altura) { this->altura = altura; }

    // Getters
    double getBase() { return this->base; }
    double getAltura() { return this->altura; }

    // Metodos
    virtual double area()
    {
        return 0.0;
    }
};

class Rectangulo : public Figura
{
public:
    double area() override
    {
        return this->base * this->altura;
    }
};

class Triangulo : public Figura
{
public:
    double area() override
    {
        return (this->base * this->altura) / 2.0;
    }
};

int main()
{
    Rectangulo r;
    r.setBase(2);
    r.setAltura(0.5);

    cout << r.area() << endl;

    Triangulo t;
    t.setBase(2);
    t.setAltura(0.8);

    cout << t.area() << endl;

    return 0;
}

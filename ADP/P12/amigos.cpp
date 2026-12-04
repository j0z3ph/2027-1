/**
 * @file amigos.cpp
 * @author Jose Luis Cruz (jlcruz@ipn.mx)
 * @brief Amigos
 * @version 0.1
 * @date 2026-12-03
 * 
 * @copyright Copyright (c) 2026
 * 
 */
#include<iostream>

using namespace std;

class Clase {
private:
int privado;
friend int chismoso(Clase c);

protected:
int protegido;

public:
Clase() {
    this->privado = 2;
    this->protegido = 7;
}



};


int chismoso(Clase c) {
    return c.privado;
} 


int main()
{
    Clase c;
    cout << chismoso(c) << endl;
    return 0;
}

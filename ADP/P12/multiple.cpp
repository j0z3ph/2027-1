/**
 * @file multiple.cpp
 * @author Jose Luis Cruz (jlcruz@ipn.mx)
 * @brief Herencia multiple
 * @version 0.1
 * @date 2026-12-03
 * 
 * @copyright Copyright (c) 2026
 * 
 */
#include <iostream>

using namespace std;

class Papa {
    public:

    void habla() {
        cout << "Voy por cigarros" << endl;
    }
};

class Mama {
    public:

    void habla() {
        cout << "Y si yo lo encuentro, que te hago?" << endl;
    }
};

class Amigo {
public:

    void habla() {
        cout << "Puedes contar conmigo" << endl;
    }
};

class Hije : public Mama, public Papa, public Amigo
{
};


int main()
{
    Hije h;

    h.Mama::habla();
    
    return 0;
}

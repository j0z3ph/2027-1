/**
 * @file agregar.cpp
 * @author Jose Luis Cruz (jlcruz@ipn.mx)
 * @brief Agregando cosas al archivo
 * @version 0.1
 * @date 2026-11-30
 * 
 * @copyright Copyright (c) 2026
 * 
 */
#include <iostream>
#include <fstream>

using namespace std;

int main()
{
    fstream archi("archi.txt", ios::app);

    if(!archi.is_open()) {
        cout << "Error" << endl;
        return 1;
    }
    
    archi << endl << "A todos!" << endl;

    archi.close();

    return 0;
}

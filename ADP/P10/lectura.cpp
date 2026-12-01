/**
 * @file lectura.cpp
 * @author Jose Luis Cruz (jlcruz@ipn.mx)
 * @brief Leyendo archivos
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
    ifstream archi("archi.txt");
    string cadena;
    
    if(!archi.is_open()) {
        cout << "Error" << endl;
        return 1;
    }

    archi >> cadena;

    cout << cadena;

    archi.close();

    return 0;
}

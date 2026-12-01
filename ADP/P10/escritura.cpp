/**
 * @file escritura.cpp
 * @author Jose Luis Cruz (jlcruz@ipn.mx)
 * @brief Escritura en un archivo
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
    ofstream archi("archi.txt");
    if(!archi.is_open()) {
        cout << "Error" << endl;
        return 1;
    }
    archi << "Hola" ;

    archi.close();
    
    return 0;
}

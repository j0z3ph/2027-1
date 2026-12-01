/**
 * @file plantillas1.cpp
 * @author Jose Luis Cruz (jlcruz@ipn.mx)
 * @brief Mi primer plantilla
 * @version 0.1
 * @date 2026-11-30
 * 
 * @copyright Copyright (c) 2026
 * 
 */
#include <iostream>

using namespace std;

template<typename T, typename D>
D suma(T a, D b) {
    return (D)(a + b);
}

// int suma(int a, int b) {
//     return a + b;
// }

// float suma(float a, float b) {
//     return a + b;
// }


int main()
{
    cout << suma<int, float>(5,6.5f) << endl;
    return 0;
}

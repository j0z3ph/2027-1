/**
 * @file plantillas2.cpp
 * @author Jose Luis Cruz (jlcruz@ipn.mx)
 * @brief Mi segunda plantilla, pero ahora
 * con clases
 * @version 0.1
 * @date 2026-11-30
 *
 * @copyright Copyright (c) 2026
 *
 */
#include <iostream>
#include <vector>
#include <string>

using namespace std;

template <typename T>
class Lista
{
private:
    T *_list;
    size_t _size;

public:
    Lista()
    {
        this->_list = nullptr;
        this->_size = 0;
    }

    ~Lista()
    {
        if (this->_list != nullptr)
        {
            delete[] this->_list;
        }
    }

    void agregar(T s)
    {
        if (this->_list == nullptr)
        {
            // Lista esta vacia
            this->_list = new T;
            this->_list[0] = s;
            this->_size++;
        }
        else
        {
            // Lista no vacia
            T *tmp = new T[this->_size + 1];
            memcpy(tmp, this->_list, sizeof(T) * this->_size);
            tmp[this->_size] = s;
            delete[] this->_list;
            this->_list = tmp;
            this->_size++;
        }
    }

    void imprime()
    {
        cout << "[ ";
        for (size_t i = 0; i < this->_size; i++)
        {
            cout << this->_list[i] << " ";
        }
        cout << "]" << endl;
    }
};

int main()
{
    Lista<char> lista;
    for (size_t i = 0; i < 256; i++)
    {
        lista.agregar(i);
    }

    lista.imprime();

    return 0;
}

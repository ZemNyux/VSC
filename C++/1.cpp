#include <iostream>
using namespace std;

int main();
{
    srand(time(0));
    rand();

    cout << rand() % 100; // random number between 0 and 99
    int x = rand() % 10;
}
#include "../../bits/stdc++.h"
using namespace std;

int main() {
  int N;
  cin >> N;

  int min = 65535;
  for ( int i = 0; i < N; i++ ) {
    int a, t = 0;
    cin >> a;

    while (1) {
      if ( a % 2 == 0 && a != 0 ) {
        t++;
        a /= 2;
      } else {
        break;
      }
    }

    if ( t < min ) min = t;
  }

  cout << min << endl;
}
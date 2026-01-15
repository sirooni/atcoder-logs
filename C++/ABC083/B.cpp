#include "../../bits/stdc++.h"
using namespace std;

int main() {
  int N, a, b;
  cin >> N >> a >> b;

  int s = 0;
  for ( int i = 1; i <= N; i++ ) {
    int x1 = i / 10000;
    int x2 = i % 10000 / 1000;
    int x3 = i % 1000 / 100;
    int x4 = i % 100 / 10;
    int x5 = i % 10;
    int x = x1 + x2 + x3 + x4 + x5;
    if ( a <= x && x <= b ) s += i;
  }

  cout << s << endl;
}
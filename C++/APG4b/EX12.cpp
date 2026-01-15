#include "../../bits/stdc++.h"
using namespace std;
 
int main() {
  string S;
  cin >> S;
 
  // ここにプログラムを追記
  int x = 1;
  for ( int i = 0; i < S.size()/2; i++ ) {
    if ( S.at(i*2+1) == '+' ) x++;
    else if ( S.at(i*2+1) == '-' ) x--;
  }
  cout << x << endl;
}
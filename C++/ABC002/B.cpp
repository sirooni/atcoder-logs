#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  string S;
  cin >> S;

  S.erase( remove( S.begin(), S.end(), 'a' ), S.end() );
  S.erase( remove( S.begin(), S.end(), 'i' ), S.end() );
  S.erase( remove( S.begin(), S.end(), 'u' ), S.end() );
  S.erase( remove( S.begin(), S.end(), 'e' ), S.end() );
  S.erase( remove( S.begin(), S.end(), 'o' ), S.end() );

  cout << S << endl;

  return 0;
}
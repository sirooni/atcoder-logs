#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  vector<int> A = { 1, 9, 7, 4 };
  vector<int> N(4);
  for ( int i = 0; i < 4; i++ ) {
    cin >> N.at(i);
  }

  bool flg;
  for ( int i = 0; i < A.size(); i++ ) {
    auto result = find( N.begin(), N.end(), A.at(i) );
    if ( result == N.end() ) {
      flg = false;
      break;
    } else {
      flg = true;
    }
  }

  if ( flg ) cout << "YES" << endl;
  else cout << "NO" << endl;

  return 0;
}
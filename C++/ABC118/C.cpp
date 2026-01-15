#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int N;
  cin >> N;
  
  vector<int> A(N);
  int m = INT_MAX;
  int n;
  bool f1 = true;
  bool f2 = true;
  for ( int i = 0; i < N; i++ ) {
    cin >> A.at(i);
    if ( i == 1 ) n = A.at(i);
    m = min( m, A.at(i) );
    f1 &= !(A.at(i) % 2);
    f2 &= n == A.at(i);
  }

  if ( f1 || f2 ) cout << m << endl;
  else cout << 1 << endl;

  return 0;
}
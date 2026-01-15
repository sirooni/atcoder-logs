#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int N, K;
  cin >> N >> K;

  long long A = 0;
  for ( int i = 0; i < N; i++ ) {
    long long s;
    cin >> s;
    A ^= s;
  }

  cout << A << endl;

  long long max = 0;
  for( int x = 0; x <= K; x++ ) {
    cout << x << ", " << (x^A) << endl;
    if ( x^A > max ) max = x^A;
  }

  cout << max << endl;

  return 0;
}
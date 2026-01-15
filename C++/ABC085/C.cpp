#include "../../bits/stdc++.h"
using namespace std;

int main() {
  int N, Y;
  cin >> N >> Y;

  bool b = false;
  for ( int i = 0; i <= N; i++ ) {
    for ( int j = 0; j <= N-i; j++ ) {
      for ( int k = 0; k <= N-i-j; k++ ) {
        if ( 10000*i + 5000*j + 1000*k == Y && i+j+k == N ) b = true;
        if (b) {
          cout << i << " " << j << " " << k << endl;
          break;
        }
      }
      if (b) break;
    }
    if (b) break;
  }
  if (!b) cout << "-1 -1 -1" << endl;
}
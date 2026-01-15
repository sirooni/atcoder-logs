#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int N;
  int left;
  int now;

  cin >> N;

  int ans = 0;
  for ( int i = 0; i < N; i++ ) {
    cin >> now;
    if ( i == 0 ) {
      ans += now;
    } else {
      int def = now - left;
      if ( def > 0 ) ans += def;
    }

    left = now;
  }

  cout << ans << endl;

  return 0;
}
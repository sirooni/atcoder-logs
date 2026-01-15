#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int N;
  cin >> N;
  float ans = 0;
  float rate = 380000;

  for ( int i = 0; i < N; i++ ) {
    float x;
    string u;
    cin >> x >> u;
    if ( u == "JPY" ) ans += x;
    else ans += x * rate;
  }

  cout << ans << endl;

  return 0;
}
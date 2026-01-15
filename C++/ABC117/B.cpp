#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int N;
  cin >> N;

  int sum = 0;
  int max = 0;
  for ( int i = 0; i < N; i++ ) {
    int x;
    cin >> x;
    if ( x > max ) {
      sum += max;
      max = x;
    } else {
      sum += x;
    }
  }

  if ( max < sum ) cout << "Yes" << endl;
  else cout << "No" << endl;

  return 0;
}
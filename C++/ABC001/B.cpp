#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int M, VV;
  double m;
  cin >> M;
  m = M / 1000.0;

  if ( M < 100 ) VV = 0;
  else if ( M <= 5000 ) VV = m * 10;
  else if ( M <= 30000 ) VV = m + 50;
  else if ( M <= 70000 ) VV = ( m - 30 ) / 5 + 80;
  else VV = 89;

  cout << setw(2) << setfill('0') << VV << endl;
}
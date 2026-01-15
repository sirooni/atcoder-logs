#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int xa, ya, xb, yb, xc, yc;
  cin >> xa >> ya >> xb >> yb >> xc >> yc;
  xb -= xa;
  xc -= xa;
  yb -= ya;
  yc -= ya;

  cout << abs( (float)(xb*yc-yb*xc) / 2.0 ) << endl;

  return 0;
}
#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  string S;
  cin >> S;
  int y, m, d;
  y = stoi(S.substr(0,4));
  m = stoi(S.substr(5,2));
  d = stoi(S.substr(8,2));

  if ( y < 2019 || ( y == 2019 && m < 4 ) || ( y == 2019 && m == 4 && d <= 30 ) )
    cout << "Heisei" << endl;
  else
    cout << "TBD" << endl;

  return 0;
}
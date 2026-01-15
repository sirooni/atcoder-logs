#include "../../bits/stdc++.h"
using namespace std;

int main() {
  vector<int> H(3);
  for ( int i = 0; i < 3; i++ ) cin >> H.at(i);
  sort( H.begin(), H.end() );
  cout << H.at(2) -  H.at(0) << endl;
}

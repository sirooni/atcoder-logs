#include "../../bits/stdc++.h"
using namespace std;
 
int main() {
  string S;
  cin >> S;
  
  int l = S.length();
  int min = INT_MAX;
  for ( int i = 0; i < l-2; i++ ) {
    int x = abs( 753 - atoi(S.substr(i,3).c_str()) );
    if ( x < min ) min = x;
  }

  cout << min << endl;
}
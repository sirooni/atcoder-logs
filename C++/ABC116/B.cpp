#include "../../bits/stdc++.h"
using namespace std;

int f(int n) {
  return n%2==0? n/2 : 3*n+1;
}

int main(void) {
  int s;
  cin >> s;

  vector<int> v;
  int i = 0;

  while (1) {
    if ( i == 0 ) {
      v.push_back(s);
      i++;
      continue;
    } else {
      v.push_back( f(v.at(i-1)) );
    }
    
    int j;
    bool flg = false;

    for ( j = 0; j < v.size()-1; j++ ) {
      flg = v.at(i) == v.at(j);
      if (flg) break;
    }
    if ( flg ) {
      cout << i+1 << endl;
      break;
    } else {
      i++;
    }
  }

  return 0;
}
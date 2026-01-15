#include "../../bits/stdc++.h"
using namespace std;

int main() {
  int N;
  cin >> N;

  int z = 0;
  vector<int> A;
  for ( int i = 0; i < N; i++ ) {
    int r;
    cin >> r;

    bool b = true;
    for ( int j = 0; j < A.size(); j++ ) {
      if ( r == A.at(j) ) b = false;
    }
    if ( b ) {
      z++;
      A.push_back(r);
    }
  }

  cout << z << endl;
}
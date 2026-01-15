#include "../../bits/stdc++.h"
using namespace std;

int main() {
  int N;
  cin >> N;

  vector<int> n = { 0, 0, 0, 0 };
  for ( int i = 0; i < N; i++ ) {
    char c;
    cin >> c;
    if ( c == '1' ) n.at(0)++;
    else if ( c == '2' ) n.at(1)++;
    else if ( c == '3' ) n.at(2)++;
    else n.at(3)++;
  }

  int max = 0;
  int min = 0;
  for ( int i = 1; i < n.size(); i++ ) {
    if ( n.at(i) > n.at(max) ) max = i;
    if ( n.at(i) < n.at(min) ) min = i;
  }

  cout << n.at(max) << " " << n.at(min) << endl;
}
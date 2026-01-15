#include "../../bits/stdc++.h"
using namespace std;

int main() {
  int N, M;
  cin >> N >> M;

  vector<vector<char>> R(N, vector<char>(N));
  for ( int i = 0; i < N; i++ ) {
    for ( int j = 0; j < N; j++ ) {
      R.at(i).at(j) = '-';
    }
  }

  for ( int i = 0; i < M; i++ ) {
    int a, b;
    cin >> a >> b;
    a--;
    b--;
    R.at(a).at(b) = 'o';
    R.at(b).at(a) = 'x';
  }

  for ( int i = 0; i < N; i++ ) {
    for ( int j = 0; j < N; j++ ) {
      cout << R.at(i).at(j);
      if ( j != N-1 ) cout << ' ';
    }
    cout << endl;
  }
}

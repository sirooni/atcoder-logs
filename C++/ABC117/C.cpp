#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int N, M;
  cin >> N >> M;

  if ( M == 1 ) {
    cout << 0 << endl;
    return 0;
  }

  vector<int> X(M);
  for ( int i = 0; i < M; i++ )
    cin >> X.at(i);

  sort( X.begin(), X.end() );

  vector<int> D(M-1);
  for ( int i = 0; i < M-1; i++ )
    D.at(i) = X.at(i+1) - X.at(i);
  sort( D.begin(), D.end() );

  int ans = X.at(M-1) - X.at(0);
  for ( int i = 0; i < N-1; i++ )
    if ( i <= M-2 ) ans -= D.at(M-2-i);

  cout << ans << endl;

  return 0;
}
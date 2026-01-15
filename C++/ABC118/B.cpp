#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int N, M;
  cin >> N >> M;

  vector<int> B(M);
  for ( int i = 0; i < M; i++ )
    B.at(i) = 0;

  for ( int i = 0; i < N; i++ ) {
    int K;
    cin >> K;
    for ( int j = 0; j < K; j++ ) {
      int a;
      cin >> a;
      B.at(a-1)++;
    }
  }

  int ans = 0;
  for ( int i = 0; i < M; i++ )
    ans += B.at(i) / N;

  cout << ans << endl;

  return 0;
}
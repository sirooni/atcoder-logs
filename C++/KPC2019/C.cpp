#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int N;
  cin >> N;

  vector<int> A(N);
  vector<int> B(N);
  vector<int> D(N);
  vector<int> DP;

  int sumA = 0;
  int sumB = 0;
  int sumM = 0;
  int numM = 0;

  for ( int i = 0; i < N; i++ ) {
    cin >> A.at(i);
    sumA += A.at(i);
  }
  for ( int i = 0; i < N; i++ ) {
    cin >> B.at(i);
    sumB += B.at(i);
  }

  if ( sumB > sumA ) {
    cout << -1 << endl;
    return 0;
  }

  for ( int i = 0; i < N; i++ ) {    
    D.at(i) = A.at(i) - B.at(i);
    if ( D.at(i) > 0 ) {
      DP.push_back( D.at(i) );
    } else if ( D.at(i) < 0 ) {
      sumM += D.at(i);
      numM++;
    }
  }

  if ( numM == 0 ) {
    cout << 0 << endl;
    return 0;
  }

  int ans = numM;
  sort( DP.begin(), DP.end(), greater<int>() );
  for ( int i = 0; i < DP.size(); i++ ) {
    sumM += DP.at(i);
    ans++;
    if( sumM >= 0 ) break;
  }

  cout << ans << endl;

  return 0;

}
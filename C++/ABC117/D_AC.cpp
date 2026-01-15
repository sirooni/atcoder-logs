#include "../../bits/stdc++.h"
using namespace std;
#define REP(i,a,n) for(int i=(a); i<(int)(n); i++)
#define rep(i,n) REP(i,0,n)
#define FOR(it,c) for(__typeof((c).begin()) it=(c).begin(); it!=(c).end(); ++it)
#define ALLOF(c) (c).begin(), (c).end()
typedef long long ll;
typedef unsigned long long ull;


int main(){
  int N;
  cin >> N;
  ll K;
  cin >> K;
  vector<ll> v;
  rep(i,N){
    ll a;
    cin >> a;
    v.push_back(a);
  }

  vector<int> cnt(63, 0);
  rep(i,N){
    ll a = v[i];
    int ii = 0;
    while(a > 0){
      if(a&1) cnt[ii]++;
      ii++;
      a >>= 1;
    }
  }

  ll X = 0;
  for(int i=62; i>=0; i--){
    int one = cnt[i];
    int zero = N - cnt[i];

    if(one <= zero){
      if(X + (1LL<<i) <= K) X += (1LL<<i);
    }
  }

  ll ret = 0;
  rep(i,N){
    ret += X ^ v[i];
  }

  cout << ret << endl;
  return 0;
}

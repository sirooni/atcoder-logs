#include "../bits/stdc++.h"
using namespace std;


int ModPow(int N, int R, int M) {
  if (R == 0) return 1;
  if (R%2 == 0) {
    int t = ModPow(N, R/2, M);
    return (t*t) % M;
  }
  return N * ModPow(N, R-1, M);
}

int main() {
  string S;
  long long int L;
  cin >> S;
  L = S.length();
  int* M = new int[L];

  int ans = 0;
  map<int, int> mp;
  mp[0] = 1;

  for (long long int i = 0; i < L; i++) {
    int x = stoi(S.substr(L-i-1, 1));
    M[i] = i==0? x : ((x*ModPow(10, i, 2019))%2019 + M[i-1])%2019;
    if (mp.count(M[i]) > 0) {
      ans += mp[M[i]];
      mp[M[i]]++;
    }
    else mp[M[i]] = 1;
  }

  cout << ans << endl;
}
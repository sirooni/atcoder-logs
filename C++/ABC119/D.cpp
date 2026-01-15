#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int A, B, Q;
  cin >> A >> B >> Q;
  vector<long long int> s(A), t(B), x(Q);
  for ( int i = 0; i < A; i++ ) cin >> s.at(i);
  for ( int i = 0; i < B; i++ ) cin >> t.at(i);
  for ( int i = 0; i < Q; i++ ) cin >> x.at(i);
  for ( int i = 0; i < Q; i++ ) {
    long long int sb[2] = { INT_MAX/2, -INT_MAX/2 };
    long long int tb[2] = { INT_MAX/2, -INT_MAX/2 };
    for ( int j = 0; j < Q; j++ ) {
      if ( j < A ) {  
        long long int sd = s.at(j) - x.at(i);
        if ( sd == 0 ) {
          sb[0] = sd;
          sb[1] = sd;
        }
        else if ( sd > 0 && sd < sb[0] ) sb[0] = sd;
        else if ( sd < 0 && sd > sb[1] ) sb[1] = sd;
      }
     
      if ( j < B ) {
        long long int td = t.at(j) - x.at(i);
        if ( td == 0 ) {
          tb[0] = td;
          tb[1] = td;
        }
        else if ( td > 0 && td < tb[0] ) tb[0] = td;
        else if ( td < 0 && td > tb[1] ) tb[1] = td;
      }
    }

    long longint ans, a, b, c, d;
    a = sb[0]>tb[0]?sb[0]:tb[0];
    b = abs(sb[1]<tb[1]?sb[1]:tb[1]);
    c = sb[0]<abs(tb[1])?2*sb[0]-tb[1]:sb[0]-2*tb[1];
    d = abs(sb[1])<tb[0]?tb[0]-2*sb[1]:2*tb[0]-sb[1];

    ans = a<b?a:b;
    ans = ans<c?ans:c;
    ans = ans<d?ans:d;

    cout << ans << endl;
  }

  return 0;
}
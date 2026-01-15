#include "../../bits/stdc++.h"
using namespace std;

int main() {
	int N;
	cin >> N;

  vector<int> A(N);
	for ( int i = 0; i < N; i++ ) cin >> A.at(i);

	int x = 1;
  int z = 0;
  while (1) {
  	int a = A.at(x-1);
  	z++;
  	if ( a == x ) {
  		z = -1;
  		break;
  	} else if ( a == 2 ) {
  		break;
  	}

  	A.at(x-1) = x;
  	x = a;
  }

  cout << z << endl;
}
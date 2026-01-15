#include "../../bits/stdc++.h"
using namespace std;

int main() {
	int N, M;
	vector<string> S;
	vector<int> t;

	cin >> N;
	for ( int i = 0; i < N; i++ ) {
		string s;
		cin >> s;

    int index = -1;
		for ( int j = 0; j < S.size(); j++ ) {
			if ( S.at(j) == s ) {
				index = j;
				break;
			}
		}

		if ( index == -1 ) {
			S.push_back(s);
			t.push_back(1);
		} else {
			t.at(index)++;
		}
	}

  cin >> M;
  for ( int i = 0; i < M; i++ ) {
  	string s;
  	cin >> s;

  	int index = -1;
  	for ( int j = 0; j < S.size(); j++ ) {
  		if ( S.at(j) == s ) {
  			index = j;
  			break;
  		}
  	}

  	if ( index == -1 ) {
  		S.push_back(s);
  		t.push_back(-1);
  	} else {
  		t.at(index)--;
  	}
  }

  int max = 0;
  for ( int i = 0; i < t.size(); i++ ) {
  	if ( t.at(i) > max ) max = t.at(i);
  }

  cout << max << endl;
}
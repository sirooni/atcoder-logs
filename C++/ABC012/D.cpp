#include "../bits/stdc++.h"
using namespace std;

int main(void) {

  const int INF = INT_MAX / 2 - 1;

  int N, M;
  int **dis;
  cin >> N >> M;

  dis = new int*[N];

  for (int i = 0; i < N; i++) {
    dis[i] = new int[N];
    for (int j = 0; j < N; j++) {
      if (i == j) dis[i][j] = 0;
      else dis[i][j] = INF;
    }
  }

  for (int i = 0; i < M; i++) {
    int a, b, c;
    cin >> a >> b >> c;
    dis[a-1][b-1] = c;
    dis[b-1][a-1] = c;
  }

  for (int k = 0; k < N; k++) {
    for (int i = 0; i < N; i++) {
      for (int j = 0; j < N; j++) dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j]);
    }
  }

  int p = INF;

  for (int i = 0; i < N; i++) {
    int t = 0;
    int *arr = dis[i];
    for (int j = 0; j < N; j++) t = max(t, arr[j]);
    p = min(p, t);
  }

  cout << p << endl;

  return 0;
}

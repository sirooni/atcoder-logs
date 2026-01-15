#include "../../bits/stdc++.h"
using namespace std;

int main(void) {
  int Deg, Dis;
  cin >> Deg >> Dis;

  string Dir;
  double v;
  int W;

  v = round( Dis / 6.0 ) / 10.0;

  if ( v <= 0.2 ) W = 0;
  else if ( v <= 1.5 ) W = 1;
  else if ( v <= 3.3 ) W = 2;
  else if ( v <= 5.4 ) W = 3;
  else if ( v <= 7.9 ) W = 4;
  else if ( v <= 10.7 ) W = 5;
  else if ( v <= 13.8 ) W = 6;
  else if ( v <= 17.1 ) W = 7;
  else if ( v <= 20.7 ) W = 8;
  else if ( v <= 24.4 ) W = 9;
  else if ( v <= 28.4 ) W = 10;
  else if ( v <= 32.6 ) W = 11;
  else W = 12;

  if ( W == 0 ) Dir = "C";
  else if ( Deg < 112.5 ) Dir = "N";
  else if ( Deg < 337.5 ) Dir = "NNE";
  else if ( Deg < 562.5 ) Dir = "NE";
  else if ( Deg < 787.5 ) Dir = "ENE";
  else if ( Deg < 1012.5 ) Dir = "E";
  else if ( Deg < 1237.5 ) Dir = "ESE";
  else if ( Deg < 1462.5 ) Dir = "SE";
  else if ( Deg < 1687.5 ) Dir = "SSE";
  else if ( Deg < 1912.5 ) Dir = "S";
  else if ( Deg < 2137.5 ) Dir = "SSW";
  else if ( Deg < 2362.5 ) Dir = "SW";
  else if ( Deg < 2587.5 ) Dir = "WSW";
  else if ( Deg < 2812.5 ) Dir = "W";
  else if ( Deg < 3037.5 ) Dir = "WNW";
  else if ( Deg < 3262.5 ) Dir = "NW";
  else if ( Deg < 3487.5 ) Dir = "NNW";
  else Dir = "N";

  cout << Dir << " " << W << endl;
}
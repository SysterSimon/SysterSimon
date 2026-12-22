"""Planar geared five-bar. A=hip, Q=servo, B=hock, C=guide pin, P=eccentric, D=wheel."""
from math import *
import numpy as np
A=np.array([0.,0.]);Q=np.array([0.,42.]);E=3.;L=114.25;phase=-102.45
def move(deg):
 a=radians(deg);t=radians(phase-(deg-40)*62/22)
 P=Q+E*np.array([cos(t),sin(t)])
 B=-85*np.array([cos(a),sin(a)])
 v=P-B;r=np.linalg.norm(v);u=v/r
 w=(17**2+r*r-L**2)/(2*r)
 if abs(w)>17:raise ValueError('utanför arbetsområdet')
 C=B+u*w+np.array([-u[1],u[0]])*sqrt(17**2-w*w)
 return np.array([A,P,B,C,B+(B-C)*5])

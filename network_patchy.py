from brian2 import *
from neuron_pyramidal import make_pyramidal
from neuron_interneuron import make_inter

defaultclock.dt = 0.06*ms
pyr = make_pyramidal(1024)
intr = make_inter(256)
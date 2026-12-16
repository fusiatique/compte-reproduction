from brian2 import *
from neuron_pyramidal import make_pyramidal

defaultclock.dt = 0.06*ms

pyr = make_pyramidal()

mon = StateMonitor(pyr, ['V_s', 'V_d'], record=0)
spikes = SpikeMonitor(pyr)

run(100*ms)
pyr.I_inj = 0.25*nA
run(500*ms)
pyr.I_inj = 0*nA
run(200*ms)

t = spikes.t
print('spikes during pulse: ', sum((t >= 100*ms) & (t < 600*ms)))

plot(mon.t/ms, mon.V_s[0]/mV, label='soma')
plot(mon.t/ms, mon.V_d[0]/mV, '--', label='dendrite')
xlabel('t (ms)'); ylabel('V (mV)'); legend(); show()
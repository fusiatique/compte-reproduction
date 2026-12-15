from brian2 import *
from neuron_pyramidal import eqs_pyr, C_m, A_s, A_d, g_sd

# default clock from paper
defaultclock.dt = 0.06*ms

pyr = NeuronGroup(1, eqs_pyr, method='rk4', threshold='V_s > 0*mV', refractory='V_s > 0*mV')
pyr.g_L = 0.0667*mS/cm**2
pyr.V_L = -60.95*mV
pyr.V_s = -76*mV
pyr.V_d = -76*mV

pyr.g_Na = 50*mS/cm**2
pyr.V_Na = 55*mV
pyr.phi_h = 4

pyr.g_K = 10.5*mS/cm**2
pyr.V_K = -100*mV
pyr.phi_n = 4

pyr.g_A = 1*mS/cm**2
pyr.g_KS = 0.576*mS/cm**2
pyr.g_NaP = 0.0686*mS/cm**2
pyr.g_AR = 0.0257*mS/cm**2
pyr.g_Ca = 0.43*mS/cm**2
pyr.V_Ca = 120*mV
pyr.g_KCa = 0.57*mS/cm**2
pyr.g_KNa = 1.33*mS/cm**2

pyr.Na = 9.5*mmolar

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
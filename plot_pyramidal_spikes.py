"""Inject a current step into the dendrite of a pyramidal cell; plot spikes and firing rate."""
from neuron_pyramidal import *
import numpy as np

I_step = 0.25*nA       # step used in Compte et al. (2003), who report ~22 Hz
settle = 2000*ms       # let the cell reach rest first (not plotted)
baseline = 100*ms
step = 500*ms
after = 200*ms

defaultclock.dt = 0.06*ms

# Single pyramidal cell with the same parameters as neuron_pyramidal_injection.py
pyramidal = NeuronGroup(1, eqs_pyr, method='rk4')
pyramidal.g_L = 0.0667*mS/cm**2
pyramidal.V_L = -60.95*mV
pyramidal.V_s = -76*mV
pyramidal.V_d = -76*mV

pyramidal.g_Na = 50*mS/cm**2
pyramidal.V_Na = 55*mV
pyramidal.phi_h = 4

pyramidal.g_K = 10.5*mS/cm**2
pyramidal.V_K = -100*mV
pyramidal.phi_n = 4

pyramidal.g_A = 1*mS/cm**2
pyramidal.g_KS = 0.576*mS/cm**2
pyramidal.g_NaP = 0.0686*mS/cm**2
pyramidal.g_AR = 0.0257*mS/cm**2
pyramidal.g_Ca = 0.43*mS/cm**2
pyramidal.V_Ca = 120*mV
pyramidal.g_KCa = 0.57*mS/cm**2
pyramidal.g_KNa = 1.33*mS/cm**2

pyramidal.Na = 9.5*mmolar

pyramidal.g_sd = 1.75*uS

net = Network(pyramidal)
net.run(settle)
monitor = StateMonitor(pyramidal, 'V_s', record=0)
net.add(monitor)

net.run(baseline)
pyramidal.I_inj = I_step   # injected into the dendrite, as in neuron_pyramidal_injection.py
net.run(step)
pyramidal.I_inj = 0*nA
net.run(after)

# Time relative to step onset
t = (monitor.t - settle - baseline)/ms
v = monitor.V_s[0]/mV

# A spike is an upward crossing of 0 mV
spikes = t[1:][(v[:-1] < 0) & (v[1:] >= 0)]
in_step = spikes[(spikes >= 0) & (spikes < step/ms)]
mean_rate = len(in_step)/(step/second)
inst_rate = 1000/np.diff(in_step)   # 1 / interval between spikes
print(f'{len(in_step)} spikes in {step/ms:.0f} ms -> {mean_rate:.1f} Hz')
print('Instantaneous rate (Hz):', np.round(inst_rate, 1))

color, grey = '#2a78d6', '#6b6b6b'
fig, (ax_v, ax_f, ax_i) = plt.subplots(
    3, 1, sharex=True, figsize=(9, 7), height_ratios=[3, 2, 1], layout='constrained')

ax_v.plot(t, v, color=color, lw=1.2)
ax_v.set_ylabel('Soma voltage (mV)')
ax_v.set_title(f'Pyramidal cell, {I_step/nA:g} nA step: {len(in_step)} spikes in '
               f'{step/ms:.0f} ms = {mean_rate:.0f} Hz', loc='left')

ax_f.plot(in_step[1:], inst_rate, 'o-', color=color, lw=2, ms=7)
ax_f.axhline(mean_rate, color=grey, lw=1, ls='--')
ax_f.annotate(f'mean {mean_rate:.0f} Hz', (1, mean_rate), xycoords=('axes fraction', 'data'),
              xytext=(-4, 4), textcoords='offset points', ha='right', color=grey)
ax_f.set_ylim(0, 1.15*max(inst_rate))
ax_f.set_ylabel('1 / spike interval (Hz)')

ax_i.plot(t, np.where((t >= 0) & (t < step/ms), I_step/nA, 0), color=grey, lw=2)
ax_i.set_ylabel('Injected (nA)')
ax_i.set_xlabel('Time from current onset (ms)')

for ax in (ax_v, ax_f, ax_i):
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(axis='y', color='#e6e6e6', lw=0.8)
    ax.set_axisbelow(True)
fig.align_ylabels()

fig.savefig('pyramidal_spikes.png', dpi=150)
plt.show()

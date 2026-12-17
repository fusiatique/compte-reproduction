"""Feedforward inhibition: interneurons firing suppress a pyramidal cell (Compte et al. 2003 synapses).

The pyramidal cells get a steady current throughout. In the middle window the interneurons are switched on
with their own current, so any change in pyramidal firing is caused by the inhibition. A second pyramidal cell
with identical parameters but no inhibitory input is the control (it accounts for the pyramidal cell's own adaptation).
"""
from brian2 import *
from interneuron import make_interneuron
from neuron_pyramidal import make_pyramidal

N_inh = 20            # interneurons converging on the pyramidal cell, one contact each at the paper's 4.15 nS
I_pyr = 0.1*nA        # steady drive to both pyramidal cells (weak, so the inhibition can matter)
I_inh = 0.25*nA       # drive to the interneurons while they are on (~75 Hz)
window = 500*ms       # before / interneurons on / after

defaultclock.dt = 0.06*ms

pyr = make_pyramidal(2)          # 0 = receives inhibition, 1 = control
pyr.V_L[1] = pyr.V_L[0]          # make the control identical to the inhibited cell
pyr.g_sd[1] = pyr.g_sd[0]

inh = make_interneuron(N_inh)

# I -> E: GABA_A onto the pyramidal soma (inhibitory synapses are somatic in the paper), V_syn = -70 mV
# ds/dt = alpha*f(V_pre) - s/tau with alpha = 1, tau = 10 ms; f is ~0 at rest and ~1 only near a presynaptic spike peak
I_to_E = Synapses(inh, pyr, method='rk4', model='''
g_GABA : siemens
f = 1/(1 + exp(-(V_pre/mV - 20)/2)) : 1
ds_GABA/dt = 1*f/ms - s_GABA/(10*ms) : 1 (clock-driven)
I_syns_post = g_GABA*s_GABA*(V_s_post - (-70*mV)) : amp (summed)
''')
I_to_E.connect(j='0')            # every interneuron contacts pyramidal cell 0 only
I_to_E.g_GABA = 4.15*nS

mon_pyr = StateMonitor(pyr, 'V_s', record=True)
mon_inh = StateMonitor(inh, 'V', record=0)
mon_syn = StateMonitor(I_to_E, 's_GABA', record=True)
spikes_pyr = SpikeMonitor(pyr)

pyr.I_inj = I_pyr                # into the dendrite, as in neuron_pyramidal_injection.py
run(window)
inh.I_inj = I_inh
run(window)
inh.I_inj = 0*nA
run(window)


def rates(i):
    """Firing rate (Hz) of pyramidal cell i in each of the three windows."""
    t = spikes_pyr.spike_trains()[i]
    return [float(np.sum((t >= k*window) & (t < (k + 1)*window))/(window/second)) for k in range(3)]


r_inh, r_ctl = rates(0), rates(1)
print('inhibited pyramidal (Hz) before / during / after:', r_inh)
print('control pyramidal   (Hz) before / during / after:', r_ctl)

# Plot: pyramidal blue, control grey, interneurons orange; the interneuron window is shaded
blue, orange, grey = '#257de0', '#f47230', '#666666'
t = mon_pyr.t/ms
on, off = window/ms, 2*window/ms
g_total = 4.15*np.sum(mon_syn.s_GABA, axis=0)          # nS, all contacts onto pyramidal cell 0

fig, (ax_i, ax_g, ax_p, ax_c) = plt.subplots(
    4, 1, sharex=True, figsize=(10, 8), height_ratios=[2, 1.5, 3, 3], layout='constrained')

ax_i.plot(t, mon_inh.V[0]/mV, color=orange, lw=0.8)
ax_i.set_ylabel('Interneuron\nV (mV)')
ax_i.set_title(f'{N_inh} interneurons switched on ({I_inh/nA:g} nA) inhibit a pyramidal cell '
               f'driven by {I_pyr/nA:g} nA (one interneuron shown)', loc='left')

ax_g.plot(t, g_total, color=orange, lw=1)
ax_g.set_ylabel('Inhibitory\nconductance (nS)')

fmt = lambda r: ' → '.join(f'{x:.0f}' for x in r)
ax_p.plot(t, mon_pyr.V_s[0]/mV, color=blue, lw=1)
ax_p.set_ylabel('Pyramidal soma\nV (mV)')
ax_p.set_title(f'Inhibited pyramidal cell: {fmt(r_inh)} Hz', loc='left', fontsize=10)

ax_c.plot(t, mon_pyr.V_s[1]/mV, color=grey, lw=1)
ax_c.set_ylabel('Control pyramidal\nV (mV)')
ax_c.set_title(f'Control (same cell, no inhibition): {fmt(r_ctl)} Hz', loc='left', fontsize=10)
ax_c.set_xlabel('Time (ms)')

for ax in (ax_i, ax_g, ax_p, ax_c):
    ax.axvspan(on, off, color=orange, alpha=0.08, lw=0)
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(axis='y', color='#e6e6e6', lw=0.8)
    ax.set_axisbelow(True)
fig.align_ylabels()

fig.savefig('I_E_interaction.png', dpi=150)
plt.show()

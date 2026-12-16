from brian2 import *
from neuron_pyramidal import make_pyramidal
from neuron_interneuron import make_inter
from connectivity_patchy import positions, build_connections

defaultclock.dt = 0.06*ms
NE, NI = 1024, 256
L = 5000.0

pyr = make_pyramidal(NE)
intr = make_inter(NI)

rng = np.random.default_rng(1)
xe, xi = positions(NE, L), positions(NI, L)
x_pool = np.concatenate([xe, xi])
pre_E, post_E = build_connections(xe, np.arange(NE), x_pool, 250.0, rng, 20, 5, 1000.0, 0.1)
pre_I, post_I = build_connections(xi, NE + np.arange(NI), x_pool, 125.0, rng, 20, 5, None, 0.0)
to_pyr = post_E < NE
EE_pre, EE_post = pre_E[to_pyr],  post_E[to_pyr]
EI_pre, EI_post = pre_E[~to_pyr], post_E[~to_pyr] - NE
to_pyr = post_I < NE
IE_pre, IE_post = pre_I[to_pyr],  post_I[to_pyr]
II_pre, II_post = pre_I[~to_pyr], post_I[~to_pyr] - NE

S_EE_AMPA = Synapses(pyr, pyr, model='''w : siemens
                                        g_AMPA_post = w*s_AMPA_pre : siemens (summed)''')
S_EE_AMPA.connect(i=EE_pre, j=EE_post)
S_EE_AMPA.w = 5.4*nS

S_EI_AMPA = Synapses(pyr, intr, model='''w : siemens
                                         g_AMPA_post = w*s_AMPA_pre : siemens (summed)''')
S_EI_AMPA.connect(i=EI_pre, j=EI_post)
S_EI_AMPA.w = 2.25*nS

S_EE_NMDA = Synapses(pyr, pyr, model='''w : siemens
                                        g_NMDA_post = w*s_NMDA_pre : siemens (summed)''')
S_EE_NMDA.connect(i=EE_pre, j=EE_post)
S_EE_NMDA.w = 0.9*nS

S_EI_NMDA = Synapses(pyr, intr, model='''w : siemens
                                         g_NMDA_post = w*s_NMDA_pre : siemens (summed)''')
S_EI_NMDA.connect(i=EI_pre, j=EI_post)
S_EI_NMDA.w = 0.5*nS

S_IE = Synapses(intr, pyr, model='''w : siemens
                                    g_GABA_post = w*s_GABA_pre : siemens (summed)''')
S_IE.connect(i=IE_pre, j=IE_post)
S_IE.w = 4.15*nS

S_II = Synapses(intr, intr, model='''w : siemens
                                     g_GABA_post = w*s_GABA_pre : siemens (summed)''')
S_II.connect(i=II_pre, j=II_post)
S_II.w = 0.165*nS

spk_pyr = SpikeMonitor(pyr)

run(1*second)

t = spk_pyr.t

plot(spk_pyr.t/ms, spk_pyr.i, '.k'); show()
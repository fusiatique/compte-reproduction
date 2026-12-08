from brian2 import *
C_m = 1*uF/cm**2
A_s = 0.015*mm**2
A_d = 0.035*mm**2
G.g_sd = 1.75*uS

eqs = '''
dV_s/dt = (-A_s*(I_L + I_Na + I_K + I_A + I_KS + I_KNa) - I_syns - g_sd*(V_s - V_d))/(C_m * A_s) : volt
dV_d/dt = (-A_d*(I_Ca + I_KCa + I_NaP + I_AR) - I_synd - g_sd*(V_d - V_s))/(C_m * A_d) : volt

C_m  : farad/meter**2
A_s  : meter**2
A_d  : meter**2
g_sd : siemens

I_L   : amp/meter**2
I_Na  : amp/meter**2
I_K   : amp/meter**2
I_A   : amp/meter**2
I_KS  : amp/meter**2
I_KNa : amp/meter**2
I_Ca  : amp/meter**2
I_KCa : amp/meter**2
I_NaP : amp/meter**2
I_AR  : amp/meter**2
I_syns : amp
I_synd : amp
'''

G = NeuronGroup(1, eqs, method='exponential_euler')

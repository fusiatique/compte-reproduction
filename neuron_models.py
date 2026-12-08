from brian2 import *
C_m = 1*uF/cm**2
A_s = 0.015*mm**2
A_d = 0.035*mm**2
A_i = 0.02*mm**2
g_sd = 1.75*uS

eqs_pyr = '''
dV_s/dt = (-A_s*(I_L + I_Na + I_K + I_A + I_KS + I_KNa) - I_syns - g_sd*(V_s - V_d))/(C_m * A_s) : volt
dV_d/dt = (-A_d*(I_Ca + I_KCa + I_NaP + I_AR) - I_synd - g_sd*(V_d - V_s))/(C_m * A_d) : volt

I_L = g_L*(V - V_L)   : amp/meter**2
I_Na   : amp/meter**2
I_K    : amp/meter**2
I_A    : amp/meter**2
I_KS   : amp/meter**2
I_KNa  : amp/meter**2
I_Ca   : amp/meter**2
I_KCa  : amp/meter**2
I_NaP  : amp/meter**2
I_AR   : amp/meter**2
I_syns : amp
I_synd : amp

g_L    : siemens/meter**2
V_L    : volt
'''

eqs_int = '''
dV_i/dt = (-A_i*(I_L + I_Na + I_K))/(C_m * A_i) : volt

I_L    : amp
I_Na   : amp
I_K    : amp
'''

pyramidal = NeuronGroup(1024, eqs_pyr, method='exponential_euler')

pyramidal.g_L = '0.0667*mS/cm**2 + 0.0067*mS/cm**2*randn()'
pyramidal.V_L = '-60.95*mV + 0.3*mV*randn()'

from brian2 import *
A_i = 0.02 * mm2
C_m = 1 * uF / cm2
psi_h = 1
psi_n = 1


eqs_int = '''
dV/dt = (-A_i * (I_L + I_Na + I_K) - I_syn_i + I_app) / (A_i * C_m) : volt

I_L = g_L * (V - V_L) : amp/meter**2
g_L: siemens/meter**2
V_L: volt

I_Na = g_Na * m ** 3 * h * (V - V_Na) : amp/meter**2
g_Na : siemens/meter**2
V_Na : volt

I_K = g_K * n ** 4 * (V - V_K) : amp/meter**2
g_K : siemens/meter**2
V_K : volt

m = alpha_m / (alpha_m + beta_m) : 1
dh/dt = psi_h * (alpha_h * (1 - h) - beta_h * h) : 1
dn/dt = psi_n * (alpha_n * (1 - n) - beta_n * n) : 1

alpha_m = 0.5 * (V/mV + 35) / (1 - exp(-(V/mV + 35) / 10)) / ms : Hz
beta_m = 20 * exp(-(V/mV + 60) / 18) / ms : Hz

alpha_h = 0.35 * exp(-(V/mV + 58) / 20) / ms : Hz
beta_h = 5 / (1 + exp(-(V/mV + 28) / 10)) / ms : Hz

alpha_n = 0.05 * (V/mV + 34) / (1 - exp(-(V/mV + 34) / 10)) / ms : Hz
beta_n = 0.625 * exp(-(V/mV + 44) / 80) / ms : Hz

I_syn_i = (g_AMPA + g_NMDA)*(V - 0*mV) + g_GABA*(V + 70*mV) : amp
g_AMPA : siemens
g_NMDA : siemens
g_GABA : siemens
ds_GABA/dt = (1/ms)/(1 + exp(-(V - 20*mV)/(2*mV))) - s_GABA/(10*ms) : 1

I_app: amp
'''

def make_inter(N):
    intr = NeuronGroup(N, eqs_int, method='rk4', threshold='V > 0*mV', refractory='V > 0*mV',
                       namespace={'A_i': A_i, 'C_m': C_m, 'psi_h': psi_h, 'psi_n': psi_n})

    intr.g_L = '(0.1025 + 0.0025*randn())*mS/cm**2'
    intr.V_L = '(-63.8 + 0.15*randn())*mV'
    intr.g_Na = 35 * mS / cm2
    intr.V_Na = 55 * mV
    intr.g_K = 9 * mS / cm2
    intr.V_K = -90 * mV

    intr.V = -65 * mV
    intr.h = 'alpha_h/(alpha_h + beta_h)'
    intr.n = 'alpha_n/(alpha_n + beta_n)'

    return intr
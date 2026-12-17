from brian2 import *

# questions
# 1. depolarising current here is I_inj, which wouldn't be present for the main network
# 2. why in the paper do they report some uncertainty on g_L for interneurons? why not for the others?
# 3. why is steady state used for m but rapid activation used for n and h?

C_m = 1*uF/cm**2
A_i = 0.02*mm**2

eqs_int = '''
dV/dt = (-A_i*(I_L + I_Na + I_K) - I_syn_i + I_inj)/(A_i*C_m) : volt

I_L = g_L*(V - V_L) : amp/meter**2
g_L : siemens/meter**2
V_L : volt

I_Na = g_Na*m**3*h*(V - V_Na) : amp/meter**2
g_Na : siemens/meter**2
m = alpha_m/(alpha_m + beta_m) : 1
alpha_m = 0.5*(V/mV + 35)/(1 - exp(-(V/mV + 35)/10))/ms : Hz
beta_m = 20*exp(-(V/mV + 60)/18)/ms : Hz
dh/dt = psi_h*(alpha_h*(1 - h) - beta_h*h) : 1
psi_h : 1
alpha_h = 0.35*exp(-(V/mV + 58)/20)/ms : Hz
beta_h = 5/(1 + exp(-(V/mV + 28)/10))/ms : Hz
V_Na : volt

I_K = g_K*n**4*(V - V_K) : amp/meter**2
g_K : siemens/meter**2
dn/dt = psi_n*(alpha_n*(1 - n) - beta_n*n) : 1
psi_n : 1
alpha_n = 0.05*(V/mV + 34)/(1 - exp(-(V/mV + 34)/10))/ms : Hz
beta_n = 0.625*exp(-(V/mV + 44)/80)/ms : Hz
V_K : volt

I_syn_i : amp

I_inj : amp
'''


def make_interneuron(N=1):
    """Create N interneurons with the parameters from Compte et al. (2003)."""
    inh = NeuronGroup(N, eqs_int, method='rk4', threshold='V > 0*mV', refractory='V > 0*mV',
                      namespace={'C_m': C_m, 'A_i': A_i})  # constants travel with the group
    # the paper's ± is the standard deviation of a cell-to-cell random variation
    inh.g_L = '(0.1025 + 0.0025*randn())*mS/cm**2'
    inh.V_L = '(-63.8 + 0.15*randn())*mV'
    inh.V = -65*mV

    inh.g_Na = 35*mS/cm**2
    inh.V_Na = 55*mV
    inh.psi_h = 1   # follow main paper's parameter setting, not Wang's

    inh.g_K = 9*mS/cm**2
    inh.V_K = -90*mV
    inh.psi_n = 1

    # start h and n at their steady state values
    inh.h = inh.alpha_h/(inh.alpha_h + inh.beta_h)
    inh.n = inh.alpha_n/(inh.alpha_n + inh.beta_n)
    return inh

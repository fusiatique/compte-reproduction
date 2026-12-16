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

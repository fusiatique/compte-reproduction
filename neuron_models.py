from brian2 import *
C_m = 1*uF/cm**2
A_s = 0.015*mm**2
A_d = 0.035*mm**2
A_i = 0.02*mm**2
g_sd = 1.75*uS

eqs_pyr = '''
dV_s/dt = (-A_s*(I_L + I_Na + I_K + I_A + I_KS + I_KNa) - I_syns - g_sd*(V_s - V_d))/(C_m * A_s) : volt
dV_d/dt = (-A_d*(I_Ca + I_KCa + I_NaP + I_AR) - I_synd - g_sd*(V_d - V_s))/(C_m * A_d) : volt

I_L = g_L*(V_s - V_L)   : amp/meter**2


I_Na = g_Na*m_Na_inf**3*h_Na*(V_s - V_Na) : amp/meter**2
g_Na : siemens/meter**2
V_Na : volt
m_Na_inf = alpha_mNa/(alpha_mNa + beta_mNa) : 1
alpha_mNa = 1/exprel(-(V_s/mV + 33)/10)/ms : Hz
beta_mNa  = 4*exp(-(V_s/mV + 53.7)/12)/ms : Hz
dh_Na/dt = Na_phi*(alpha_hNa*(1 - h_Na) - beta_hNa*h_Na) : 1
alpha_hNa = 0.07*exp(-(V_s/mV + 50)/10)/ms : Hz
beta_hNa = 1/(1 + exp(-(V_s/mV + 20)/10))/ms : Hz
Na_phi : 1


I_K = g_K*n_K**4*(V_s - V_K) : amp/meter**2
g_K : siemens/meter**2
V_K : volt
dn_K/dt = K_phi*(alpha_nK*(1 - n_K) - beta_nK*n_K) : 1
alpha_nK = 0.1/exprel(-(V_s/mV + 34)/10)/ms : Hz
beta_nK = 0.125*exp(-(V_s/mV + 44)/25)/ms : Hz
K_phi : 1


I_A = g_A*m_A_inf**3*h_A*(V_s - V_K)   : amp/meter**2
g_A : siemens/meter**2
m_A_inf = 1/(1 + exp(-(V_s/mV + 50)/20))  : 1
h_A_inf = 1/(1 + exp((V_s/mV + 80)/6)) : 1
dh_A/dt = (h_A_inf - h_A)/(15*ms) : 1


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

I_L = g_L*(V_i - V_L) : amp/meter**2
I_Na   : amp/meter**2
I_K    : amp/meter**2

g_L    : siemens/meter**2
V_L    : volt
'''

pyramidal = NeuronGroup(1024, eqs_pyr, method='exponential_euler')

pyramidal.g_L = '0.0667*mS/cm**2 + 0.0067*mS/cm**2*randn()'
pyramidal.V_L = '-60.95*mV + 0.3*mV*randn()'

pyramidal.g_Na = '50*mS/cm**2'
pyramidal.V_Na = '55*mV'
pyramidal.Na_phi = '4'

pyramidal.g_K = '10.5*mS/cm**2'
pyramidal.V_K = '-100*mV'
pyramidal.K_phi = '4'

pyramidal.g_A = '1*mS/cm**2'

inter = NeuronGroup(256, eqs_int, method='exponential_euler')
inter.g_L = '0.1025*mS/cm**2 + 0.0025*mS/cm**2*randn()'
inter.V_L = '-63.8*mV + 0.15*mV*randn()'

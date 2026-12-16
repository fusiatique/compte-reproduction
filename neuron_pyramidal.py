from brian2 import *
C_m = 1*uF/cm**2
A_s = 0.015*mm**2
A_d = 0.035*mm**2

eqs_pyr = '''
dV_s/dt = (-A_s*(I_L + I_Na + I_K + I_A + I_KS + I_KNa) - I_syns - g_sd*(V_s - V_d))/(C_m * A_s) : volt
dV_d/dt = (-A_d*(I_Ca + I_KCa + I_NaP + I_AR) - I_synd - g_sd*(V_d - V_s) + I_inj)/(C_m * A_d) : volt


I_L = g_L*(V_s - V_L)   : amp/meter**2
g_L    : siemens/meter**2
V_L    : volt

I_Na = g_Na*m_inf_Na**3*h_Na*(V_s - V_Na)   : amp/meter**2
g_Na : siemens/meter**2
m_inf_Na = alpha_m_Na/(alpha_m_Na + beta_m_Na) : 1
alpha_m_Na = 1/exprel(-(V_s + 33*mV)/(10*mV))/ms : Hz
beta_m_Na = 4*exp(-(V_s + 53.7*mV)/(12*mV))/ms : Hz
dh_Na/dt = phi_h*(alpha_h_Na*(1 - h_Na) - beta_h_Na*h_Na) : 1
phi_h : 1
alpha_h_Na = 0.07*exp(-(V_s + 50*mV)/(10*mV))/ms : Hz
beta_h_Na = 1/(1 + exp(-(V_s + 20*mV)/(10*mV)))/ms : Hz
V_Na: volt

I_K = g_K*n_K**4*(V_s - V_K)   : amp/meter**2
g_K : siemens/meter**2
dn_K/dt = phi_n*(alpha_n_K*(1 - n_K) - beta_n_K*n_K) : 1
phi_n : 1
alpha_n_K = 0.1/exprel(-(V_s + 34*mV)/(10*mV))/ms : Hz
beta_n_K = 0.125*exp(-(V_s + 44*mV)/(25*mV))/ms : Hz
V_K : volt

I_A = g_A*m_inf_A**3*h_A*(V_s - V_K)   : amp/meter**2
g_A : siemens/meter**2
m_inf_A = 1/(1 + exp(-(V_s + 50*mV)/(20*mV))) : 1
dh_A/dt = (h_inf_A - h_A)/(15*ms) : 1
h_inf_A = 1/(1 + exp((V_s + 80*mV)/(6*mV))) : 1

I_KS = g_KS*m_KS*(V_s - V_K)  : amp/meter**2
g_KS : siemens/meter**2
dm_KS/dt = (m_inf_KS - m_KS)/tau_KS : 1
m_inf_KS = 1/(1 + exp(-(V_s + 34*mV)/(6.5*mV))) : 1
tau_KS = 8*ms/(exp(-(V_s + 55*mV)/(30*mV)) + exp((V_s + 55*mV)/(30*mV))) : second

I_KNa = g_KNa*w_inf_KNa*(V_s - V_K)  : amp/meter**2
g_KNa : siemens/meter**2
w_inf_KNa= 0.37/(1 + (38.7*mmolar/Na)**3.5) : 1
dNa/dt = -(0.01*mmolar/(nA*ms))*(A_s*I_Na + A_d*I_NaP) - (0.018*mmolar/ms)*(Na**3/(Na**3 + (15*mmolar)**3) - (9.5*mmolar)**3/((9.5*mmolar)**3 + (15*mmolar)**3)) : mole/meter**3

I_Ca = g_Ca*m_inf_Ca**2*(V_d - V_Ca)   : amp/meter**2
g_Ca : siemens/meter**2
m_inf_Ca = 1/(1 + exp(-(V_d + 20*mV)/(9*mV))) : 1
V_Ca : volt
dCa/dt = -(0.005*umolar/(nA*ms))*A_d*I_Ca - Ca/(150*ms) : mole/meter**3

I_KCa = g_KCa*Ca/(Ca + 30*umolar)*(V_d - V_K)  : amp/meter**2
g_KCa : siemens/meter**2

I_NaP = g_NaP*m_inf_NaP**3*(V_d - V_Na)   : amp/meter**2
g_NaP : siemens/meter**2
m_inf_NaP = 1/(1 + exp(-(V_d + 55.7*mV)/(7.7*mV))) : 1

I_AR = g_AR*h_inf_AR*(V_d - V_K)   : amp/meter**2
g_AR : siemens/meter**2
h_inf_AR = 1/(1 + exp((V_d + 75*mV)/(4*mV))) : 1

I_syns = g_GABA*(V_s + 70*mV) : amp
g_GABA : siemens

I_synd = (g_AMPA + g_NMDA)*(V_d - 0*mV) : amp
g_AMPA : siemens
g_NMDA : siemens
ds_AMPA/dt = (3.48/ms)/(1 + exp(-(V_s - 20*mV)/(2*mV))) - s_AMPA/(2*ms) : 1
ds_NMDA/dt = (0.5/ms)*x_NMDA*(1 - s_NMDA) - s_NMDA/(100*ms) : 1
dx_NMDA/dt = (3.48/ms)/(1 + exp(-(V_s - 20*mV)/(2*mV))) - x_NMDA/(2*ms) : 1

g_sd : siemens

I_inj : amp
'''

def make_pyramidal(N):
    pyr = NeuronGroup(N, eqs_pyr, method='rk4', threshold='V_s > 0*mV', refractory='V_s > 0*mV',
                      namespace={'C_m': C_m, 'A_s': A_s, 'A_d': A_d})

    pyr.g_L = '0.0667*mS/cm**2 + 0.0067*mS/cm**2*randn()'
    pyr.V_L = '-60.95*mV + 0.3*mV*randn()'
    pyr.g_sd = '1.75*uS + 0.1*uS*randn()'
    pyr.h_Na = 'alpha_h_Na/(alpha_h_Na + beta_h_Na)'
    pyr.n_K = 'alpha_n_K/(alpha_n_K + beta_n_K)'
    pyr.h_A = 'h_inf_A'
    pyr.m_KS = 'm_inf_KS'

    pyr.V_s = -76 * mV
    pyr.V_d = -76 * mV

    pyr.g_Na = 50 * mS / cm ** 2
    pyr.V_Na = 55 * mV
    pyr.phi_h = 4

    pyr.g_K = 10.5 * mS / cm ** 2
    pyr.V_K = -100 * mV
    pyr.phi_n = 4

    pyr.g_A = 1 * mS / cm ** 2
    pyr.g_KS = 0.576 * mS / cm ** 2
    pyr.g_NaP = 0.0686 * mS / cm ** 2
    pyr.g_AR = 0.0257 * mS / cm ** 2
    pyr.g_Ca = 0.43 * mS / cm ** 2
    pyr.V_Ca = 120 * mV
    pyr.g_KCa = 0.57 * mS / cm ** 2
    pyr.g_KNa = 1.33 * mS / cm ** 2

    pyr.Na = 9.5 * mmolar

    return pyr
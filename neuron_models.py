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


I_KS = g_KS*m_KS*(V_s - V_K) : amp/meter**2
g_KS : siemens/meter**2
m_KS_inf = 1/(1 + exp(-(V_s/mV + 34)/6.5)) : 1
tau_KS = 8*ms/(exp(-(V_s/mV + 55)/30) + exp((V_s/mV + 55)/30)) : second
dm_KS/dt = (m_KS_inf - m_KS)/tau_KS : 1


I_KNa = g_KNa*w_KNa*(V_s - V_K) : amp/meter**2
g_KNa : siemens/meter**2
w_KNa = 0.37/(1 + (38.7*mmolar/Na_i)**3.5) : 1
dNa_i/dt = -alpha_Na*(A_s*I_Na + A_d*I_NaP) - R_pump*(Na_i**3/(Na_i**3 + (15*mmolar)**3) - Na_eq**3/(Na_eq**3 + (15*mmolar)**3)) : mmolar
alpha_Na : mmolar/amp/second
R_pump : mmolar/second
Na_eq : mmolar


I_Ca = g_Ca*m_Ca_inf**2*(V_d - V_Ca) : amp/meter**2
g_Ca : siemens/meter**2
V_Ca : volt
m_Ca_inf = 1/(1 + exp(-(V_d/mV + 20)/9)) : 1
dCa_i/dt = -alpha_Ca*A_d*I_Ca - Ca_i/tau_Ca : mmolar
alpha_Ca : mmolar/amp/second
tau_Ca : second


I_KCa = g_KCa*Ca_i/(Ca_i + K_D)*(V_d - V_K) : amp/meter**2
g_KCa : siemens/meter**2
K_D : mmolar


I_NaP = g_NaP*m_NaP_inf**3*(V_d - V_Na) : amp/meter**2
g_NaP : siemens/meter**2
m_NaP_inf = 1/(1 + exp(-(V_d/mV + 55.7)/7.7)) : 1


I_AR = g_AR*h_AR_inf*(V_d - V_K) : amp/meter**2
g_AR : siemens/meter**2
h_AR_inf = 1/(1 + exp((V_d/mV + 75)/4)) : 1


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

# rk4 instead of exponential_euler: the Na-K pump term in dNa_i/dt is not
# (conditionally) linear in Na_i, which exponential_euler cannot handle.
pyramidal = NeuronGroup(1024, eqs_pyr, method='rk4')

pyramidal.g_L = '0.0667*mS/cm**2 + 0.0067*mS/cm**2*randn()'
pyramidal.V_L = '-60.95*mV + 0.3*mV*randn()'

pyramidal.g_Na = '50*mS/cm**2'
pyramidal.V_Na = '55*mV'
pyramidal.Na_phi = '4'

pyramidal.g_K = '10.5*mS/cm**2'
pyramidal.V_K = '-100*mV'
pyramidal.K_phi = '4'

pyramidal.g_A = '1*mS/cm**2'

pyramidal.g_KS = '0.576*mS/cm**2'

pyramidal.g_KNa = '1.33*mS/cm**2'
pyramidal.alpha_Na = '0.01*mmolar/(nA*ms)'
pyramidal.R_pump = '0.018*mmolar/ms'
pyramidal.Na_eq = '9.5*mmolar'
pyramidal.Na_i = '9.5*mmolar'

pyramidal.g_Ca = '0.43*mS/cm**2'
pyramidal.V_Ca = '120*mV'
pyramidal.alpha_Ca = '0.005*umolar/(nA*ms)'
pyramidal.tau_Ca = '150*ms'

pyramidal.g_KCa = '0.57*mS/cm**2'
pyramidal.K_D = '30*umolar'

pyramidal.g_NaP = '0.0686*mS/cm**2'

pyramidal.g_AR = '0.0257*mS/cm**2'

inter = NeuronGroup(256, eqs_int, method='exponential_euler')
inter.g_L = '0.1025*mS/cm**2 + 0.0025*mS/cm**2*randn()'
inter.V_L = '-63.8*mV + 0.15*mV*randn()'

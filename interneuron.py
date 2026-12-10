from brian2 import *
import matplotlib.pyplot as plt

# questions
# 1. what is the "depolarising current" that is injected? is that I_syn_i?
# 2. where do I define things like the equation for I_Na? Do I just have to put it into the main formula or can i variable it?
# 3. temperature factor (psi) is 1 unless mentioned otherwise (in the paper) so just assuming 1 everywhere for now
#       -> this is a lil weird because in Wang in one place they do set it to 5, but setting it to 5 here breaks absolutely everything so whatever
# 4. why in the paper do they report some uncertainty on g_L for interneurons? why not for the others? why is there uncertainty at all?
# 5. why is steady state used for m but rapid activation used for n and h?

# define parameters

A_i = 0.02 * mm2
C_m = 1 * uF / cm2
I_syn_i = 0 * nA # zero as there are no other neurons in this single neuron model, see paper for how this should be modelled
I_app = 0.25 * nA # this wouldn't be part of the main model, just for single neuron to verify firing rate

# I_L parameters
g_L = 0.1025 * mS / cm2
V_L = -63.8 * mV

# I_Na parameters
g_Na = 35 * mS / cm2
psi_h = 1 # this was set to 5 in Wang, but using that value breaks the model here
V_Na = 55 * mV

# I_K parameters
g_K = 9 * mS / cm2
psi_n = 1
V_K = -90 * mV

# define the model; what the equation is that we are using the parameters in

eqs = '''
dV/dt = (-A_i * (I_L + I_Na + I_K) - I_syn_i + I_app) / (A_i * C_m) : volt

I_L = g_L * (V - V_L) : amp/meter**2
I_Na = g_Na * m ** 3 * h * (V - V_Na) : amp/meter**2
I_K = g_K * n ** 4 * (V - V_K) : amp/meter**2

m = alpha_m / (alpha_m + beta_m) : 1
dh/dt = psi_h * (alpha_h * (1 - h) - beta_h * h) : 1
dn/dt = psi_n * (alpha_n * (1 - n) - beta_n * n) : 1

alpha_m = 0.5 * (V/mV + 35) / (1 - exp(-(V/mV + 35) / 10)) / ms : Hz
beta_m = 20 * exp(-(V/mV + 60) / 18) / ms : Hz

alpha_h = 0.35 * exp(-(V/mV + 58) / 20) / ms : Hz
beta_h = 5 / (1 + exp(-(V/mV + 28) / 10)) / ms : Hz

alpha_n = 0.05 * (V/mV + 34) / (1 - exp(-(V/mV + 34) / 10)) / ms : Hz
beta_n = 0.625 * exp(-(V/mV + 44) / 80) / ms : Hz
'''


# create the model

# some stuff from video idk if relevant:
# threshold: setting threshold for which action potential is initiated at
# reset: what to reset to after the action potential happens
# refactory: inactive period of neuron after spike
# method: approximation method -> exact, rk4, euler, idk

# setting rk4 timestep to be 0.06ms as mentioned in the paper
defaultclock.dt = 0.06 * ms

neuron = NeuronGroup(
    1,
    eqs,
    method='rk4',
    threshold='V > 0*mV',
    refractory=2*ms,
)

# set initial conditions
neuron.V = -65 * mV
neuron.h = neuron.alpha_h / (neuron.alpha_h + neuron.beta_h)
neuron.n = neuron.alpha_n / (neuron.alpha_n + neuron.beta_n)

# after starting the simulation, we need to record it somehow
voltage_monitor = StateMonitor(
    neuron,
    'V',
    record=True
)

# idk what this does exactly but monitors when there are spikes??
spike_monitor = SpikeMonitor(neuron)

# to run the simulation:
# run for 0.5 seconds
run(500 * ms)

# print rounded firing rate, should be around 75 Hz
firing_rate = spike_monitor.num_spikes / 0.5 
print(f"Firing rate: {firing_rate:.1f} Hz")

# plot stuff with plt (do later when i know what I'm actually going to be plotting)
# to verify correctness: interneurons should fire at a rate of 75 Hz when injected with a depolarising current of 0.25 nA for 0.5 s

plt.plot(
    voltage_monitor.t / ms,
    voltage_monitor.V[0] / mV
)

plt.xlabel("Time (ms)")
plt.ylabel("Membrane potential (mV)")
plt.title("Interneuron membrane potential")
plt.show()
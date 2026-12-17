from brian2 import *
import matplotlib.pyplot as plt

# brings in the parameters and eqs_inter; Brian2 looks these names up in this file when running
from interneuron import *

# setting rk4 timestep to be 0.06ms as mentioned in the paper
defaultclock.dt = 0.06 * ms

# create the model
neuron = NeuronGroup(
    1,
    eqs_inter,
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

# monitor spikes for determining firing rate later on
spike_monitor = SpikeMonitor(neuron)

# to run the simulation:
# run for 0.5 seconds
run(500 * ms)

# print exact firing rate
firing_rate = spike_monitor.num_spikes / 0.5 
print(f"Firing rate: {firing_rate} Hz")

# plot stuff with plt (do later when i know what I'm actually going to be plotting)
# to verify correctness: interneurons should fire at a rate of ~75 Hz when injected with a depolarising current of 0.25 nA for 0.5 s
# I got a firing rate of 76.0 Hz, not sure why it's consistently off like this

plt.plot(
    voltage_monitor.t / ms,
    voltage_monitor.V[0] / mV
)

plt.xlabel("Time (ms)")
plt.ylabel("Membrane potential (mV)")
plt.title("Interneuron membrane potential")
plt.show()
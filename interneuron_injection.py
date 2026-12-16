from brian2 import *
from interneuron import make_interneuron

# setting rk4 timestep to be 0.06ms as mentioned in the paper
defaultclock.dt = 0.06*ms

interneuron = make_interneuron()
interneuron.I_syn_i = 0*nA   # zero as there are no other neurons in this single neuron model, see paper for how this should be modelled

mon = StateMonitor(interneuron, 'V', record=0)
spikes = SpikeMonitor(interneuron)

run(100*ms)
interneuron.I_inj = 0.25*nA  # this wouldn't be part of the main model, just for single neuron to verify firing rate
run(500*ms)
interneuron.I_inj = 0*nA
run(200*ms)

# to verify correctness: interneurons should fire at a rate of ~75 Hz when injected with a depolarising current of 0.25 nA for 0.5 s
t = spikes.t
n_pulse = sum((t >= 100*ms) & (t < 600*ms))
print('spikes during pulse: ', n_pulse)
print(f'Firing rate: {n_pulse/0.5} Hz')

plot(mon.t/ms, mon.V[0]/mV)
xlabel('t (ms)'); ylabel('V (mV)'); title('Interneuron membrane potential'); show()

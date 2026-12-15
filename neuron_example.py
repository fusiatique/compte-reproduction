from brian2 import *
tau = 10*ms
eqs = '''dv/dt = (1-v)/tau : 1'''
G = NeuronGroup(1, eqs, threshold='v>0.8', reset='v = 0', method='exact')
statemon = StateMonitor(G, 'v', record=0)
spikemon = SpikeMonitor(G)
run(50*ms)
print(spikemon.t[:])
plot(statemon.t/ms, statemon.v[0])
xlabel('Time (ms)')
ylabel('y')
show()
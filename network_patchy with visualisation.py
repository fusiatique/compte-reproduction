"""
Generated mostly with AI, threw around a lot of the code but ends up being close to the same as it was.
Figure looks weird, have to check if it is correct. AI says the neurons might not be firing enough.
"""

import matplotlib.pyplot as plt
import numpy as np
from brian2 import Network, SpikeMonitor, Synapses, defaultclock, ms, nA, nS

from connectivity_patchy import build_connections, positions
from neuron_interneuron import make_inter
from neuron_pyramidal import make_pyramidal


defaultclock.dt = 0.06 * ms

NE, NI = 1024, 256
NETWORK_LENGTH_UM = 5000.0
PATCH_DISTANCE_UM = 1000.0
PATCH_STRENGTH = 0.1
STIMULUS_START_MS = 100.0
STIMULUS_DURATION_MS = 50.0
DURATION_MS = 500.0


def build_network(patchy=True, inhibit=True):
    """Build one cortical network and its spike monitors."""
    pyr = make_pyramidal(NE)
    intr = make_inter(NI)

    rng = np.random.default_rng(1)
    xe = positions(NE, NETWORK_LENGTH_UM)
    xi = positions(NI, NETWORK_LENGTH_UM)
    x_pool = np.concatenate([xe, xi])

    patch_d = PATCH_DISTANCE_UM if patchy else None
    patch_s = PATCH_STRENGTH if patchy else 0.0
    pre_e, post_e = build_connections(
        xe, np.arange(NE), x_pool, 250.0, rng, 20, 5, patch_d, patch_s
    )
    pre_i, post_i = build_connections(
        xi, NE + np.arange(NI), x_pool, 125.0, rng, 20, 5, None, 0.0
    )

    to_pyr = post_e < NE
    ee_pre, ee_post = pre_e[to_pyr], post_e[to_pyr]
    ei_pre, ei_post = pre_e[~to_pyr], post_e[~to_pyr] - NE

    to_pyr = post_i < NE
    ie_pre, ie_post = pre_i[to_pyr], post_i[to_pyr]
    ii_pre, ii_post = pre_i[~to_pyr], post_i[~to_pyr] - NE

    ee_ampa = make_synapses(pyr, pyr, ee_pre, ee_post, 5.4 * nS, "AMPA")
    ei_ampa = make_synapses(pyr, intr, ei_pre, ei_post, 2.25 * nS, "AMPA")
    ee_nmda = make_synapses(pyr, pyr, ee_pre, ee_post, 0.9 * nS, "NMDA")
    ei_nmda = make_synapses(pyr, intr, ei_pre, ei_post, 0.5 * nS, "NMDA")
    ie = make_synapses(intr, pyr, ie_pre, ie_post, 4.15 * nS, "GABA")
    ii = make_synapses(intr, intr, ii_pre, ii_post, 0.165 * nS, "GABA")

    if not inhibit:
        ie.w = 0 * nS
        ii.w = 0 * nS

    spk_pyr = SpikeMonitor(pyr)
    spk_intr = SpikeMonitor(intr)
    net = Network(
        pyr,
        intr,
        ee_ampa,
        ei_ampa,
        ee_nmda,
        ei_nmda,
        ie,
        ii,
        spk_pyr,
        spk_intr,
    )
    return net, pyr, xe, xi, spk_pyr, spk_intr


def make_synapses(source, target, pre, post, weight, conductance):
    """Create a conductance synapse object for one connection class."""
    synapses = Synapses(
        source,
        target,
        model=f"""
        w : siemens
        g_{conductance}_post = w*s_{conductance}_pre : siemens (summed)
        """,
    )
    synapses.connect(i=pre, j=post)
    synapses.w = weight
    return synapses


def run_case(patchy, inhibit):
    """Run a local stimulation and return the recorded spikes."""
    net, pyr, xe, xi, spk_pyr, spk_intr = build_network(patchy, inhibit)

    net.run(STIMULUS_START_MS * ms)
    pyr.I_inj = 0 * nA
    pyr.I_inj[487:537] = 0.25 * nA
    net.run(STIMULUS_DURATION_MS * ms)
    pyr.I_inj = 0 * nA
    net.run((DURATION_MS - STIMULUS_START_MS - STIMULUS_DURATION_MS) * ms)

    return xe, xi, spk_pyr, spk_intr


def plot_rasters():
    """Create the four-panel raster figure corresponding to Fig. 11A."""
    cases = [
        ("Non-patchy, control", False, True),
        ("Patchy, control", True, True),
        ("Non-patchy, GABA blocked", False, False),
        ("Patchy, GABA blocked", True, False),
    ]

    fig, axes = plt.subplots(
        2,
        2,
        figsize=(9, 7),
        sharex=True,
        sharey=True,
        constrained_layout=True,
    )

    for ax, (title, patchy, inhibit) in zip(axes.flat, cases):
        xe, xi, spk_pyr, spk_intr = run_case(patchy, inhibit)
        ax.plot(
            spk_pyr.t / ms,
            xe[spk_pyr.i] / 1000,
            ".",
            color="tab:red",
            ms=2,
            label="Pyramidal",
        )
        ax.plot(
            spk_intr.t / ms,
            xi[spk_intr.i] / 1000,
            ".",
            color="tab:blue",
            ms=2,
            label="Interneuron",
        )
        ax.set_title(title, loc="left", fontsize=11)
        ax.set_xlim(0, DURATION_MS)
        ax.set_ylim(0, NETWORK_LENGTH_UM / 1000)
        ax.set_yticks(np.arange(0, 6))
        ax.grid(axis="y", color="0.9", linewidth=0.8)

    for ax in axes[-1, :]:
        ax.set_xlabel("Time (ms)")
    for ax in axes[:, 0]:
        ax.set_ylabel("Network position (mm)")

    axes[0, 0].legend(
        loc="upper right",
        frameon=False,
        fontsize=8,
    )
    fig.suptitle("Patchy excitatory connectivity: propagating raster plots")
    fig.savefig("patchy_rasters.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    plot_rasters()

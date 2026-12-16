import numpy as np

def positions(N, L):
    """N equidistant cells on a line of length L (cell centres)."""
    return (np.arange(N) + 0.5) * L / N

def build_connections(x_pre, self_idx, x_pool, sigma, rng,
                      mean_n, sd_n, patch_d, patch_s):
    """One presynaptic population -> a pool containing ALL candidate targets.

    x_pre    : positions of the presynaptic cells
    self_idx : index of each presynaptic cell inside the pool (to forbid autapses)
    x_pool   : positions of every candidate target (pyramidal first, then interneurons)
    Returns (pre, post): post is an index into the pool.
    """
    n_out = np.maximum(0, np.rint(rng.normal(mean_n, sd_n, len(x_pre)))).astype(int)
    pre_all, post_all = [], []
    for i in range(len(x_pre)):
        dx = x_pool - x_pre[i]
        w = np.exp(-dx**2 / (2*sigma**2))
        if patch_d is not None:
            w += patch_s * (np.exp(-(dx - patch_d)**2 / (2*sigma**2))
                            + np.exp(-(dx + patch_d)**2 / (2*sigma**2)))
        w[self_idx[i]] = 0.0
        w /= w.sum()
        post_all.append(rng.choice(len(x_pool), size=n_out[i], p=w))
        pre_all.append(np.full(n_out[i], i))
    return np.concatenate(pre_all), np.concatenate(post_all)
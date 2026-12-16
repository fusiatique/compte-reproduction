import numpy as np
from connectivity_patchy import positions, build_connections

L = 5000.0
rng = np.random.default_rng(1)
NE, NI = 1024, 256
xe, xi = positions(NE, L), positions(NI, L)
x_pool = np.concatenate([xe, xi])          # pool indices 0..1023 = pyr, 1024..1279 = int

pre_E, post_E = build_connections(xe, np.arange(NE), x_pool, 250.0, rng, 20, 5, 1000.0, 0.1)
pre_I, post_I = build_connections(xi, NE + np.arange(NI), x_pool, 125.0, rng, 20, 5, None, 0.0)

to_pyr = post_E < NE
EE_pre, EE_post = pre_E[to_pyr],  post_E[to_pyr]
EI_pre, EI_post = pre_E[~to_pyr], post_E[~to_pyr] - NE

to_pyr = post_I < NE
IE_pre, IE_post = pre_I[to_pyr],  post_I[to_pyr]
II_pre, II_post = pre_I[~to_pyr], post_I[~to_pyr] - NE

out_E = np.bincount(pre_E, minlength=NE)
out_I = np.bincount(pre_I, minlength=NI)
print('E out-degree mean/sd:', out_E.mean(), out_E.std())
print('I out-degree mean/sd:', out_I.mean(), out_I.std())
print('autapses E, I:', np.sum(pre_E == post_E), np.sum(pre_I + NE == post_I))
print('contacts EE, EI, IE, II:', len(EE_pre), len(EI_pre), len(IE_pre), len(II_pre))
print('fraction of E contacts onto pyr:', (post_E < NE).mean(), ' (expect about 0.8)')
mid = (pre_E > 300) & (pre_E < 724)
print('E distance sd, middle cells (um):', (x_pool[post_E[mid]] - xe[pre_E[mid]]).std(), ' (expect about 250 without patches, 479 with)')
#!/usr/bin/env python3
"""Prompt 75 §3.1 — FitV3: fit v2 with ONE structural component changed. `ercot_gp_partb.py` is never edited.

Structures (pre-registered, §3.2):
    S0  fit v2 as committed (equals FitV2; test 3)
    S1  linear trend, marginalised: kernel = ScaleKernel(Matérn ARD) + LinearKernel on centred u with variance 1
    S2  sum kernel on the total injection t = sum_s pmax_s u_s / sum_s pmax_s (computed INSIDE the second kernel
        from the 6-D input; callers pass 6-D u)
    S3  heteroscedastic noise, log-linear: sigma^2(u) = exp(a + gamma . (u - 1/2)) on the standardized scale
    S4  measured noise floor (fit v2 with measured=True)
    S6  S0 + Laplace-marginalised predictive (32 scrambled-Sobol draws of theta = (ln l, ln s^2, ln sigma_n^2))
    P1  fit v2 with the lengthscale / noise priors centred on a profile cell (scale 0.5); only if §2.6 triggers
    (S5 log1p is NOT a structure: it is the S0 fit under Arm m52+log1p — engineering pass correction 1.)

Restart protocol = FitV2's: restart 0 = gpytorch default init; restarts 1..n-1 draw (lengthscales, noise) from
numpy default_rng(5454) exactly as FitV2 does; the EXTRA parameters (l_t for S2, gamma for S3) start at the default
/ 0 in restart 0 and are drawn from a SEPARATE default_rng(5455) in restarts 1..n-1, so the FitV2 stream is untouched.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ERCOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if ERCOT not in sys.path:
    sys.path.insert(0, ERCOT)

from analysis.ercot_gp import ercot_gp_status as S  # noqa: E402
from analysis.ercot_gp import ercot_gp_partb as PB  # noqa: E402

import torch  # noqa: E402
import gpytorch  # noqa: E402

STRUCTURES = ("S0", "S1", "S2", "S3", "S4", "S6", "P1")
EXTRA_SEED = 5455
LAPLACE_DRAWS, LAPLACE_SEED, LAPLACE_EIG_MIN = 32, 5456, 1e-6
S3_RESTARTS = 8
Z95 = 1.96
LS_MIN = 2.5e-2
FREE_HYPERS = {"S0": 9, "S1": 9, "S2": 11, "S3": 15, "S4": 9, "S5": 9, "S6": 9, "P1": 9, "house": 9}


# --------------------------------------------------------------------------- #
# kernels and the S3 noise module
# --------------------------------------------------------------------------- #
class CentredLinearKernel(gpytorch.kernels.Kernel):
    """k(u, u') = (u - 1/2) . (u' - 1/2): the LinearKernel on centred u with variance FIXED at 1 (standardized scale).
    beta ~ N(0, I) integrated out exactly (Rasmussen & Williams §2.7). No parameters."""

    has_lengthscale = False

    def forward(self, x1, x2, diag=False, last_dim_is_batch=False, **params):
        assert not last_dim_is_batch
        z1, z2 = x1 - 0.5, x2 - 0.5
        if diag:
            return (z1 * z2).sum(-1)
        return z1 @ z2.transpose(-2, -1)


class TotalInjectionMatern(gpytorch.kernels.MaternKernel):
    """Matérn 5/2 on t = u . w with w = pmax / sum(pmax) (t in [0, 1] for u in [0, 1]^d). The projection is done
    inside the kernel, so the model input stays 6-D."""

    def __init__(self, w, **kw):
        super().__init__(nu=2.5, **kw)
        self.register_buffer("w", torch.as_tensor(np.asarray(w, float), dtype=torch.float64).reshape(-1, 1))

    def t(self, x):
        return (torch.as_tensor(x, dtype=torch.float64) @ self.w).squeeze(-1)

    def forward(self, x1, x2, diag=False, **params):
        return super().forward(x1 @ self.w, x2 @ self.w, diag=diag, **params)


class LogLinearNoise(gpytorch.likelihoods.noise_models.Noise):
    """sigma^2(u) = exp(a + gamma . (u - 1/2)) as a diagonal noise covariance; parameters a (1,), gamma (d,)."""

    def __init__(self, d, a_prior=None, gamma_prior=None, a0=0.0):
        super().__init__()
        self.register_parameter("a", torch.nn.Parameter(torch.full((1,), float(a0), dtype=torch.float64)))
        self.register_parameter("gamma", torch.nn.Parameter(torch.zeros(d, dtype=torch.float64)))
        if a_prior is not None:
            self.register_prior("a_prior", a_prior, "a")
        if gamma_prior is not None:
            self.register_prior("gamma_prior", gamma_prior, "gamma")

    def log_var(self, X):
        X = torch.as_tensor(X, dtype=torch.float64)
        return self.a + (X - 0.5) @ self.gamma

    def forward(self, *params, shape=None, **kwargs):
        from linear_operator.operators import DiagLinearOperator
        assert len(params) >= 1, "S3 noise needs the inputs: call lik(f, X)"
        X = params[0]
        if isinstance(X, (list, tuple)):                 # gpytorch's prediction strategy passes the train_inputs tuple
            X = X[0]
        assert torch.is_tensor(X), type(X)
        if X.dim() == 3 and X.shape[0] == 1:
            X = X[0]
        v = torch.exp(self.log_var(X))
        if shape is not None and v.shape != torch.Size(shape):
            v = v.reshape(shape)
        return DiagLinearOperator(v)


def matern52(X1, X2, ell):
    """Matérn 5/2 ARD correlation (no outputscale) in torch float64."""
    a, b = X1 / ell, X2 / ell
    sq = ((a.unsqueeze(-2) - b.unsqueeze(-3)) ** 2).sum(-1)
    d = torch.sqrt(torch.clamp_min(sq, 1e-30))          # gpytorch's clamp: finite second derivatives at d = 0
    return (1.0 + math.sqrt(5.0) * d + 5.0 / 3.0 * d ** 2) * torch.exp(-math.sqrt(5.0) * d)


# --------------------------------------------------------------------------- #
# FitV3
# --------------------------------------------------------------------------- #
class FitV3(PB.FitV2):
    """Same public surface as FitV2 (predict_t, loo_t, mx, sx, my, sy, transform, y_med, floor_var, lik, model, _tx,
    _ty, converged, n_within_tol, mode_gap_nats, gap_second_nats, n_failed, map_total) plus `structure`, `hyper()`,
    `predict_full(Xq, yq)`, `ls_prior`, `restart_hyper`."""

    def __init__(self, X, y, floor, cfg, sigma_c=0.0, measured=False, structure="S0", n_restarts=PB.V2_RESTARTS,
                 seed=PB.V2_SEED, extra_seed=EXTRA_SEED, pmax=None, p1=None, laplace_draws=LAPLACE_DRAWS,
                 laplace_seed=LAPLACE_SEED):
        from gpytorch.constraints import GreaterThan
        from gpytorch.priors import LogNormalPrior, NormalPrior
        from botorch.optim.fit import fit_gpytorch_mll_scipy
        assert structure in STRUCTURES, structure
        kernel, transform, noise, prior = cfg
        assert noise == "inferred", "fit v3 covers the inferred-noise arms"
        assert kernel == "m52", "fit v3 structures are defined on the Matérn 5/2 ARD base (the committed arm)"
        if structure == "S4":
            measured, floor = True, float(sigma_c)       # the measured floor IS sigma_c, whatever floor the caller passed
        if structure == "S3":
            n_restarts = S3_RESTARTS                 # fixed (§3.2)
        self.structure, self.cfg, self.transform = structure, tuple(cfg), transform
        self.n_restarts = int(n_restarts)
        X, y = np.asarray(X, float), np.asarray(y, float)
        n, d = X.shape
        if transform == "log1p":
            assert (y >= 0).all()
            self.y_med = float(np.median(y))
            floor_t, sig_t, t = floor / (1.0 + self.y_med), sigma_c / (1.0 + self.y_med), np.log1p(y)
        else:
            self.y_med = None
            floor_t, sig_t, t = floor, sigma_c, y
        self.mx, self.sx = np.zeros(d), np.ones(d)
        self.my = float(t.mean())
        self.sy = float(np.std(t, ddof=0)) or 1.0
        self.floor_var = max(PB.V2_NOISE_LB, (floor_t / self.sy) ** 2) if measured else PB.V2_NOISE_LB
        self.measured = bool(measured)
        self.noise_prior_loc = math.log((sig_t / self.sy) ** 2) if sig_t > 0 else None
        tx = torch.tensor(X, dtype=torch.float64)
        ty = torch.tensor((t - self.my) / self.sy, dtype=torch.float64)
        self._tx, self._ty = tx, ty
        ls_loc, ls_scale = math.sqrt(2.0) + 0.5 * math.log(d), math.sqrt(3.0)
        n_loc, n_scale = self.noise_prior_loc, 1.0
        if structure == "P1":
            # post-review fix (acceptance review item 1): per-site lengthscale loc = ln(a l_s); the noise prior is given as a
            # RAW sd (the cell's sqrt(b delta s2_hat_cell) x s_y_anchor) and re-expressed on THIS fit's own standardized scale.
            assert p1 is not None and all(k in p1 for k in ("ls_loc", "ls_scale", "noise_sd_raw", "noise_scale")), p1
            ls_loc = torch.tensor(np.asarray(p1["ls_loc"], float).reshape(1, d), dtype=torch.float64)
            ls_scale = float(p1["ls_scale"])
            sd_t = float(p1["noise_sd_raw"]) / (1.0 + self.y_med) if transform == "log1p" else float(p1["noise_sd_raw"])
            n_loc, n_scale = math.log((sd_t / self.sy) ** 2), float(p1["noise_scale"])
        self.ls_prior = ((ls_loc.numpy().reshape(-1).tolist() if torch.is_tensor(ls_loc) else ls_loc), ls_scale)
        self.noise_prior = (n_loc, n_scale)
        self.p1 = dict(p1) if p1 else None
        if structure == "S2":
            assert pmax is not None and len(pmax) == d, "S2 needs pmax per site (design_space_E_trackB.json sites[i].gen_pmax)"
            self.w = np.asarray(pmax, float) / float(np.sum(pmax))
            self.ls_t_prior = (math.sqrt(2.0) + 0.5 * math.log(1), math.sqrt(3.0))
        ExactGP = PB._exact_gp_cls()

        def build():
            lsp = LogNormalPrior(ls_loc, ls_scale)
            base = gpytorch.kernels.MaternKernel(nu=2.5, ard_num_dims=d, lengthscale_prior=lsp,
                                                 lengthscale_constraint=GreaterThan(LS_MIN))
            if structure == "S2":
                k1 = gpytorch.kernels.ScaleKernel(base, outputscale_prior=LogNormalPrior(0.0, 1.0))
                k2 = gpytorch.kernels.ScaleKernel(
                    TotalInjectionMatern(self.w, lengthscale_prior=LogNormalPrior(*self.ls_t_prior),
                                         lengthscale_constraint=GreaterThan(LS_MIN)),
                    outputscale_prior=LogNormalPrior(0.0, 1.0))
                kern = k1 + k2
            elif structure == "S1":
                kern = gpytorch.kernels.ScaleKernel(base) + CentredLinearKernel()
            else:
                kern = gpytorch.kernels.ScaleKernel(base)
            if structure == "S3":
                a_prior = NormalPrior(n_loc, n_scale) if n_loc is not None else None
                nc = LogLinearNoise(d, a_prior=a_prior, gamma_prior=NormalPrior(0.0, 1.0),
                                    a0=math.log(float(torch.nn.functional.softplus(torch.tensor(0.0)))))
                lik = gpytorch.likelihoods._GaussianLikelihoodBase(noise_covar=nc)
            else:
                npr = LogNormalPrior(n_loc, n_scale) if n_loc is not None else None
                lik = gpytorch.likelihoods.GaussianLikelihood(noise_prior=npr, noise_constraint=GreaterThan(self.floor_var))
            model = ExactGP(tx, ty, lik, kern).double()
            return model, lik

        rng = np.random.default_rng(seed)
        ls_loc_np = (ls_loc.numpy().reshape(-1) if torch.is_tensor(ls_loc) else ls_loc)
        draws = [(rng.lognormal(ls_loc_np, ls_scale, size=d),
                  float(np.exp(rng.normal(n_loc if n_loc is not None else math.log(0.1), n_scale))))
                 for _ in range(n_restarts - 1)]
        rng_x = np.random.default_rng(extra_seed)
        extra = []
        for _ in range(n_restarts - 1):
            if structure == "S2":
                extra.append(float(rng_x.lognormal(*self.ls_t_prior)))
            elif structure == "S3":
                extra.append(rng_x.normal(0.0, 1.0, size=d))
            else:
                extra.append(None)
        vals, states, rh = [], [], []
        for r in range(n_restarts):
            model, lik = build()
            if r > 0:
                ls, nv = draws[r - 1]
                self._matern(model).lengthscale = torch.tensor(np.clip(ls, 0.03, 1e3), dtype=torch.float64)
                if structure == "S3":
                    lik.noise_covar.a.data.fill_(math.log(max(nv, 1.5 * self.floor_var)))
                    lik.noise_covar.gamma.data.copy_(torch.tensor(extra[r - 1], dtype=torch.float64))
                else:
                    lik.noise = torch.tensor(max(nv, 1.5 * self.floor_var), dtype=torch.float64)
                if structure == "S2":
                    model.covar_module.kernels[1].base_kernel.lengthscale = torch.tensor(np.clip(extra[r - 1], 0.03, 1e3), dtype=torch.float64)
            mll = gpytorch.mlls.ExactMarginalLogLikelihood(lik, model)
            model.train(); lik.train()
            try:
                with gpytorch.settings.cholesky_jitter(double_value=1e-8):
                    fit_gpytorch_mll_scipy(mll, options=dict(PB.V2_OPTIONS))
                    with torch.no_grad():
                        v = float(mll(model(tx), ty, tx)) * n            # total MAP objective (nats); inputs passed for S3
            except Exception:                                            # noqa: BLE001 — a failed restart is recorded
                if os.environ.get("FITV2_DEBUG"):
                    raise
                v = -np.inf
            vals.append(v if np.isfinite(v) else -np.inf)
            states.append((model, lik))
            rh.append(self._hyper_of(model, lik) if np.isfinite(v) else None)
        vals = np.asarray(vals)
        b = int(np.argmax(vals))
        assert np.isfinite(vals[b]), f"fit v3 {structure}: every restart failed"
        self.model, self.lik = states[b]
        self.model.eval(); self.lik.eval()
        tol = PB.V2_CONV_TOL_PER_N * n
        within = vals >= vals[b] - tol
        self.restart_values = vals.tolist()
        self.restart_hyper = rh
        self.map_total = float(vals[b])
        self.n_within_tol = int(within.sum())
        self.converged = bool(self.n_within_tol >= 2)
        other = vals[~within & np.isfinite(vals)]
        self.mode_gap_nats = float(vals[b] - other.max()) if len(other) else float("nan")
        srt = np.sort(vals[np.isfinite(vals)])[::-1]
        self.gap_second_nats = float(srt[0] - srt[1]) if len(srt) > 1 else float("nan")
        self.n_failed = int((~np.isfinite(vals)).sum())
        self.laplace = None
        if structure == "S6":
            self._laplace(laplace_draws, laplace_seed)

    # ---- components -------------------------------------------------------------------------------------------
    @staticmethod
    def _matern(model):
        cov = model.covar_module
        if isinstance(cov, gpytorch.kernels.AdditiveKernel):
            cov = cov.kernels[0]
        return cov.base_kernel

    @staticmethod
    def _scale(model):
        cov = model.covar_module
        if isinstance(cov, gpytorch.kernels.AdditiveKernel):
            cov = cov.kernels[0]
        return cov

    def _noise_var(self, X=None):
        """Standardized noise variance: scalar for S0-S4/P1; for S3 the vector exp(a + gamma . (X - 1/2)) at X
        (the centre u = 1/2 when X is None)."""
        if self.structure == "S3":
            if X is None:
                return torch.exp(self.lik.noise_covar.a).reshape(())
            return torch.exp(self.lik.noise_covar.log_var(X))
        return self.lik.noise.reshape(())

    def _hyper_of(self, model, lik):
        with torch.no_grad():
            h = {"ls_std": self._matern(model).lengthscale.detach().double().numpy().reshape(-1).tolist(),
                 "outputscale_std": float(self._scale(model).outputscale.detach().double()),
                 "mean_const_std": float(model.mean_module.constant.detach().double())}
            if self.structure == "S3":
                h["a"] = float(lik.noise_covar.a.detach())
                h["gamma"] = lik.noise_covar.gamma.detach().numpy().tolist()
                h["noise_var_std"] = math.exp(h["a"])
            else:
                h["noise_var_std"] = float(lik.noise.detach().double())
            if self.structure == "S2":
                k2 = model.covar_module.kernels[1]
                h["ls_t_std"] = float(k2.base_kernel.lengthscale.detach().double())
                h["outputscale2_std"] = float(k2.outputscale.detach().double())
                h["frac_t"] = h["outputscale2_std"] / (h["outputscale_std"] + h["outputscale2_std"])
        return h

    # ---- public surface -----------------------------------------------------------------------------------------
    def hyper(self):
        """PB.hyper's fields (lengthscales in u, outputscale sd in t units, noise sd raw, noise_at_floor, mean const)
        plus the structure's own: beta (S1), ls_t / frac_t and its restart spread (S2), a / gamma / noise sd at the
        centre (S3), Laplace diagnostics (S6)."""
        with torch.no_grad():
            ls_std = np.asarray(self._matern(self.model).lengthscale.detach().double().numpy().reshape(-1))
            os_std = float(self._scale(self.model).outputscale.detach().double())
            nv = float(self._noise_var())
            s_t = math.sqrt(nv) * self.sy
            s_raw = s_t * (1.0 + self.y_med) if self.transform == "log1p" else s_t
            h = {"ls_u": [float(v) for v in ls_std * np.asarray(self.sx, float)], "outputscale_std": os_std,
                 "outputscale_sd_t": float(np.sqrt(os_std) * self.sy), "noise_var_std": nv,
                 "noise_sd_t": s_t, "noise_sd_raw": s_raw,
                 "noise_at_floor": bool(nv <= 1.02 * self.floor_var) if self.floor_var > 0 else False,
                 "mean_const_std": float(self.model.mean_module.constant.detach().double()),
                 "structure": self.structure, "free_hyperparameters": FREE_HYPERS[self.structure]}
            if self.structure == "S1":
                b = self.beta_hat()
                h["beta_std"] = [float(v) for v in b]
                h["beta_raw_per_u"] = [float(v * self.sy) for v in b]
            if self.structure == "S2":
                k2 = self.model.covar_module.kernels[1]
                h["ls_t_u"] = float(k2.base_kernel.lengthscale.detach().double())
                h["outputscale2_std"] = float(k2.outputscale.detach().double())
                h["frac_t"] = h["outputscale2_std"] / (os_std + h["outputscale2_std"])
                fr = [r["frac_t"] for r in self.restart_hyper if r is not None]
                h["frac_t_restarts_min"], h["frac_t_restarts_max"] = float(min(fr)), float(max(fr))
                h["t_train"] = k2.base_kernel.t(self._tx).numpy().tolist()
            if self.structure == "S3":
                h["a"] = float(self.lik.noise_covar.a.detach())
                h["gamma"] = self.lik.noise_covar.gamma.detach().numpy().tolist()
                h["noise_sd_centre_raw"] = s_raw
                h["noise_sd_raw_note"] = "S3: noise sd at the centre u = 1/2 (exp(a/2) s_y)"
            if self.structure == "S6" and self.laplace is not None:
                h.update({k: v for k, v in self.laplace.items() if k.startswith("lap_")})
        return h

    def beta_hat(self):
        """S1: posterior mean of the linear weights, standardized y per unit u: Z^T (K + sigma^2 I)^-1 (y - c)."""
        assert self.structure == "S1"
        with torch.no_grad():
            Z = self._tx - 0.5
            K = self.model.covar_module(self._tx).to_dense()
            Kn = K + self.lik.noise * torch.eye(len(self._tx), dtype=K.dtype)
            r = self._ty - self.model.mean_module.constant
            return (Z.T @ torch.linalg.solve(Kn, r)).numpy()

    def predict_t(self, Xq):
        xq = torch.tensor(np.atleast_2d(np.asarray(Xq, float)), dtype=torch.float64)
        with torch.no_grad(), gpytorch.settings.fast_pred_var():
            post = self.lik(self.model(xq), xq) if self.structure == "S3" else self.lik(self.model(xq))
            return post.mean.numpy() * self.sy + self.my, post.stddev.numpy() * self.sy

    def loo_t(self):
        """Closed-form LOO with the fitted constant mean; S3 uses the diagonal noise vector; S6 the mixture."""
        if self.structure == "S6":
            return self._loo_mixture()
        with torch.no_grad():
            K = self.model.covar_module(self._tx).to_dense()
            nv = self._noise_var(self._tx) if self.structure == "S3" else self.lik.noise * torch.ones(len(self._tx), dtype=K.dtype)
            Kn = K + torch.diag(nv.reshape(-1))
            Ki = torch.linalg.inv(Kn)
            c = self.model.mean_module.constant
            alpha = Ki @ (self._ty - c)
            diag = Ki.diagonal()
            resid = (alpha / diag).numpy()
            sd = np.sqrt(1.0 / diag.numpy())
        t_true = self._ty.numpy() * self.sy + self.my
        return t_true - resid * self.sy, sd * self.sy, t_true

    def predict_full(self, Xq, yq):
        """The harness contract: mu_t, sd_t, z, inside, median_raw, lo95_raw, hi95_raw, nlpd (raw units)."""
        yq = np.asarray(yq, float)
        if self.structure == "S6":
            return self._predict_mixture(Xq, yq)
        mu, sd = self.predict_t(Xq)
        t = np.log1p(yq) if self.transform == "log1p" else yq
        z = (t - mu) / sd
        f = np.expm1 if self.transform == "log1p" else (lambda v: v)
        return {"mu_t": mu, "sd_t": sd, "z": z, "inside": np.abs(z) <= Z95, "median_raw": f(mu),
                "lo95_raw": f(mu - Z95 * sd), "hi95_raw": f(mu + Z95 * sd), "nlpd": S.nlpd_points(yq, mu, sd, self.transform)}

    # ---- S6: Laplace approximation in theta = (ln l_1..6, ln s^2, ln sigma_n^2); c held at the MAP ---------------
    def _theta_map(self):
        with torch.no_grad():
            ls = self._matern(self.model).lengthscale.detach().double().reshape(-1)
            return torch.cat([torch.log(ls), torch.log(self._scale(self.model).outputscale.detach().double().reshape(1)),
                              torch.log(self.lik.noise.detach().double().reshape(1))])

    def _neg_log_post(self, theta):
        """-(log marginal likelihood + log prior) as the MAP optimizer saw it: LogNormal densities on l and sigma_n^2
        (gpytorch adds prior.log_prob of the CONSTRAINED value; no Jacobian re-weighting), c fixed at the MAP."""
        d = self._tx.shape[1]
        ell, s2, sn2 = torch.exp(theta[:d]), torch.exp(theta[d]), torch.exp(theta[d + 1])
        n = len(self._tx)
        K = s2 * matern52(self._tx, self._tx, ell) + sn2 * torch.eye(n, dtype=torch.float64)
        r = self._ty - self.model.mean_module.constant.detach()
        L = torch.linalg.cholesky(K)
        alpha = torch.cholesky_solve(r.unsqueeze(-1), L).squeeze(-1)
        ll = -0.5 * (r @ alpha) - torch.log(torch.diagonal(L)).sum() - 0.5 * n * math.log(2 * math.pi)
        lp_ls = torch.distributions.LogNormal(torch.tensor(self.ls_prior[0], dtype=torch.float64),
                                              torch.tensor(self.ls_prior[1], dtype=torch.float64)).log_prob(ell).sum()
        lp = lp_ls
        if self.noise_prior[0] is not None:
            lp = lp + torch.distributions.LogNormal(torch.tensor(self.noise_prior[0], dtype=torch.float64),
                                                    torch.tensor(self.noise_prior[1], dtype=torch.float64)).log_prob(sn2)
        return -(ll + lp)

    def _gp_at(self, theta, Xq):
        """Posterior (standardized scale, noise-inclusive variance) at Xq under theta; c at the MAP."""
        d = self._tx.shape[1]
        ell, s2, sn2 = torch.exp(theta[:d]), torch.exp(theta[d]), torch.exp(theta[d + 1])
        n = len(self._tx)
        K = s2 * matern52(self._tx, self._tx, ell) + sn2 * torch.eye(n, dtype=torch.float64)
        c = self.model.mean_module.constant.detach()
        L = torch.linalg.cholesky(K)
        ks = s2 * matern52(Xq, self._tx, ell)
        alpha = torch.cholesky_solve((self._ty - c).unsqueeze(-1), L).squeeze(-1)
        mean = c + ks @ alpha
        v = torch.cholesky_solve(ks.T, L)
        var = s2 + sn2 - (ks * v.T).sum(-1)
        return mean, torch.clamp(var, min=1e-12)

    def _laplace(self, n_draws, seed):
        th = self._theta_map().clone().requires_grad_(True)
        f0 = self._neg_log_post(th)
        g = torch.autograd.grad(f0, th)[0]
        f0v = float(f0.detach())
        assert abs(f0v + self.map_total) <= 1e-6 * max(1.0, abs(self.map_total)), (f0v, self.map_total)
        with torch.no_grad():
            mu_chk, sd_chk = self._gp_at(th.detach(), self._tx[:5])
            mu_ref, sd_ref = self.predict_t(self._tx[:5].numpy())
            assert np.allclose(mu_chk.numpy() * self.sy + self.my, mu_ref, rtol=0, atol=1e-7 * max(1.0, abs(self.my) + self.sy))
            assert np.allclose(torch.sqrt(sd_chk).numpy() * self.sy, sd_ref, rtol=1e-7, atol=0)
        H = torch.autograd.functional.hessian(self._neg_log_post, th.detach())
        H = 0.5 * (H + H.T)
        lam, V = torch.linalg.eigh(H)
        lam_c = torch.clamp(lam, min=LAPLACE_EIG_MIN)
        sob = torch.quasirandom.SobolEngine(len(th), scramble=True, seed=seed).draw(n_draws).double()
        zz = torch.distributions.Normal(0.0, 1.0).icdf(sob.clamp(1e-9, 1 - 1e-9))
        thetas = th.detach() + (V @ (zz / torch.sqrt(lam_c)).T).T          # Sigma^{1/2} z with Sigma = V diag(1/lam) V^T
        self.laplace_thetas = thetas
        self.laplace = {"lap_grad_norm_at_map": float(torch.linalg.norm(g)), "lap_hess_eig_min": float(lam.min()),
                        "lap_hess_eig_max": float(lam.max()), "lap_n_eig_clipped": int((lam < LAPLACE_EIG_MIN).sum()),
                        "lap_n_draws": int(n_draws), "lap_seed": int(seed),
                        "lap_theta_sd": torch.sqrt(torch.diagonal(V @ torch.diag(1.0 / lam_c) @ V.T)).numpy().tolist(),
                        "lap_theta_map": th.detach().numpy().tolist()}

    def _mixture(self, Xq):
        """Per-draw (mean_k, var_k) on the standardized scale at Xq: (K, m) each."""
        Xq = torch.tensor(np.atleast_2d(np.asarray(Xq, float)), dtype=torch.float64)
        with torch.no_grad():
            out = [self._gp_at(t, Xq) for t in self.laplace_thetas]
        return torch.stack([o[0] for o in out]), torch.stack([o[1] for o in out])

    @staticmethod
    def _mix_quantiles(M, V, ps=(0.025, 0.975), iters=80):
        """Quantiles of an equal-weight Gaussian mixture, per column, by bisection."""
        sd = torch.sqrt(V)
        lo = (M - 8 * sd).min(0).values
        hi = (M + 8 * sd).max(0).values
        N01 = torch.distributions.Normal(0.0, 1.0)
        out = []
        for p in ps:
            a, b = lo.clone(), hi.clone()
            for _ in range(iters):
                m = 0.5 * (a + b)
                F = N01.cdf((m.unsqueeze(0) - M) / sd).mean(0)
                a = torch.where(F < p, m, a)
                b = torch.where(F < p, b, m)
            out.append(0.5 * (a + b))
        return out

    def _predict_mixture(self, Xq, yq):
        yq = np.asarray(yq, float)
        M, V = self._mixture(Xq)
        mm = M.mean(0)
        mv = (V + M ** 2).mean(0) - mm ** 2
        lo, hi = self._mix_quantiles(M, V)
        t = torch.tensor(np.log1p(yq) if self.transform == "log1p" else yq, dtype=torch.float64)
        ts = (t - self.my) / self.sy
        logpdf = torch.distributions.Normal(M, torch.sqrt(V)).log_prob(ts.unsqueeze(0))
        nlpd_std = -(torch.logsumexp(logpdf, 0) - math.log(M.shape[0]))
        nlpd = nlpd_std.numpy() + math.log(self.sy)                       # density in t units
        if self.transform == "log1p":
            nlpd = nlpd + np.log1p(yq)
        mu_t = mm.numpy() * self.sy + self.my
        sd_t = torch.sqrt(mv).numpy() * self.sy
        lo_t, hi_t = lo.numpy() * self.sy + self.my, hi.numpy() * self.sy + self.my
        tt = t.numpy()
        f = np.expm1 if self.transform == "log1p" else (lambda v: v)
        return {"mu_t": mu_t, "sd_t": sd_t, "z": (tt - mu_t) / sd_t, "inside": (lo_t <= tt) & (tt <= hi_t),
                "median_raw": f(mu_t), "lo95_raw": f(lo_t), "hi95_raw": f(hi_t), "nlpd": nlpd,
                "sd_map_t": self.predict_t(Xq)[1]}

    def _loo_mixture(self):
        n = len(self._tx)
        c = self.model.mean_module.constant.detach()
        d = self._tx.shape[1]
        means, vars_ = [], []
        with torch.no_grad():
            for th in self.laplace_thetas:
                ell, s2, sn2 = torch.exp(th[:d]), torch.exp(th[d]), torch.exp(th[d + 1])
                K = s2 * matern52(self._tx, self._tx, ell) + sn2 * torch.eye(n, dtype=torch.float64)
                Ki = torch.linalg.inv(K)
                alpha = Ki @ (self._ty - c)
                dg = Ki.diagonal()
                means.append(self._ty - alpha / dg)
                vars_.append(1.0 / dg)
        M, V = torch.stack(means), torch.stack(vars_)
        mm = M.mean(0)
        mv = (V + M ** 2).mean(0) - mm ** 2
        t_true = self._ty.numpy() * self.sy + self.my
        return mm.numpy() * self.sy + self.my, torch.sqrt(mv).numpy() * self.sy, t_true


# --------------------------------------------------------------------------- #
# harness hook
# --------------------------------------------------------------------------- #
class fit_v3:
    """Context manager mirroring `ercot_gp_partb.fit_v2()`: every `ercot_gp_status.fit` inside builds a FitV3 of the
    given structure. S4 forces measured=True (floor = sigma_c); S5 is `fit_v3("S0")` under Arm m52+log1p."""

    def __init__(self, structure, **kw):
        assert structure in STRUCTURES, structure
        self.structure, self.kw = structure, dict(kw)

    def _impl(self, U, y, arm, meas_sd):
        measured = self.structure == "S4" or arm.floor_mode == "measured"
        floor = float(meas_sd) if measured else arm.floor(meas_sd)
        return FitV3(np.asarray(U, float), np.asarray(y, float), floor, arm.cfg, sigma_c=float(meas_sd), measured=measured,
                     structure=self.structure, **self.kw)

    def __enter__(self):
        self._orig = S.FIT_IMPL
        S.FIT_IMPL = self._impl
        return self

    def __exit__(self, *exc):
        S.FIT_IMPL = self._orig
        return False

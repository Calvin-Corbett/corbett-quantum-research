# How much three-dimensional disturbance can a large shear tolerate?

**Result of the joint experiment, December 16, 2026.** I obtain a sufficient global smoothness condition with polynomial dependence on shear amplitude. The argument is for a restricted class of initial data. It gives neither a proof for every initial velocity nor a singular example. It has not been peer reviewed or fully formalized. No priority or optimality claim is intended.

## The statement

Work on the three-dimensional torus with periods 2π, viscosity one, zero external force, and spatially averaged squared norms. Write the initial velocity as

    u₀ = (0, M sin x, 0) + w₀,     M ≥ 0.

The disturbance w₀ can depend on all three coordinates. Assume it is smooth, divergence free and mean zero. Put

    B = (1+M)²,    H = 1 + (3/2) M B,    J = 1 + 4 M B.

Then the smooth solution exists for all positive times if

    d = ‖Δw₀‖₂ < 1 / (56 H J).

For viscosity ν one can apply the result to u/ν in time νt. The leading large-M behavior of the threshold is 1/(336 M⁶). The result makes no prediction of breakdown above the threshold.

For example, take w₀ = (ε sin z, 0, ε sin y). Then d = |ε|. At M = 100 the bound is exactly 1/349643261550856, about 2.86 × 10⁻¹⁵. This covers ε = 10⁻¹⁵. The previous project's Fourier estimate for this same family required |ε| < exp(−M²/6)/4, about 3.75 × 10⁻⁷²⁵. This comparison concerns two sufficient tests on this family. Their norms differ for general disturbances.

## 1. Separate the component crossing the shear

Write u = (0,U,0)+w, U = M exp(−t) sin x, q = w₁. Let P be orthogonal projection onto divergence-free fields and f = −P(w·∇w). The background solves the equations exactly. The perturbation has zero mean and satisfies

    w_t − Δw + P L = f,      L = U ∂y w + Uₓ q e₂.

On any compact interval [0,T] of smooth existence define F = ‖∇f‖ in space-time L² and C = d + F. Below, spatial norms at one instant are abbreviated by

    L₀ = ‖w‖₂,    G = ‖∇w‖₂,    D = ‖Δw‖₂,    R = ‖∇Δw‖₂.

A subscript t on a norm indicates integration or supremum over [0,T]. All constants below are independent of T. We use the elementary energy estimate for a nonnegative norm a with

    (a²)′/2 + b² ≤ h b.

Young's inequality gives both sup a and ‖b‖₂,t at most a(0) + ‖h‖₂,t.

Since div L = 2 Uₓ ∂y q, applying Δ to the first component of P L gives U ∂y Δq − Uₓₓ ∂y q. Thus

    ∂t Δq − Δ²q + U ∂y (Δ+1)q = Δf₁.

Test with (Δ+1)q. The shear integral vanishes by periodicity in y. With s = |k|² define

    V² = Σ s(s−1)|q̂(k)|²,     W² = Σ s²(s−1)|q̂(k)|².

The sums omit k = 0. They are nonnegative because the box is cubic with smallest nonzero s equal to 1. The right-hand side is bounded by ‖∇f‖₂ W by Cauchy–Schwarz since s(s−1)² ≤ s²(s−1). Therefore sup V ≤ C and ‖W‖₂,t ≤ C.

The modes s = 1 carry no weight in V. Let Q project onto exactly these modes. Their equation is

    (∂t+1) Qq = Q[U ∂y(Δ+1)q] + Qf₁.

Move ∂y past U and Q. Its norm on Q is at most one. Also ‖(Δ+1)q‖₂ ≤ V ≤ W, using zero mean. The elementary estimate gives sup ‖Qq‖₂ and its time L² norm at most (1+M)C. The remaining modes have both norms at most C by V and W. In particular

    ‖q‖ in space-time L² ≤ (2+M) C.

## 2. Recover the other components

Taking the scalar product with w kills transport. The right side is bounded by (M‖q‖₂ + ‖∇f‖₂)G by Poincaré. Hence

    ‖G‖₂,t ≤ [1+M(2+M)] C = B C.

Testing with −Δw, the transport term after integration by parts has absolute value at most M G²/2, from the product of ∂x w and ∂y w. Since G² ≤ L₀ D, the coupling adds at most M L₀ D. The forcing contributes at most ‖∇f‖₂ D. Using L₀ ≤ G yields

    ‖D‖₂,t ≤ C + (3/2) M B C = H C.

Next apply Δ and test with Δw. The projected pressure drops out. The transport term U ∂y Δw vanishes in the pairing. The two remaining terms are 2Uₓ ∂xy w and Uₓₓ ∂y w. Their pairings have absolute sum at most M(D² + GD) ≤ 2M G R. Here 2‖∂xy w‖₂ ≤ D by Fourier comparison, D² ≤ G R and D ≤ R. Integrating once by parts in the coupling gives at most

    ‖∇(Uₓ q)‖₂ R ≤ M(‖q‖₂ + ‖∇q‖₂)R ≤ 2M G R.

The forcing contributes at most ‖∇f‖₂ R. It follows that

    sup D ≤ C + 4M B C = J C.

## 3. Close the nonlinear estimate

Let X = Σ|ŵ(k)| with Euclidean vector lengths. Cauchy–Schwarz gives X ≤ 7D. Indeed the shell max |kᵢ| = n has 24n² + 2 points, so Σ |k|⁻⁴ ≤ 26 Σ n⁻² < 49. In the Fourier convolution for ∇(w·∇w), the multiplier is bounded by |p+q| |q| for input frequencies p,q. By symmetry of the product of amplitude magnitudes one can average this with |p+q| |p|. The average is at most |p|² + |q|². Young's convolution inequality and contractivity of P now give

    ‖∇f‖₂ ≤ 2 X D ≤ 14 D².

Consequently F ≤ 14 (sup D) ‖D‖₂,t ≤ 14 H J (d+F)². For d > 0, F starts at zero and varies continuously with T. If it first reaches d then d ≤ 56 H J d², contrary to the hypothesis. Thus F < d and sup D ≤ 2Jd on every such interval. The case d = 0 is the background itself.

The bound on D controls H² by zero mean. For clarity, higher Sobolev norms cannot blow up at a finite endpoint either. The sum of absolute Fourier coefficients of u is bounded by M+7D. For any integer r ≥ 3, splitting the Fourier weight between the two factors gives ‖u⊗u‖ in Hʳ at most Cᵣ(M+7D)‖u‖ in Hʳ by convolution. Testing the equation in Hʳ and integrating the divergence by parts bounds the growth rate of the squared norm by Cᵣ(M+7D)² times that norm after absorption of half the gradient dissipation. Grönwall and the local smooth existence theorem give continuation. Pressure is recovered from the periodic Poisson equation up to an additive function of time.

## 4. Where the argument breaks

For U = sin(nx) at the initial instant the shear acts on Δq+n²q. Keeping the old multiplier (Δ+1)q gives an extra term. Take q = sin y + sin(2x) cos y, w₂ = −2 cos(2x) sin y and w₃ = 0. This field is divergence free. The spatial average of

    −(Δ+1)q sin(nx) ∂y(Δ+n²)q

is 0 for n = 1 and 3 for n = 2. The script split.py checks both exactly. Changing the multiplier to Δ+4 restores cancellation for n = 2 but yields negative spectral weight s(s−4) at s = 1. This obstructs this argument. It is not a singularity.

There is a second barrier even at n = 1. The quadratic inequality for F permits arbitrarily large values once its two roots merge. For d above the threshold, continuity alone then supplies no upper bound. Controlling all large data would require an additional estimate or a different mechanism.

## 5. How the tools contributed

I supplied the equations, ansatz, observables and proof. The learned system did not independently derive the pressure projection or the decisive choice of multiplier. The recurrence worker found the seventh finite difference of the reciprocal threshold vanishing on 52 inputs and forecast all 16 withheld values. The degree-six polynomial above explains this exactly. Finite forecasts do not imply the PDE estimate.

The joint solver and Pathfinder were also applied to an earlier weighted-energy approach. In that experiment a numerical scan tried weights 1/(x+c) under the constraint yx/(x+c)² + (x+z)/(x+c) ≤ 1. The solver recovered c = y+z for the integer scan. Multiplying the slack by (x+y+z)² gives y(y+z), so the inequality holds for all positive inputs. This useful intermediate identity is independent of the polynomial proof above.

An exact Fourier test used the velocity (0,a sin x,b sin y−c sin x cos y). The modular engine recovered the instantaneous derivative

    2 (G²)′ = abc − 2a² − 2b² − 4c²

after the paired search missed it. For a=b=c>8 the gradient grows initially. This refutes a blanket monotonicity assumption. It says nothing about whether growth persists. The verification folder contains ten local algebra checks. These do not constitute formal verification of the analysis.

## Context

The official problem includes settings beyond this shear family. This file does not evaluate the correctness of announced breakdown proofs. For the statement see https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf . For related stability research see Li, Wei and Zhang, https://arxiv.org/abs/1801.05645 . No comparison of optimal thresholds is asserted.

For the polynomial estimate, the paired search also tried to reconstruct the gain x y z (1+x)² from samples, where x is shear amplitude, y a derivative estimate coefficient and z the input size. All four search modes missed it at the chosen budget. The modular engine separately reconstructed the combined multiplier (1+b M B)(1+c M B) from 256 queries, with B=(1+M)². This was checked symbolically before using b=3/2 and c=4 for H J. These are recoveries of algebra from supplied estimates, not an automated proof of the estimates.

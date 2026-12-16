# Exact quantum transfer through unequal links

**Result.** In a lossless three-site model, any two known positive couplings permit exact transport of an unknown qubit if ideal endpoint phase changes are available between fixed-duration pulses. The schedule depends on the apparatus alone. With selectable pairs of modes, the same method also changes the encoding. No measurements, thermal controls or successful-outcome filtering are used. This is a mathematical construction. It is neither a laboratory demonstration nor a claim of a new physical law.

## 1. What makes a transformation possible?

Suppose one device must take each pure input ψⱼ to a specified pure output φⱼ. With an unrestricted auxiliary system and arbitrary finite-dimensional unitaries, the exact condition is that some positive semidefinite matrix E with ones on the diagonal satisfies

    ⟨ψᵢ|ψⱼ⟩ = ⟨φᵢ|φⱼ⟩ Eᵢⱼ  for every i,j.

The device can be modeled as a unitary with a clean auxiliary input. A pure output forces the final joint vector to factor as φⱼ ⊗ eⱼ. Preservation of inner products gives the equation with E the Gram matrix of the auxiliary vectors. Conversely, factor E as a Gram matrix. The inputs and the corresponding joint outputs then have identical inner products, so the linear map on their span preserves norms and is well defined even for dependent inputs. Extend orthonormal bases, padding with unused dimensions as needed, to implement it by a unitary.

If the device must preserve arbitrary superpositions with the specified phases, use an isometry on the input space and a common final environment. For a matrix V this means V†V = I. A two-level state can be encoded in three levels. Compressing the entire three-dimensional space reversibly into two is impossible by rank. An unrestricted unitary on one closed system can take a given mixed state to another exactly when their eigenvalue lists coincide, by diagonalizing both. These are existence tests. Actual controls can further restrict reachability.

## 2. Why waiting can fail

In the one-excitation basis left, middle, right let the Hamiltonian, in units ℏ = 1, be

    H = [[0,a,0],[a,0,b],[0,b,0]],     Ω = √(a²+b²).

The vacuum is stationary. Assume a,b > 0 and the other sites start empty. Since H³ = Ω²H, the propagator is I − i sin(Ωt)H/Ω + (cos(Ωt)−1)H²/Ω². The maximum transition probability from left to right under uninterrupted evolution is

    4a²b²/(a²+b²)².

Equality to one requires a=b. With a=1,b=2 the ceiling is 16/25. The initial and final superposition phases matter even at a population peak.

## 3. A pulse compiler that removes the mismatch

At time π/Ω the bus is empty again for any input on the endpoints. The endpoint matrix is

    P = [[r,−s],[−s,−r]],   r=(b²−a²)/(a²+b²),   s=2ab/(a²+b²).

Let c=|r|, k=sign(r) with k=1 at zero. Applying diag(1,k) before P and diag(k,−1) after P gives

    R = [[c,−s],[s,c]],    c=cos β, s=sin β, 0<β≤π/2.

All phase gates in this note multiply excitation amplitudes and leave the vacuum fixed. D(z)=diag(1,z). Count uses of P only, allowing arbitrary ideal diagonal phases for free.

- For β=π/2 use one R. For β=π/4 use two.
- Otherwise take n=max(3,ceil(π/(2β))). Apply R a total of n−2 times. This gives (A,B)=(cos θ,sin θ) where θ=(n−2)β.
- Apply D(z), then R. Choose z=t+i√(1−t²), with

    x=cA,  y=sB,  t=(x²+y²−s²)/(2xy).

This is the relation recovered by the symbolic engine. It comes from requiring |x−yz|²=s². The solver using power features instead found t=(midpoint−target)/half-range. These are the same formula.

**Feasibility.** The possible magnitude of x−yz ranges from |cos(θ+β)| to cos(θ−β). For β<π/4, (n−1)β lies between π/2−β and π/2, while 0≤θ−β≤π/2−β. Thus the interval contains s. For β>π/4, θ=β, and |cos 2β|=2s²−1≤s≤1. This proves |t|≤1.

Write the resulting state as (u,v)=(cA−sBz,sA+cBz). Now |u|=s and |v|=c. Choose w=cu/(sv), apply D(w), then R. The left amplitude vanishes and the right amplitude is u/s. Finally multiply the right amplitude by s/u to obtain exactly +1.

**Minimality in this pulse model.** Write the incoming endpoint magnitudes as (cos α,sin α) with 0≤α≤π/2. If α+β≤π/2, the triangle inequality bounds the next right magnitude by sin(α+β). Otherwise the angle bound is automatic. Diagonal phases preserve magnitudes, so each pulse advances the angle by at most β. At least ceil(π/(2β)) pulses are necessary. For π/4<β<π/2 the two-pulse maximum right magnitude is 2sc<1, so three are necessary. This does not optimize arbitrary-duration or simultaneous controls.

**Example.** For links 1 and 2 use three pulses, each of duration π/√5. Immediately before the second effective R apply D(z) with z=(−7+i√975)/32. Before the third apply D(conjugate z). Finish with right phase (5+i√39)/8. The fixed sign corrections defining R are also required. The code uses rational pairs for complex numbers, with no floating point tolerance in the transfer checks.

The vacuum stays unchanged and the single excitation arrives with phase +1. By linearity α|000⟩+β₀|100⟩ becomes α|000⟩+β₀|001⟩ for every normalized pair α,β₀. The same statement holds when the two coefficients are vectors of an external reference. The original site is reset, so no copy remains.

## 4. Changing the encoding

Use two independent paths with links (1,2) and (3,1). Encode the unknown input as one excitation in a superposition of two sender modes. Route each to its receiver as above, with the other modes idle. Add an empty third receiver mode. The tested output is V times the input coefficients, with columns

    v₀ = (1,i,1)/√3,    v₁ = (−2,i,1)/√6.

These columns are orthonormal. We implement a real rotation on modes 0 and 1 with sine √(2/3), then a rotation on 1 and 2 with sine 1/√2, then multiply mode 1 by i. Each rotation uses two effective 1:2 pulses and phases. This requires selectable pairs, an empty intermediary and isolation of idle modes.

To see why, R D(z) R has first column (c²−s²z, cs(1+z)). For desired sine squared p choose Re z=p/(2c²s²)−1. This works for 0≤p≤4c²s². Remove the two first-column phases with row phases, using phase one for a zero entry. The unitary second column is now the real orthogonal complement times the determinant. Cancel the determinant by a phase on the second input. This gives the desired rotation.

For any fixed 0<c,s<1 the available angle interval contains a neighborhood of zero on the positive side. Split a larger angle into equal smaller angles and compose. Diagonal phases supply complex phases and angle signs. With arbitrary pair selection this implements any finite unitary by successive two-coordinate eliminations below its diagonal. An isometry follows by completing its columns to a unitary. The balanced case c=0 alone only swaps and rephases modes and needs another mixing operation for arbitrary encodings.

## 5. What fails without calibration

A single finite sequence of these pulses with phases fixed independently of the coupling ratio cannot transfer perfectly throughout an open interval of ratios. For physical pulses P every amplitude is a rational function of b/a. Vanishing left amplitude on an interval would force an identically zero numerator. At b=0 every pulse and phase is diagonal on the endpoints and the left magnitude remains one. This contradicts that identity. The compiler can accept unknown input states because its controls depend on known links. It cannot remove arbitrary uncertainty in the links with one exact finite schedule.

Likewise, if every allowed operation commutes with a conserved quantity, each sector's probability is fixed on the full closed system. Transferring an excitation between modes does not change an atomic nucleus. Silver and gold have different nuclear charge. The model contains no nuclear reaction dynamics, and it supplies no material conversion procedure.

## 6. Checks and context

The 64 by 64 grid covered 4,096 ordered link pairs and 2,519 distinct ratios. All endpoint amplitudes were exactly (0,1) after correction. The 1:1000 stress test used 786 pulses. The two-rail to three-mode test compared both encoded columns and the entire density matrix entangled with a reference. These are algebraic checks in the stated model. No robustness to decoherence, finite switching time, detuning or imperfect calibration is implied.

Related established results include Chefles, Jozsa and Winter on state transformations (https://arxiv.org/abs/quant-ph/0307227), Christandl et al. on state transfer (https://arxiv.org/abs/quant-ph/0309131), and Reck et al. on unitary synthesis (https://doi.org/10.1103/PhysRevLett.73.58). I supplied the physical assumptions and proofs. The software recovered and checked selected relations. No claim of novelty or independent experimental validation is made.

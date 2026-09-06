"""Exact finite monitoring/reciprocal-feedback benchmark.

Related to the KTM construction, not a numerical implementation of the full
Tilloy-Diosi mass-density field theory. No empirical or novelty claim.
Python + NumPy + SciPy. Run to regenerate gravity_feedback_checks.json.
"""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.special import expit
from scipy.constants import G,hbar

RNG=np.random.default_rng(20260905)


def analytical_kernel(za,zb,t,sa,sb,g):
    da=za[:,None]-za[None,:]
    db=zb[:,None]-zb[None,:]
    e=za*zb
    ca=1/(8*sa)+g*g*sb/2
    cb=1/(8*sb)+g*g*sa/2
    return np.exp(-t*(ca*da*da+cb*db*db)-1j*g*t*(e[:,None]-e[None,:]))


def quadrature_kernel(za,zb,t,sa,sb,g):
    # Actual Gaussian Kraus integration, factored by the independent channels.
    nodes,weights=hermgauss(64)
    result=np.ones((len(za),len(za)),dtype=complex)
    for source,target,s in [(za,zb,sa),(zb,za,sb)]:
        kernel=np.zeros_like(result)
        for n,w in zip(nodes,weights/np.sqrt(np.pi)):
            r=np.sqrt(2*s*t)*n
            k=np.exp(source*r/(2*s)-t/(4*s)-1j*g*target*r)
            kernel+=w*np.outer(k,k.conj())
        result*=kernel
    return result


def matrix_checks():
    maximum=0.
    minimum_eigenvalue=1.
    for spectators in [1,2,4]:
        za=np.tile([1.,1.,-1.,-1.],spectators)
        zb=np.tile([1.,-1.,1.,-1.],spectators)
        for t,sa,sb,g in [(.1,.2,.7,1.),(.4,1.,.3,.8),(.7,.5,.5,1.)]:
            exact=analytical_kernel(za,zb,t,sa,sb,g)
            integrated=quadrature_kernel(za,zb,t,sa,sb,g)
            maximum=max(maximum,float(np.max(abs(exact-integrated))))
            assert np.allclose(np.diag(exact),1,atol=1e-13)
            # A positive Schur kernel with diagonal 1 defines a CPTP map.
            minimum_eigenvalue=min(minimum_eigenvalue,float(np.linalg.eigvalsh(exact).min()))
            for _ in range(10):
                psi=RNG.normal(size=len(za))+1j*RNG.normal(size=len(za))
                psi/=np.linalg.norm(psi)
                state=np.outer(psi,psi.conj())
                output=exact*state
                assert abs(np.trace(output)-1)<1e-12
                assert np.linalg.eigvalsh(output).min()>-1e-12
                # Feedback alone only changes phases, even on entangled states.
                ra,rb=RNG.normal(size=2)
                phase=np.exp(-1j*g*(zb*ra+za*rb))
                assert np.allclose(abs(phase*psi)**2,abs(psi)**2,atol=1e-14)
    assert maximum<1e-11
    assert minimum_eigenvalue>-1e-11
    return dict(kernel_cases=9,random_joint_states=90,
        maximum_quadrature_error=maximum,minimum_kernel_eigenvalue=minimum_eigenvalue,
        feedback_only_branch_weights='unchanged in all tested states')


def record_preparations():
    plus=np.array([1.,1.])/np.sqrt(2)
    minus=np.array([1.,-1.])/np.sqrt(2)
    ensembles=[[(.5,np.sqrt([.9,.1])),(.5,np.sqrt([.1,.9]))],[(.8,plus),(.2,minus)]]
    def probability(ensemble,r,t=1.,s=.5):
        eigen=np.array([1.,-1.])
        likelihood=np.exp(-(r-eigen*t)**2/(2*s*t))/np.sqrt(2*np.pi*s*t)
        return sum(w*np.dot(abs(v)**2,likelihood) for w,v in ensemble)
    worst=max(abs(probability(ensembles[0],r)-probability(ensembles[1],r)) for r in np.linspace(-5,5,101))
    assert worst<1e-14
    return dict(maximum_record_density_difference=worst,
                claim='Both preparations have identical accessible-record statistics.')


def localization():
    records=[]
    initial=.2
    count=200000
    for tau in [.5,2.,10.]:
        # Exact Gaussian-mixture sampler for the stipulated Kraus/Born law.
        # The latent label is a sampling device, not a Born-rule derivation.
        label=np.where(RNG.random(count)<initial,1.,-1.)
        # S=1, t=tau, with record R=Z*t+sqrt(S*t)*normal.
        r=label*tau+np.sqrt(tau)*RNG.normal(size=count)
        posterior=expit(np.log(initial/(1-initial))+2*r)
        standard_error=posterior.std(ddof=1)/np.sqrt(count)
        z=(posterior.mean()-initial)/standard_error
        assert abs(z)<5
        records.append(dict(time_over_noise=tau,trials=count,mean_plus_weight=float(posterior.mean()),
            mean_weight_z=float(z),fraction_above_99_percent_certainty=float(np.mean((posterior>.99)|(posterior<.01))),
            fraction_classified_plus=float(np.mean(posterior>.5))))
    return records


def tradeoff():
    ratios=[]
    for sa in np.logspace(-3,3,51):
        for sb in np.logspace(-3,3,51):
            ga=1/(2*sa)+2*sb
            gb=1/(2*sb)+2*sa
            ratios.append(ga*gb/4)
            assert ga*gb>=4-1e-12
    equal=1/(2*.5)+2*.5
    assert equal==2
    # Parameter-eliminated witness for paired, unconditional interference tests.
    phase=1.
    hypothetical_visibility=.9
    witness=np.sqrt((-np.log(hypothetical_visibility))**2)
    assert witness<phase
    # Delta-force feedback: Gamma_monitor * momentum_variance_rate = f^2/2.
    f=2.3
    checked=[]
    for s in [.01,.1,1.,10.]:
        gamma=1/(2*s)
        variance_rate=f*f*s
        assert np.isclose(gamma*variance_rate,f*f/2)
        count=200000
        residual=f*np.sqrt(s)*RNG.normal(size=count)
        relative_error=abs(residual.var(ddof=1)/variance_rate-1)
        assert relative_error<5*np.sqrt(2/(count-1))
        checked.append(dict(noise=s,monitoring_rate=gamma,
            momentum_variance_rate=variance_rate,MC_relative_variance_error=float(relative_error)))
    return dict(parameter_pairs=2601,minimum_sampled_product_over_bound=float(min(ratios)),
        exact_symmetric_saturation_gamma_A=equal,exact_symmetric_saturation_gamma_B=equal,
        hypothetical_test=dict(gravity_phase_radians=phase,visibility_A=hypothetical_visibility,
            visibility_B=hypothetical_visibility,geometric_mean_log_loss=float(witness),
            compatible_with_benchmark=False,measured_data=False),
        noise_variance_checks=checked)


def geometry():
    mass_a=mass_b=1e-14
    a=b=1e-6
    distance=1e-4
    k=2*G*mass_a*mass_b/distance**3
    lam=k*a*b
    g=lam/hbar
    s=1/(2*g)
    gamma=2*g
    f=k*a
    d_feedback=f*f*s
    d_monitor=hbar*hbar/(4*b*b*s)
    # Coherent phase calibrated with the other mass in a fixed Z branch.
    # At the symmetric minimum, visibility exp(-Gamma*t) and phase=2*g*t.
    return dict(scope='Hypothetical point-center approximation; no feasibility or experimental exclusion claimed.',
        mass_A_kg=mass_a,mass_B_kg=mass_b,half_separation_A_m=a,half_separation_B_m=b,
        center_distance_m=distance,K_N_per_m=k,lambda_J=lam,g_per_s=g,
        symmetric_noise_seconds=s,dephasing_rate_per_s=gamma,coherence_efold_seconds=1/gamma,
        force_half_difference_N=f,
        feedback_momentum_variance_rate=d_feedback,
        monitoring_momentum_variance_rate=d_monitor,
        total_noise_heating_W=(d_feedback+d_monitor)/(2*mass_b),
        relative_phase_radians_at_efold=2*g/gamma,
        visibility_at_one_radian=float(np.exp(-1)))


if __name__=='__main__':
    result=dict(status='all checks passed',seed=20260905,
        scope='Audit of stipulated monitoring and reciprocal feedback; known framework, no physical discovery.',
        quantum_channel=matrix_checks(),readable_records=record_preparations(),
        localization=localization(),tradeoff=tradeoff(),geometry=geometry())
    Path(__file__).with_name('gravity_feedback_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

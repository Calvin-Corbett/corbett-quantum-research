# A first model with the textbook rules open to change

5 September 2026. Working research, not a confirmed discovery.

You asked us to stop treating textbook quantum mechanics as the rulebook that every possible explanation must obey. This time, I changed the rule for how the system evolves and tested what happens.

Imagine a detector that can settle on red or blue. Add a fluctuating physical influence that sometimes pushes toward red and sometimes toward blue. The detector's own instability amplifies those pushes. When it reaches either endpoint, it stays there.

I wrote down an exact mathematical version of that idea. The simulation follows the movement until it reaches an endpoint. It does not first flip a coin weighted with the desired red/blue chances and then pretend to explain that answer.

In this little model, a run reaches one definite endpoint in finite time with probability one. At a particular balance between the detector's amplification rate and the fluctuation rate, a preparation expected to give red 20% of the time does give red 20% of the time. Other starting proportions work too.

**There is a catch: I deliberately chose the model to achieve that probability match.** We have not explained from real particle physics why nature would choose these equations or that balance. The rule that makes the endpoint permanent is also an explicit new assumption.

## The useful prediction: pausing can change the result

The detector and the extra influence develop a relationship during the process. If we stop the detector's response while the influence keeps changing, that relationship partly fades. Restarting can therefore change the final red/blue frequencies.

For one calculated example:

| Procedure | Predicted chance of red |
|---|---:|
| Let the process finish without a pause | 20% |
| Pause for twice the influence's memory time, then restart | About 14.26% |

These are **predictions of our invented model**, not measured results. We do not yet know what physical duration the model's memory time would correspond to. A real test would also need to show that we can interrupt the interaction in the way the model assumes.

The calculation matters because it gives an alternative to textbook evolution a consequence that can be checked. Getting the final frequencies right in one situation does not guarantee that the mechanism behaves correctly when the experiment changes.

Researchers already study related modifications of quantum evolution, including models with noise that retains memory. We have not established that our particular combination is new. The detailed note credits that work and separates the existing ideas from the calculation performed here.

## Where dark matter might enter

You asked whether a video about possible dark matter could identify a missing piece. It could be relevant if the discovery points to a field or interaction that actually supplies the extra physical influence. But we do not know which video or candidate it concerns yet.

Finding another kind of matter would not by itself explain why a detector settles on one outcome. We would need to calculate how that matter interacts with the detector and whether it produces the behavior above. Naming an unknown influence “dark matter” would not explain it.

Researchers have already considered this possibility: [a 2023 paper by Snoke and Maienshein](https://doi.org/10.3390/e25111489) lists dark matter as a possible source of fluctuations in a proposed collapse mechanism. It is a hypothesis, with no established dark-matter cause.

There is also a practical connection: [XENONnT, a dark-matter detector, has been used to constrain proposed quantum-collapse effects](https://doi.org/10.1103/2jm3-4976). That experiment tests ideas about collapse; it has not established that dark matter causes collapse.

## What we have, and what is missing

We now have a small, explicit replacement for one textbook rule, a definite outcome in that model, and a calculated way its predictions differ when the process is paused. The simulation checks passed.

We still need a real physical origin for the added influence and the detector law. We also need to handle many possible outcomes, entanglement, interference, energy exchange, and real experimental bounds. The model is a research prototype, not a solution of the full measurement problem.

The next meaningful step is to connect a proposed physical field to these kinds of dynamics and test the resulting predictions. The [textbook_reopening_note.md](textbook_reopening_note.md) contains the equations, proofs, references, and links to both sets of reproducible checks.

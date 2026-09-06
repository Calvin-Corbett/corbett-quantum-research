# What the next check showed

Calvin Corbett's measurement investigation — 5 September 2026

We tested whether adding genuine, readable copies of a result fixes the weakness in our earlier example. It does not.

Imagine a quantum detector with 1,000 possible labels. Test each labelled input separately, and it gives the expected label 99.6004% of the time. It can make as many agreeing copies of its result as we want. Repeating the measurement on the system also repeats that result perfectly.

Now prepare a special quantum superposition using only the first 500 inputs. The intended measurement can report only labels 1–500. Our mathematical detector reports only labels 501–1,000. Every copy agrees with that report.

The detector is performing a valid measurement. The calibration tests have misidentified exactly what it measures. Small discrepancies on many individual inputs can combine into a large discrepancy on a quantum superposition.

**The useful lesson: agreement between copies cannot, by itself, establish that we have identified the right measurement.** Copies carry the same information; they are not independent checks of the device.

The literature search found that the core reflection-based effect was already proved in [Puchała and colleagues' 2018 paper, Corollary 4](https://arxiv.org/html/1804.05856v2#S6.SS2). We should credit that result, not call it our discovery. We worked out how it fits our investigation by adding repeatable records and checking the earlier survival condition. The calculations passed their numerical checks. Whether this combined application is new or publishable is unestablished.

This helps us avoid an unsupported step in an explanation of measurement: going from “the individual possibilities look stable and the records agree” to “we have reliably identified the entire set of alternatives.” We now know that more copies alone cannot justify that step.

Your main question remains: why does one actual result happen? This calculation does not answer it. The complete quantum description of the detector still contains a superposition of its possible records. The next research question is what physical condition controls the whole family of alternatives and preserves that control through successive interactions. That would address the mathematical description of possible events; selecting one actual event would still require its own argument.

The technical proof, assumptions, source comparison, and verification details are in `readable_records_note.md`. The numbers for 1,000 labels come from exact formulas, rather than a 1,000-state simulation or a physical experiment.

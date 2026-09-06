# Research update in everyday language

Calvin Corbett's measurement research — 5 September 2026

We are still trying to explain why a quantum experiment gives one actual answer. Your broader question—whether a missing kind of mathematics is needed—remains part of the search.

I checked a [2026 paper](https://arxiv.org/abs/2605.07090) that explicitly leaves imperfect interactions for future work. Its single-history interpretation also assumes that one history happens (§8).

I worked on the imperfect-interaction question. Before a theory can explain a dependable measurement, it needs to explain what can survive contact with the surroundings.

Here is the catch: looking reliable on average is a weaker promise than being reliable in every allowed situation. In a toy quantum model, an equally weighted test over a million possible surroundings gives the expected answer 999,999 times. In the remaining situation, it always gives the opposite answer. Making that exception rarer does not make that particular failure smaller.

I then developed a possible proof of a stronger guarantee. Suppose we start a quantum system in one specified condition. If its surroundings can never scramble it much—even when they vary unpredictably—then those situations must all lead to nearly the same final condition. The system can still undergo a predictable change. The guarantee does not get worse just because the surroundings become larger.

The proof and computer checks agree so far. We have not established that nobody has proved this elsewhere, and it has not had independent review.

This helps with one ingredient of measurement: reliability. It does not make an outcome happen, choose between possible outcomes, or establish a new number class. Even doing nothing can preserve a condition perfectly without recording anything.

The next question is whether several such reliable possibilities can fit together into one consistent description of a real measuring device. The separate question of why one possibility actually happens remains open in our work.

The detailed argument, code, and results are in `record_survival_bundle.zip`.

# Reinforcement Learning

Applied research on how agents learn to make sequential decisions from interaction. Studies connect policy optimization, exploration, and credit assignment to design choices that affect training and evaluation.

## Research focus

- **Observation design.** Determine what information the policy needs to choose an action and when recent observations can resolve ambiguity.
- **Policy optimization.** Examine how noisy return estimates and choices such as discounting affect policy updates and training stability.
- **Evaluation.** Compare policies against explicit baselines under a fixed interaction budget. Use learning curves and variation across seeds to distinguish consistent improvement from an unusually successful run.

## Studies

| Study | Method | Research question |
| --- | --- | --- |
| [Atari Pong Agent](policy_gradient/atari_pong_agent/) | Policy gradient | How does access to recent frames affect learning and paddle control when the direction of the ball is ambiguous in a single frame? |


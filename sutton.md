# Rich Sutton's Practical Philosophy of Intelligence

This is a synthesized article rather than a literal complete-works index. Richard Sutton has hundreds of papers, but the recurring wisdom is surprisingly compact: build systems that learn, verify, predict, plan, and improve from their own experience, while minimizing brittle human hand-design.

Sutton's most famous short essay, "The Bitter Lesson," says that the long-run winners in AI are not systems packed with human insight, but general methods that scale with computation. Search and learning repeatedly beat hand-coded knowledge. The lesson is "bitter" because researchers naturally want their own domain understanding to matter. Historically, it often helps in the short run, then becomes a ceiling.

But Sutton's broader body of work contains a larger worldview. The bitter lesson is only one piece. Across temporal-difference learning, Dyna, options, general value functions, verification, continual learning, reward, and the "era of experience," Sutton keeps returning to the same deep principle:

> Intelligence should not be built mainly by putting knowledge into a system. It should be built by giving the system ways to acquire, test, organize, and improve knowledge for itself.

## 1. Prefer General Methods That Scale

The bitter lesson: methods that exploit computation through search and learning dominate methods that rely on human-built structure. Sutton points to chess, Go, speech recognition, computer vision, and other areas where hand-designed expertise looked strong until scalable learning/search methods overtook it.

The practical rule:

> Do not ask, "What human knowledge can I encode?" Ask, "What learning or search process will keep improving as compute, data, and experience increase?"

This does not mean human insight is useless. It means human insight should usually be aimed at designing better learning machinery, better objectives, better environments, better verification, and better compute leverage, not at hard-coding the final answers.

Reference: Sutton, "The Bitter Lesson" (2019), listed on his publications page as a short Incomplete Ideas essay; see also summaries and citations in Sutton's publication list.  
https://incompleteideas.net/publications.html

## 2. Verification Is the Key to Scalable Knowledge

In 2001, Sutton wrote "Verification, The Key to AI." Its central claim is simple and powerful: an AI system can create and maintain knowledge only to the extent that it can verify that knowledge itself.

This is the less famous sibling of the bitter lesson. If the system cannot check whether its beliefs or actions work, then humans must constantly inspect, correct, and maintain it. That does not scale. Search-based systems work well partly because they can verify candidate choices internally: a chess engine evaluates moves by search, not by waiting for a human to bless each one.

Modern coding agents make this point obvious. An agent that can run tests, compile, lint, execute code, inspect failures, and revise has a real learning loop. An agent that only emits text has a much weaker loop.

The practical rule:

> A domain becomes fertile for AI when outputs can be checked cheaply, reliably, and repeatedly.

Reference: Sutton, "Verification, The Key to AI" (2001), mirrored/excerpted in Igor Garay's Richard Sutton notes.  
https://igaray.github.io/cse/ai/richard_sutton.html

## 3. Learning From Experience Beats Imitating Humans

In "Welcome to the Era of Experience," David Silver and Sutton argue that the current "era of human data" is limited. Training on human-generated text can reproduce human capabilities, but it cannot reliably exceed the boundary of what humans already know. For superhuman discovery, agents need their own streams of experience: action, observation, feedback, and long-horizon adaptation.

Their contrast is sharp:

> Human-data systems imitate what people have written or judged. Experiential systems interact with environments and learn from consequences.

The practical rule:

> The next frontier is not merely bigger datasets. It is agents that generate better data by acting in the world.

Reference: Silver and Sutton, "Welcome to the Era of Experience" (2025 preprint/chapter).  
https://ai.williamtheisen.com/static/pdf/era_of_experience.pdf

## 4. Rewards Should Be Grounded in Consequences

Sutton's reinforcement-learning worldview puts reward at the center, but not in the shallow sense of "give the model points." The important idea is that objectives should connect to real consequences in the environment.

Silver and Sutton argue that human preference judgments are often "prejudgements": a human guesses whether an action is good before seeing its consequences. Grounded rewards instead come from what actually happens: test results, code execution, health metrics, scientific measurements, profit/loss, energy use, game outcome, or other environmental signals.

The practical rule:

> Do not merely ask humans whether an answer sounds good. Whenever possible, connect learning to measurable consequences.

References:

- Silver and Sutton, "Welcome to the Era of Experience."  
  https://ai.williamtheisen.com/static/pdf/era_of_experience.pdf
- Silver, Singh, Precup, and Sutton, "Reward is Enough," Artificial Intelligence 299, 2021.  
  https://www.sciencedirect.com/science/article/pii/S0004370221000862

## 5. Prediction Is a Primitive Form of Knowledge

Sutton's work repeatedly treats prediction as central to intelligence. Temporal-difference learning is about learning predictions from experience before final outcomes are known. General value functions extend this idea: an agent can learn many predictions about future signals under many possible policies.

This yields a grounded notion of knowledge. Instead of "knowledge" as static facts inserted by humans, knowledge becomes a large web of testable predictions about experience: what will happen, when, under which actions.

The practical rule:

> A useful intelligent system should constantly ask, "What do I expect to happen next, and was I right?"

References:

- Sutton and Barto, Reinforcement Learning: An Introduction.  
  https://incompleteideas.net/book/bookdraft2018mar21.pdf
- Modayil, White, and Sutton, "Multi-timescale Nexting in a Reinforcement Learning Robot," Adaptive Behavior, 2014; Sutton publication list.  
  https://incompleteideas.net/publications.html

## 6. Planning and Learning Should Be Integrated

Sutton's Dyna architecture is one of his cleanest ideas: learning, planning, and acting should not be separate modules. An agent learns a model from experience, uses the model to simulate experience, updates its values from both real and simulated experience, and acts reactively in the world.

This is a recurring Sutton pattern: do not choose between model-free learning, model-based planning, and acting. Build loops where they strengthen each other.

The practical rule:

> Use real experience to improve the model; use the model to create useful simulated experience; use both to improve action.

Reference: Sutton, "Dyna, an Integrated Architecture for Learning, Planning, and Reacting," 1991, listed in Sutton's publications.  
https://incompleteideas.net/publications.html

## 7. Temporal Abstraction Matters

Humans do not reason only in primitive actions. We think in temporally extended actions: walk to the station, cook dinner, write a paper, run an experiment. Sutton's options framework formalized this idea in reinforcement learning.

Temporal abstraction lets agents plan and learn at multiple timescales. Without it, long-horizon tasks become too slow and too detailed. With it, agents can reuse skills and reason over meaningful chunks of behavior.

The practical rule:

> Intelligence needs actions at the right scale, not only more primitive actions.

Reference: Sutton, Precup, and Singh, "Between MDPs and Semi-MDPs: A Framework for Temporal Abstraction in Reinforcement Learning," Artificial Intelligence, 1999; Sutton publication list.  
https://incompleteideas.net/publications.html

## 8. Continuing Problems Are More Fundamental Than Episodic Ones

Sutton has long emphasized continual, online learning. Real intelligence does not live in neatly reset episodes. It exists in a stream. The agent must keep learning as the world changes, without losing plasticity.

This matters for today's AI systems. A chatbot session is a short episode. A useful assistant, robot, scientist, or organization-level agent needs memory, adaptation, and long-horizon improvement across months or years.

The practical rule:

> Design agents for streams of experience, not just isolated prompts.

References:

- Silver and Sutton, "Welcome to the Era of Experience."  
  https://ai.williamtheisen.com/static/pdf/era_of_experience.pdf
- Sutton, Bowling, and Pilarski, "The Alberta Plan for AI Research," arXiv, 2022/2023.  
  https://arxiv.org/abs/2208.11173

## 9. Keep Plasticity Alive

Recent Sutton-linked work on continual learning emphasizes "loss of plasticity": neural networks trained for a long time can lose the ability to learn new things. This is a serious obstacle for lifelong agents. Some work from Sutton and collaborators explores reinitialization and continual backpropagation to maintain diversity and learning capacity.

The practical rule:

> A system that learns forever must also preserve its ability to keep learning.

Reference: Sutton publications page entries on loss of plasticity, continual backpropagation, and selective reinitialization.  
https://incompleteideas.net/publications.html

## 10. AI Should Discover Its Own Representations

Sutton has consistently been skeptical of relying too heavily on human-designed representations. The bitter lesson applies here too: hand-built features help early, but learned representations scale better. The agent should learn what distinctions matter from prediction, control, and experience.

The practical rule:

> Do not freeze the ontology too early. Let the system learn what state, features, and abstractions are useful.

References:

- Sutton and Barto, Reinforcement Learning: An Introduction.  
  https://incompleteideas.net/book/bookdraft2018mar21.pdf
- Mahmood and Sutton, "Representation Search through Generate and Test," listed in Sutton's publications.  
  https://incompleteideas.net/publications.html

## 11. Build Complete Agents, Not Isolated Tricks

The Alberta Plan frames AI research around complete agents: systems with perception, state, value, world models, planning, and continual learning. Sutton's view is that many questions only make sense inside a whole agent. Representation learning, option discovery, exploration, prediction, planning, and reward are deeply coupled.

The practical rule:

> Study learning mechanisms in the context of agents that act, observe, and pursue goals over time.

Reference: Sutton, Bowling, and Pilarski, "The Alberta Plan for AI Research."  
https://arxiv.org/abs/2208.11173

## 12. Human-Like Thought Is Not the Goal

In "Welcome to the Era of Experience," Silver and Sutton argue that human language is unlikely to be the optimal medium of thought. Current language-model reasoning often imitates human chains of thought, but agents may discover better internal forms: symbolic, distributed, continuous, differentiable, or alien-to-us computational procedures.

This is another version of the bitter lesson: do not assume that "how humans think they think" is the best template.

The practical rule:

> Optimize for effective thinking, not human-looking thinking.

Reference: Silver and Sutton, "Welcome to the Era of Experience."  
https://ai.williamtheisen.com/static/pdf/era_of_experience.pdf

## The Sutton Stack

If you compress Sutton's worldview into an engineering checklist, it looks like this:

1. Use general methods that scale with compute.
2. Give the system real experience, not only human examples.
3. Ground learning in consequences.
4. Make verification cheap and internal.
5. Learn predictions continually.
6. Integrate learning, planning, and acting.
7. Use temporal abstraction.
8. Preserve plasticity over long lifetimes.
9. Let representations be discovered.
10. Build complete agents in streams, not static predictors in episodes.

The bitter lesson is the headline, but the deeper Sutton lesson is this:

> Intelligence scales when knowledge is not hand-maintained by humans, but continually produced, tested, revised, and organized by the agent's own interaction with the world.

That is the through-line from temporal-difference learning to Dyna, from options to general value functions, from verification to the Alberta Plan, from "Reward is Enough" to the "Era of Experience."


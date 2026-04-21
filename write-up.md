# Daily Reflection Tree: Design Rationale

This document explains the psychology, structure, and design trade-offs made in building the Daily Reflection Tree.

## Psychological Grounding
The reflection tree is designed to map an employee's day onto three psychological axes in sequence. The goal is to move the person from an assessment of what happened to them, toward what they put into the world, and finally into an understanding of who they were serving.

1. **Axis 1: Locus of Control (Victim vs. Victor)**
   - *Sources:* Julian Rotter's Locus of Control (1954); Carol Dweck's Growth Mindset (2006).
   - *Implementation:* The tree doesn’t ask "are you a victim or a victor?" Instead, it zeroes in on moments of behavioral friction. When something unexpected disrupts flow, an individual's dominant narrative reveals their locus. The questions focus on whether their immediate reaction is to adapt to the problem (internal locus) or to complain about structural issues (external locus). The reflection points then seek to highlight agency without dismissing real external challenges.

2. **Axis 2: Orientation (Entitlement vs. Contribution)**
   - *Sources:* Psychological Entitlement (Campbell et al., 2004); Organizational Citizenship Behavior (Organ, 1988).
   - *Implementation:* Entitlement is effectively invisible from the inside; it just feels like "fairness". The questions bypass the word "entitlement" entirely and instead ask about energy sources during discretionary effort. Do they help others because they find it intrinsically rewarding to move the team forward, or are they keeping score and waiting for external validation? 

3. **Axis 3: Radius (Self-Centric vs. Altrocentric)**
   - *Sources:* Maslow's Self-Transcendence (1969); Perspective-Taking (Batson, 2011).
   - *Implementation:* When stressed, human focus naturally shrinks to self-preservation. This axis asks the user to explicitly define the beneficiary of their hardest task. Widening their lens to external stakeholders or team members often contextualizes the stress, effectively neutralizing the suffering that comes with narrow self-focus.

## Design of the Branching and Questions

### Why these specific questions?
I chose questions that capture realistic 7:00 PM exhaustion. I purposefully avoided leading questions with obvious "right" answers in corporate speak. For instance, in Axis 3, instead of asking "Are you a team player?" the tree asks what caused the narrowing of their scope—giving them valid, reasonable choices like "I was completely overwhelmed by my own task list." A tree that allows people to be honest is far more valuable than one that forces them into performative alignment.

### Branching Architecture and Trade-offs
The tree uses a multi-layered branching strategy:
- **Phase 1: Diagnosis.** The opening question on an axis (e.g., *n3_axis1_q1*) categorizes their broad sentiment.
- **Phase 2: Contextual Drill-down.** The tree routes them to a follow-up question perfectly contextualized to their first answer. If they felt overwhelmed, it asks them about "the unexpected happening." If they were driving the pace, it asks them about "friction." 
- **Phase 3: Re-convergence.** Instead of endlessly branching outward (which would require hundreds of nodes), the tree converges on a single decision check for the axis, tallies the explicit signals ("internal" vs "external"), and provides a tailored reflection.

*Trade-off:* I chose to enforce sequential passage through all three axes rather than creating completely disjointed parallel universes. This keeps the experience cohesive as a single conversation but requires bridges that can elegantly connect the end of Axis 1 to the beginning of Axis 2, regardless of how they traversed Axis 1.

## What I'd Improve with More Time
- **Nuanced Sentiment Analysis through Signals:** With more time, I would expand the JSON signal schema to handle weighting (e.g., "axis1_internal: 2") to differentiate mild preferences from strong convictions.
- **Deeper Historical State:** Currently, the tree is episodic—it looks at today. A more sophisticated system would remember yesterday. For example: "Yesterday you mentioned being frustrated by external demands. Today you took the wheel. What changed?"
- **Adaptive Bridges:** I would create highly conditional bridges that dynamically insert text depending on exactly which reflection node a user just exited, creating completely seamless conversational connective tissue between the axes.

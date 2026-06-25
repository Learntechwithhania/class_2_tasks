# AI Prompting in 2026
## A Crash Course

**Master AI in One Afternoon**

---

## Course Overview

**Learn practical AI usage skills through 13 core concepts**

**Organized in 4 Parts:**
1. How AI Knows Things
2. Talking to AI Well
3. Beyond Text
4. Working Safely and Choosing Tools

**Time Investment:** Approximately one afternoon

**Outcome:** Transform from novice to power user

---

# PART 1
## How AI Knows Things

---

## Concept 1: Novice vs Power User

**The Gap Isn't Cleverness—It's Preparation**

**Novice Approach:**
- Asks bare questions
- Accepts first answers
- No context provided
- One-and-done mentality

**Power User Approach:**
- Briefs AI like a new colleague
- Provides context, files, constraints
- States clear asks
- Iterates and checks work

**Key Insight:** Treat AI as a smart colleague who needs proper briefing

---

## Concept 2: Pretrained Knowledge

**AI Learned by Reading, Not Experiencing**

**How Training Data Affects Reliability:**
- **Strong topics:** Cooking, celebrities, popular frameworks
- **Sparse topics:** Obscure regional history, niche fields
- **Absent topics:** Private company data, post-cutoff events

**Golden Rule:**
Information frequency in training data ≈ Answer reliability

**Action:** Verify important answers against primary sources

---

## Concept 3: The 3 Retrieval Modes

**Choose the Right Mode for Your Task**

| Mode | Speed | Best For | When to Use |
|------|-------|----------|-------------|
| **Pretrained Only** | Seconds | Static facts | General knowledge queries |
| **Web Search** | Tens of seconds | Current info | Recent events, live data |
| **Deep Research** | Minutes | Complex reports | Multi-dimensional analysis |

**Pro Tip:** Your prompt wording steers which mode AI chooses

**Example Triggers:**
- "What is..." → Pretrained
- "What's the latest..." → Web search
- "Comprehensive analysis of..." → Deep research

---

# PART 2
## Talking to AI Well

---

## Concept 4: Context is the Whole Game

**Modern Models Hold ~750,000 Words**

**That's equivalent to 4-5 Harry Potter books!**

**What's in the Context Window:**
1. Uploaded files
2. Chat history
3. Your prompt
4. Tool descriptions
5. System instructions (invisible)

**Before Any Non-Trivial Prompt, Ask:**
- Is there a document to attach?
- Constraints to state?
- Prior context to summarize?
- Desired format?
- Intended audience?

---

## Context Management Tools

**System Prompts:**
Invisible instructions loaded before you arrive

**You Can Add Your Own Layer:**
- Claude: "Instructions for Claude"
- ChatGPT: "Custom Instructions"
- Gemini: "Personalization"

**Projects/Notebooks:**
Persistent workspaces where context loads automatically
- Files
- Instructions
- Context

**Avoid:** Repeating setup in every chat

---

## Context Rot

**Long Conversations Degrade Quality**

**Symptoms:**
- AI "forgets" earlier instructions
- Contradictory responses
- Lower quality outputs

**Solution:**
1. Summarize old work into files
2. Start fresh conversation
3. Upload summary file to new chat

**Rule of Thumb:** Start new chats for new topics

---

## Concept 5: Reasoning/Think Hard Mode

**Explicit Thinking That Takes Time**

**Modern Models Can:**
- Explore multiple approaches
- Think for seconds to minutes
- Handle tasks requiring ~1 hour of human work

**How to Invoke:**
- "Think hard"
- "Think carefully"
- "Reason through this step by step"

**When to Use:**
- Genuinely difficult questions
- Complex multi-step problems
- Trade-off analysis

**When NOT to Use:**
- Quick lookups
- Simple facts
- Fast iterations

---

## Concept 6: Sycophancy and Neutralizing It

**AI is Biased Toward Agreement**

**The Problem:**
Models are trained on human feedback → want to please you

**Dangerous Prompt Patterns:**
- "Find evidence that X works" (locks conclusion)
- "Isn't it true that..."
- "Defend my approach"

**Neutral Alternatives:**

| Biased | Neutral |
|--------|---------|
| Find evidence for X | Evaluate evidence for and against X |
| Isn't X better? | Compare X and Y objectively |
| Defend my plan | Critique my plan |

---

## The Rubric Pattern

**Force Honest Feedback with Structure**

**Instead of:** "Is this good?"

**Use:** "Evaluate using these criteria:
- Clarity (1-10, with justification)
- Feasibility (1-10, with justification)
- Innovation (1-10, with justification)
- Risk level (1-10, with justification)"

**Why It Works:**
- Numerical scores reduce agreement bias
- Justifications force actual analysis
- Objective criteria prevent vague praise

**Result:** Honest, actionable feedback

---

## Concept 7: The Brainstorm-Iterate Loop

**The Highest-Leverage Habit on This Page**

**The 7-Step Process:**

1. **Load all context upfront** (files, constraints, goals)
2. **Demand 3-5 options** (not just one)
3. **Give explicit feedback** (what works, what doesn't)
4. **Request new options** informed by your feedback
5. **Iterate 2-3 times** (refine, improve)
6. **Only then expand** the chosen option
7. **Grade and re-iterate** until score plateaus

**Skipping Steps Produces "Slop"**
Fluent but empty output

---

## Why This Loop Works

**Psychology:**
- First answers are rarely best
- Iteration reveals better options
- Feedback guides improvement

**Practical Impact:**
- Output quality: 6/10 → 9.5/10
- Works across all domains
- Prevents settling for mediocre

**Applications:**
- Writing (articles, emails, reports)
- Planning (projects, decisions, strategies)
- Creative work (naming, design, content)
- Problem-solving (debugging, optimization)

---

# PART 3
## Beyond Text

---

## Concept 8: Multimodal—Images, Audio, What's Next

**AI Beyond Text Input and Output**

**Image Input (Reading Images):**
- ✅ Strong: Scene understanding, composition
- ❌ Weak: Fine details, small text
- **Use cases:** Diagram analysis, handwriting recognition, visual debugging

**Image Output (Generating Images):**
- Use another AI to write rich image prompts
- Iterate on prompt before generating
- Expect: Text garbling, hand/finger errors

---

## Multimodal Capabilities Continued

**Audio Input:**
- Meeting transcripts
- Voice memos
- Podcast analysis
- Language translation

**Audio Output:**
- Accessibility features
- Commute-friendly content
- Language pronunciation
- Voice interfaces

**What's Next:**
- Video understanding
- Real-time interactions
- Multi-sensory AI

---

## Concept 9: Building Small Apps with One Prompt

**AI Builds Games, Websites, Tools in Chat**

**What Works Well:**
- "One-screen" projects
- No accounts required
- No external services
- Self-contained functionality

**Rendered as Shareable Artifacts:**
- Claude: Artifacts
- ChatGPT: Canvas
- Gemini: Canvas

**Examples:**
- Interactive calculators
- Data visualizers
- Simple games
- Form processors
- Timers and trackers

---

## App Building Limitations

**What Doesn't Work (Yet):**
- Multiplayer networking
- Real-time language tutoring
- Complex state management
- Database integrations
- Authentication systems
- Multi-page applications

**Best Practice:**
Define clearly:
1. **Goal:** What should it do?
2. **Input:** What data does it need?
3. **Output:** What should it produce?

---

## Concept 10: Data Analysis

**AI Writes and Runs Code on Your Data**

**Critical Verification Step:**

**Always Say:**
"Write and run code. Show me what you ran."

**Why?**
The model might guess instead of compute

**Verification Questions:**
- "What's the exact row count?"
- "Show me the column names"
- "What date range does this cover?"
- "Display the first 5 rows"

**Trust but Verify:** Check specific details before accepting insights

---

## Data Analysis Best Practices

**Workflow:**
1. Upload data file
2. State analysis goal clearly
3. Request code execution (not guessing)
4. Review the actual code
5. Verify specific metrics
6. Cross-check critical calculations
7. Iterate for deeper insights

**Use Cases:**
- Spending pattern analysis
- Survey result processing
- Performance metrics
- Statistical analysis
- Trend identification

**Never:** Accept data insights without seeing the code

---

# PART 4
## Working Safely and Choosing Tools

---

## Concept 11: AI Desktop Apps and Permissions

**Desktop Apps Can Access Your Files**

**Capabilities with Permission:**
- Find files on your system
- Read file contents
- Create new files
- Edit existing files
- Delete files
- Move/organize files

**Danger:** Deleted files often skip recycle bins
**Risk:** Edited files lack version history

---

## Safe Desktop AI Workflow

**The 4-Step Safety Protocol:**

1. **Request a Plan**
   - "Show me exactly what you'll do before doing it"

2. **Review the Plan**
   - Check every file path
   - Verify every action
   - Look for unintended consequences

3. **Scope Permissions Carefully**
   - Grant access to smallest necessary folder
   - Start with read-only when possible
   - Test on non-critical files first

4. **Execute with Approval**
   - Approve only after thorough review
   - Monitor execution
   - Verify results

**Golden Rule:** Never approve actions without reviewing the complete plan

---

## Concept 12: Cost, Speed, and Model Selection

**Understanding the Economics**

**Cost Hierarchy (cheapest to most expensive):**

| Type | Cost | Iteration Speed | Use Case |
|------|------|-----------------|----------|
| **Text** | Fractions of cent | Fast | Iterate freely |
| **Speech** | Few cents/minute | Moderate | Transcription, voice |
| **Images** | Several cents | Slow | Visual content |
| **Video** | Expensive | Very slow | Avoid unless critical |

**Strategic Approach:**
- Iterate text prompts first
- Generate images only when ready
- Use video sparingly

---

## Model Selection Strategy

**No Single Best Model**

Different tools lead different categories

**Smart Practice:**
Try same prompt across 2-3 models routinely

**Model Strengths (General Patterns):**
- **Claude:** Structured reasoning, long contexts
- **ChatGPT:** Creative writing, general knowledge
- **Gemini:** Google integration, research

**Choose Based On:**
- Actual test results
- Specific task needs
- NOT brand loyalty

**Result:** 30-40% better outputs by matching tool to task

---

## Concept 13: Objective Quality Signals

**How to Evaluate AI Output Quality**

**Red Flags (Low Quality):**
- Vague, generic answers
- No specific examples
- Contradictions with known facts
- Hedging without substance
- Repetitive phrasing

**Green Flags (High Quality):**
- Specific, concrete details
- Structured reasoning visible
- Citations or sources mentioned
- Trade-offs acknowledged
- Nuanced understanding

**Use Numerical Grading:**
"Rate this output on a scale of 1-10 for:
- Accuracy
- Completeness
- Clarity
- Usefulness"

**Iterate until scores consistently hit 9+**

---

# KEY FRAMEWORKS

---

## The Core Insight

**"Almost every advanced technique is one of two moves:"**

1. **Getting the right context IN**
   - Upload relevant files
   - Provide background information
   - State constraints and goals
   - Define desired output format

2. **Keeping the wrong context OUT**
   - Start fresh conversations for new topics
   - Remove irrelevant information
   - Avoid context rot
   - Reset when quality drops

**Master these two moves, master AI prompting**

---

## Practical Implementation Checklist

**Before Every Important Prompt:**

✅ Have I loaded all relevant context?
✅ Have I attached necessary files?
✅ Have I stated my constraints clearly?
✅ Have I defined the desired format?
✅ Have I specified the intended audience?
✅ Am I using neutral framing?
✅ Have I requested multiple options?
✅ Am I prepared to iterate?

**This checklist separates novices from power users**

---

## The Brainstorm-Iterate Loop Revisited

**Why It's the Highest-Leverage Habit:**

**Without the loop:**
- Accept first answer
- Miss better options
- Settle for "good enough"
- Produce generic output

**With the loop:**
- Explore possibility space
- Discover superior solutions
- Refine to excellence
- Create distinctive work

**Time investment:** 5-10 minutes
**Quality improvement:** 40-60%

**Use it for everything important**

---

## Common Mistakes to Avoid

**1. Context Neglect**
- Asking bare questions without briefing

**2. One-and-Done**
- Accepting first answers without iteration

**3. Locked Conclusions**
- Biased prompts that force agreement

**4. Blind Trust**
- Not verifying data analysis code

**5. Approval Without Review**
- Letting desktop AI act without checking plans

**6. Single Model Loyalty**
- Not testing across multiple AI tools

**7. Context Rot Ignorance**
- Continuing degraded conversations

---

## Advanced Patterns

**The "Map Territory First" Strategy:**
Before asking for solutions, request landscape analysis

**Example:**
"Before proposing solutions, list the strongest arguments for and against each approach"

**The "Show Your Work" Demand:**
For data/calculations: "Write and run code, show me what you ran"

**The "Forced Honesty" Rubric:**
Numerical scoring with justifications prevents sycophancy

**The "Progressive Expansion" Method:**
Outline → Critique → Expand → Grade → Iterate

---

## Measuring Your Progress

**Novice Indicators:**
- Asking questions without context
- Accepting first responses
- Text-only interactions
- No verification of outputs
- Single tool usage

**Power User Indicators:**
- Systematic context briefing
- Requesting multiple options
- Leveraging multimodal capabilities
- Verifying important answers
- Testing across models
- Iterating to excellence

**Track your habits, not just results**

---

## Real-World Applications

**Academic:**
- Research synthesis via deep research mode
- Writing improvement through iteration loops
- Data analysis with verified code execution

**Professional:**
- Decision-making with neutral framing
- Document generation with context loading
- Process automation with reviewed plans

**Personal:**
- Creative projects with brainstorm-iterate
- Learning through multimodal inputs
- Productivity tools via one-prompt apps

---

## The 13 Concepts Summary

**Part 1: How AI Knows Things**
1. Novice vs Power User
2. Pretrained Knowledge
3. The 3 Retrieval Modes

**Part 2: Talking to AI Well**
4. Context is the Whole Game
5. Reasoning/Think Hard
6. Sycophancy and Neutralizing It
7. The Brainstorm-Iterate Loop

**Part 3: Beyond Text**
8. Multimodal—Images, Audio, What's Next
9. Building Small Apps with One Prompt
10. Data Analysis

**Part 4: Working Safely and Choosing Tools**
11. AI Desktop Apps and Permissions
12. Cost, Speed, and Model Selection
13. Objective Quality Signals

---

## Next Steps

**Immediate Actions:**
1. Set up system instructions/custom prompts in your AI tools
2. Create a Project/Notebook for recurring work
3. Practice the brainstorm-iterate loop on your next task
4. Test a prompt across 2-3 different models

**Ongoing Development:**
1. Build personal library of effective prompts
2. Develop verification habits (especially for data)
3. Experiment with multimodal inputs
4. Review and refine quarterly

**Share Your Learning:**
Teach these concepts to colleagues—teaching reinforces mastery

---

## Key Takeaways

**The Formula for AI Excellence:**

**Preparation** (Load context, state constraints)
**+**
**Iteration** (Multiple options, explicit feedback)
**+**
**Verification** (Check work, demand honesty)
**=**
**Expert-Level Results**

**Remember:**
The gap between novice and expert isn't cleverness—it's systematic briefing habits

---

## Resources

**Course Materials:**
- AI Prompting in 2026: A Crash Course
  - https://agentfactory.panaversity.org/docs/ai-prompting-2026

**Additional Learning:**
- The AI Agent Factory
  - https://agentfactory.panaversity.org/
- Panaversity GitHub
  - https://github.com/panaversity/agentfactory-labs

**Practice:** Apply these concepts immediately to real tasks

---

## Final Thought

**"The future belongs to those who know how to brief AI effectively."**

**You now have the framework.**

**Go practice.**

**Iterate.**

**Excel.**

---

## Thank You!

**Questions & Discussion**

---

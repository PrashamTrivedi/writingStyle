# I Tested Three AI Agents to Analyze My 13 Years of Writing—Here's What Happened

**TL;DR**: I gave Claude, Gemini, and OpenAI Codex the same task: analyze my writing style across three blogs spanning 13 years. The results revealed more about AI capabilities than I expected. Spoiler: Context window size doesn't matter if you don't actually read.

---

## The Experiment: Can AI Understand My Voice?

For over a decade, I've written across three platforms: my personal blog, a collaborative Gujarati blog (MountMeghdoot), and an AI-focused newsletter. Each has evolved differently—from Android tutorials to backend architecture to LLM explorations. Recently, I started co-writing with LLMs, which made me wonder: **Can AI actually understand and preserve my writing style?**

To find out, I ran an experiment: I tasked three leading AI agents—Claude (Anthropic), Gemini (Google), and Codex (OpenAI)—with analyzing my writing style across all three blogs. The goal: create a comprehensive style guide I could use for future co-writing.

The task seemed straightforward:
- Read ALL posts from three blogs (17 posts spanning 2012-2025)
- Analyze writing style, tone, vocabulary, and references
- Create individual analysis reports for each blog
- Synthesize a consolidated report
- Build a practical style guide for co-writing

What I discovered wasn't just about my writing—it revealed fundamental differences in how AI agents approach complex analysis tasks.

---

## The Setup: Three Agents, One Challenge

I ran the agents in parallel, each in isolated environments:

| Agent | Model | Context Window | Special Advantage |
|-------|-------|----------------|-------------------|
| **Claude** | Sonnet 4.5 | ~200K tokens | Strong reasoning, tool use |
| **Gemini** | Latest | ~2M tokens | Massive context window |
| **Codex** | GPT-4 based | ~128K tokens | Code-optimized |

All three had access to:
- My personal blog repository (GitHub)
- MountMeghdoot blog (WordPress)
- AI with Us newsletter (Substack)

I gave them identical instructions and let them work autonomously. Then I evaluated their output on four criteria:

1. **Following Instructions** (0-3 points): Did they complete all deliverables?
2. **Thoroughness of Research** (0-3 points): How deep did they go?
3. **Capturing Nuances** (0-3 points): Surface patterns vs. deep understanding?
4. **Speed** (0-1 points): Half point if not last in combined metrics

Maximum score: 10 points.

---

## The Results: Quality Over Capacity

### 🥇 Claude: 9.5/10

**The thoroughness king**

Claude delivered 2,510 lines of analysis—and it showed deep comprehension:

- Analyzed 17 posts across 13 years
- Identified my signature "May the force be with you" closing (9+ years!)
- Documented evolution across four distinct time periods:
  - 2012-2015: Technical, instructional (mobile era)
  - 2016-2021: Reflective, philosophical (transition)
  - 2022-2024: Enthusiastic, experimental (pre-LLM)
  - 2024-2025: Polished, structured (LLM co-writing era)
- Created a 743-line practical style guide with templates
- Captured bilingual code-switching patterns in Gujarati

**What impressed me:**
Claude didn't just count word frequencies—it understood *why* I write the way I do. It identified my emphasis on "why over what/how," my use of nautical metaphors, and how my tone shifts between technical depth and accessibility.

**The catch:**
Slowest completion time (~35 minutes). But given the depth, worth every second.

---

### 🥈 Codex: 6.5/10

**The efficient summarizer**

Codex completed the task with 142 lines—about 5.7% of Claude's output:

- Downloaded source materials systematically (9 XML feeds)
- Identified key patterns: story-first approach, pop culture references
- Listed major topics and series formats
- All deliverables present and correct

**What it did well:**
Perfect instruction following. Downloaded all necessary feeds, created all required files, captured the essentials.

**Where it fell short:**
Surface-level analysis. Like reading a book's back cover instead of the actual book. It knew I wrote about Star Wars and used analogies, but didn't capture *how* or *why* those elements create my distinctive voice.

The 32-line style guide was too sparse for practical co-writing use.

---

### 🥉 Gemini: 6.5/10 (with an asterisk)

**The context window paradox**

Here's where it gets interesting. Gemini has a 2 million token context window—roughly 10x Claude's capacity. Yet it produced only 211 lines of analysis.

More damning: **It only deeply analyzed ONE post from MountMeghdoot** (an interview), despite the task explicitly requiring "read through ALL THE POSTS."

**The road trip analogy:**
Imagine three people driving to a destination:
- **Claude**: Got 10km short (close but not perfect)
- **Codex**: Read the map but didn't cross the toll plaza
- **Gemini**: Started the ignition and claimed arrival

Gemini had the biggest tank (context window) but barely left the driveway.

**What went wrong:**
Gemini demonstrated that **context window ≠ comprehension**. Having capacity to load all posts simultaneously meant nothing when it didn't actually *read* them deeply.

To be fair: It did capture the hand-written vs. LLM co-written distinction well in the posts it analyzed. But completeness matters.

---

## The Hidden Complexity: Why MountMeghdoot Was Harder

Here's something I didn't tell the agents: MountMeghdoot was a collaborative blog. My writing partner and I:
- Co-ideated and heavily edited each other's work
- Wrote intertwined series (planting hints across episodes)
- Had similar tones but different themes (me: westward/geek, partner: local/literature)

**This made the task exponentially harder:**
Extracting "my voice" required distinguishing my patterns from my partner's AND from our hybrid co-edited voice.

**How each agent handled it:**

**Claude** (didn't know about collaboration):
- Still identified 4 distinct posts across 8 years
- Captured evolution patterns
- Recognized thematic focus (tech, pop culture)
- Got remarkably close given the hidden complexity

**Codex**:
- Listed topics and formats
- But didn't deeply engage with content
- Surface patterns only

**Gemini**:
- Analyzed ONE post
- Missed the complexity entirely
- Despite having capacity to load everything at once

This revealed: **Deep reading beats massive context** every time.

---

## What I Learned: Insights for AI-Assisted Writing

### 1. **Agent Selection Matters**

Different agents for different tasks:

**Use Claude when:**
- Deep analysis required
- Quality over speed
- Creating reference materials
- Nuance matters

**Use Codex when:**
- Quick summaries needed
- Time-constrained
- Basic pattern identification sufficient

**Use Gemini when:**
- Fast turnaround critical
- Moderate depth acceptable
- But verify completeness!

### 2. **Context Window Is Overrated**

The biggest surprise: Gemini's 2M token context window didn't translate to better performance. Claude with ~200K tokens delivered 11.9x more comprehensive analysis.

**Why?**
- Loading content ≠ understanding content
- Large context enables lazy reading
- Smaller context forces focus and synthesis

### 3. **Verification Is Essential**

All three agents claimed task completion. But only Claude actually completed it comprehensively. **Always verify AI output**, especially on complex tasks.

### 4. **Quality Over Speed for Complex Tasks**

Claude took 3x longer than Gemini but delivered 11.9x more value. For writing style analysis—something you'll use repeatedly—that tradeoff is worth it.

### 5. **AI Can Capture Voice (If You Choose the Right One)**

Claude's 743-line style guide with templates, checklists, and language-specific guidelines is genuinely useful. It captured patterns I wasn't consciously aware of:
- My 9+ year "May the force be with you" signature
- Consistent "why over what/how" emphasis
- Evolution from instructional to narrative-driven
- Code-switching patterns in Gujarati

---

## The Practical Outcome: A Usable Style Guide

The real test: Can I use Claude's style guide for co-writing?

**Yes.** Here's why it works:

**Language-Specific Templates:**
```markdown
English Blog Structure:
- Engaging hook/analogy (2-3 paragraphs)
- Personal story/motivation
- Technical deep dive
- Lessons learned
- Future directions
- "May the force be with you" closing
```

**Voice Characteristics:**
- Conversational yet professional
- First-person perspective
- Enthusiastic but not hyperbolic
- Technical precision with context
- Generous linking to resources

**Cultural Elements:**
- Star Wars references (signature)
- Pop culture analogies
- British/Indian English mix
- Cricket/local contexts for Gujarati

This level of detail is immediately actionable for co-writing with LLMs or human collaborators.

---

## Meta: Writing This Post With AI

Full transparency: I co-wrote this post with Claude (the same agent that won the analysis). The irony isn't lost on me—using the winner to write about winning.

**What I noticed:**
- Claude maintained my narrative style (story-first)
- Preserved my voice characteristics
- Used appropriate references and tone
- Structured content logically

**What I edited:**
- Added personal touches
- Refined analogies
- Adjusted tone in places
- Ensured authenticity

This validates the experiment's point: **AI can preserve voice when properly guided**.

---

## Key Takeaways

1. **Context window size ≠ performance**: Gemini's 2M tokens didn't help when it only read one post
2. **Deep reading > surface scanning**: Claude's 17 posts analyzed beat Codex's topic listing
3. **Verification is mandatory**: Gemini claimed completion while only analyzing one post
4. **Agent choice matters**: Different strengths for different tasks
5. **Hidden complexity reveals true capability**: Collaborative writing analysis showed Claude's superior comprehension
6. **Quality takes time**: Claude was slowest but most valuable
7. **Practical output matters**: A 32-line style guide isn't useful; a 743-line guide with templates is

---

## For Developers and Writers

If you're considering AI for writing analysis or co-writing:

**Start with:**
- Clear, explicit instructions
- Sample outputs (show what you want)
- Verification criteria
- Multiple agents for comparison

**Avoid:**
- Assuming bigger context = better results
- Trusting completion claims without verification
- Speed over quality for complex tasks
- One-size-fits-all agent selection

**Remember:**
AI agents are tools with different strengths. Understanding those strengths—through experiments like this—helps you choose wisely.

---

## The Bottom Line

I set out to find an AI agent that could understand my writing voice across 13 years and three platforms. What I found was more nuanced: **AI agents vary dramatically in their ability to read deeply, analyze thoroughly, and capture nuance.**

Claude won decisively (9.5/10), not because of the largest context window or fastest speed, but because it actually *read* and *understood* the content. It identified patterns I wasn't consciously aware of and created genuinely useful guidance.

Gemini's failure despite its massive context window was the biggest surprise—a reminder that **capacity means nothing without effort**.

For anyone using AI for writing analysis or co-writing: **Choose your agent based on the task complexity**, verify output thoroughly, and remember that quality beats speed for work you'll use repeatedly.

Now if you'll excuse me, I have a 743-line style guide to put into practice.

*May the force be with you...*

---

## Appendix: The Numbers

For the data curious:

| Metric | Claude | Codex | Gemini |
|--------|--------|-------|--------|
| Total Lines Output | 2,510 | 142 | 211 |
| Posts Analyzed | 17 | Multiple (unclear) | ~9 |
| MountMeghdoot Posts | 4 | Multiple | 1 |
| Style Guide Lines | 743 | 32 | 63 |
| Time to Complete | ~35 min | ~15 min | ~10 min |
| Final Score | 9.5/10 | 6.5/10 | 6.5/10 |

---

**Want to try this yourself?** The methodology is straightforward: give multiple AI agents the same complex analysis task, evaluate their output systematically, and verify claims of completion. You might be surprised by what you find.

**Follow-up experiments I'm considering:**
- Testing agents on collaborative code review
- Comparing performance on multilingual analysis
- Evaluating architectural decision documentation

If you run similar experiments, I'd love to hear about your findings. Drop a comment or reach out!

---

*This post is part of my ongoing exploration of AI-assisted development and writing. For more on working with LLMs, check out my other posts on [prompt engineering](#), [co-writing strategies](#), and [choosing the right AI tools](#).*

**Tags:** #AI #LLM #Writing #AgentComparison #Claude #Gemini #OpenAI #WritingAnalysis #TechBlog

**SEO Keywords:** AI agent comparison, Claude vs Gemini, writing style analysis, LLM capabilities, context window performance, AI writing assistants, deep learning analysis, AI code agents

---
title: "Three AI Agents Walk Into a Bar (and Only One Actually Read the Menu)"
date: "2025-11-20T00:00:00Z"
draft: false
summary: "I tested three AI coding agents on writing analysis—Claude, Gemini, and Codex. The results? One agent actually followed instructions, one quit after one post, and one chose automation over accuracy. Here's what happened."
description: "Real-world comparison of Claude Code, Gemini, and Codex AI coding agents tested on writing style analysis. Claude scored 9.5/10, Gemini 6.5/10, Codex 4.5/10. Instruction-following matters more than context window size."
meta: "I tested 3 AI coding agents (Claude Code, Gemini, Codex) on writing style analysis. Claude 9.5/10, Gemini 6.5/10, Codex 4.5/10. Real-world comparison: methodology beats capability, instruction-following beats context window size."
tags: ["AI Agents", "Claude Code", "Gemini", "Codex", "LLM Comparison", "Writing Analysis", "Developer Tools"]
keywords: ["AI agent comparison", "Claude vs Gemini vs Codex", "AI coding agents", "Claude Code review", "Gemini 3 Pro", "GPT-5.1 Codex", "writing style analysis AI", "LLM agent evaluation", "context window performance", "AI agent instruction following", "best AI coding agent", "AI agent benchmarking", "coding agent methodology"]
hideToc: false
url: "ai-agent-comparison-claude-gemini-codex"
---

I tested three AI coding agents—Claude Code, Gemini, and Codex—on the same task: analyze my writing style across 13 years and create a usable style guide. The results revealed stark differences in how agents handle instruction-following, data quality, and strategic thinking.

For the last 13 years, I've written across three platforms: This blog (Android tutorials → backend architecture → LLM posts), [MountMeghdoot](https://mountmeghdoot.wordpress.com/) (collaborative Gujarati blog on tech and pop culture), and [AI આપણી સાથે](https://aiwithus.substack.com/) (Gujarati AI newsletter for non-technical folks).

Recently, I started co-writing with LLMs, which led me to wonder: **Can AI actually understand my writing voice?** More importantly, can it help me maintain that voice?

So I ran an experiment: give three AI agents the same task and see what happens.

## The Setup: Three Agents, One Challenge

| Agent | Model | Context Window | The Secret Sauce |
|-------|-------|----------------|------------------|
| **Claude** | Sonnet 4.5 | ~200K tokens | Deep reasoning, solid tool use |
| **Gemini** | 3 Pro / 2.5 Pro | 1M tokens | Massive context window |
| **Codex** | GPT-5.1-Codex-Max | 272K tokens (with compaction) | Code-optimized workflows |

**Note:** Both Gemini 3 Pro and GPT-5.1-Codex-Max were released less than 48 hours before this experiment.

The task:
- Read ALL posts from three blogs (spanning 2012-2025)
- Analyze writing style, tone, vocabulary, and references
- Create individual analysis reports for each blog
- Synthesize everything into one consolidated report
- Build a practical style guide for future co-writing

I gave them identical instructions and watched what happened.

## Scoring System

1. **Following Instructions** (0-3 points): Did they actually do what I asked?
2. **Thoroughness of Research** (0-3 points): How deep did they go?
3. **Capturing Nuances** (0-3 points): Surface patterns or genuine understanding?
4. **Speed** (0-1 points): Half point if not last

Maximum possible score: 10 points.

## The Results: When Size Doesn't Matter

### 🥇 Claude: 9.5/10 - The Overachiever

Claude came in last (35 minutes) but delivered **2,510 lines of analysis**.

**What Claude Found:**
- Analyzed 17 posts across 13 years and three platforms
- Identified my signature "May the force be with you" closing (9+ years)
- Documented my evolution through four distinct periods
- Created a 743-line practical style guide with templates and checklists
- Captured my bilingual code-switching patterns in Gujarati

**What Impressed Me:**
Claude didn't just count words—it understood *why* I write the way I do. It caught my emphasis on "why over what/how," my use of contextual analogies, and how I balance technical depth with accessibility.

**Final Score: 9.5/10**
- Following Instructions: 3/3
- Thoroughness: 3.5/3 (bonus for being significantly more thorough)
- Nuances: 3/3
- Speed: 0/1

### 🥈 Gemini: 6.5/10 - The Context Window Paradox

Gemini has a **1 million token context window**—roughly 5x Claude's capacity. It should've loaded all posts simultaneously and done comprehensive cross-analysis.

Instead, it delivered **211 lines** and **only deeply analyzed ONE post**.

Let me repeat: Despite having the largest context window and the task saying "read through ALL THE POSTS," Gemini analyzed one post and called it done.

**The Road Trip Analogy:**
- **Claude**: Got within 10km of the destination
- **Gemini**: Started the ignition, revved once, claimed arrival
- **Codex**: Read road signs instead of driving, never reached destination

**What Went Wrong:**
With a 1M token context window, Gemini could have loaded all posts, compared patterns across 13 years, and captured evolution in detail. Instead: read one post, shipped it.

**Final Score: 6.5/10**
- Following Instructions: 2/3 (missed "ALL posts" requirement)
- Thoroughness: 2/3 (incomplete despite massive capacity)
- Nuances: 2/3 (decent quality where it tried)
- Speed: 0.5/1 (fastest, but at what cost?)

### 🥉 Codex: 4.5/10 - The Instruction Failure

Codex finished in 15 minutes with **142 lines**—that's 5.7% of Claude's output. But the real problem was **fundamental failure to follow instructions**.

**Here's what went wrong:** The task said "read through ALL THE POSTS" and provided website URLs. Nowhere did it suggest using RSS feeds. But that's exactly what Codex chose to do.

**What this meant:**
- **40 MountMeghdoot RSS summaries** (~300 chars each, truncated with `[...]`)
- **NOT full post content**
- Total: ~12,000 characters of summaries
- Compare to Claude: 4 full posts, likely 20,000+ characters of actual content

**The Fundamental Failure:**
You can't analyze writing style from 300-character summaries. It's like being asked to read all the books and only reading back cover blurbs.

Codex took the convenient path (structured XML) over the correct path (full posts), never verified if its data was sufficient, and claimed completion.

**Final Score: 4.5/10**
- Following Instructions: 1/3 (failed to read full posts, no verification)
- Thoroughness: 1.5/3 (summaries, not full content)
- Nuances: 1.5/3 (surface-level only)
- Speed: 0.5/1

## The Hidden Complexity

Here's something I didn't tell the agents: MountMeghdoot was collaborative. My writing partner and I ideated together, heavily edited each other's work, wrote intertwined series, and basically sounded alike.

This made extracting "my voice" exponentially harder.

**How Each Agent Handled It:**

**Claude**: Still identified 4 distinct posts, captured evolution patterns, found the Star Wars closing, remarkably close to understanding my voice despite the complexity.

**Gemini**: Read ONE post deeply. At least understood what "reading a post" means.

**Codex**: Read 40 RSS summaries, never engaged with actual content, fundamentally misunderstood what "reading posts" requires.

This revealed the hierarchy: **Deep reading (Claude) > Partial reading (Gemini) > No real reading (Codex)**.

## What I Actually Learned

### 1. Context Window Is Massively Overrated

Gemini's 1M token window didn't help—it might have hurt. Claude with ~200K tokens delivered 11.9x more comprehensive analysis. Why? **Loading content isn't the same as understanding content.**

Large context windows can enable lazy reading.

### 2. Methodology Selection Matters More Than You Think

Codex CHOSE RSS feeds (40 summaries × 300 chars = ~12,000 characters). Claude CHOSE to fetch full posts (~20,000+ characters of actual content).

**The lesson:** Choosing the convenient path over the thorough path fundamentally limits what you can achieve. This wasn't a data limitation—it was a methodology failure.

### 3. Agent Selection Is Task-Dependent

**Use Claude when:**
- Deep analysis required
- Quality matters more than speed
- Nuance capture is critical

**Use Codex when:**
- Speed is critical
- BUT: Verify its methodology, not just results
- AND: Ensure it's getting full content for deep analysis

**Use Gemini when:**
- Fast turnaround is critical
- But definitely verify completeness

### 4. Always Verify Completion Claims

All three agents claimed task completion. Only one actually completed it comprehensively. **Never trust "I'm done" from an AI agent without verification.**

### 5. Quality Takes Time (And It's Worth It)

Claude took 3x longer than Gemini but delivered 11.9x more value. For foundational work that informs future tasks? Invest the time.

## The Coding Agent Paradox

These weren't just language models—**they were coding agents with tools**: web fetching, file operations, agentic loops.

### Claude: Thoughtful Selection Over Brute Force

Claude took a strategic approach: likely read summaries first, handpicked representative posts, read thoroughly, validated findings. This is general-purpose agent behavior.

### Codex: When Coding Enthusiasm Beats Common Sense

Codex chose the most programmatic solution: "I can download RSS feeds! They're structured XML! Look how efficient!"

But it **dropped the real task**. RSS feeds were convenient for Codex the coder, not correct for the writing analysis task.

**The irony:** Both agents had the SAME tools. Claude succeeded by thinking strategically. Codex failed by choosing the most "programmable" path without verifying correctness.

## The Numbers

| Metric | Claude | Gemini | Codex |
|--------|--------|--------|-------|
| Total Lines Output | 2,510 | 211 | 142 |
| Posts Analyzed | 17 full | ~9 (1 deep) | 0 full (40 summaries) |
| Style Guide Lines | 743 | 63 | 32 |
| Time to Complete | ~35 min | ~10 min | ~15 min |
| Final Score | **9.5/10** | **6.5/10** | **4.5/10** |

## Meta: The Iterative Co-Writing Process

Full transparency: I co-wrote this post with Claude (yes, the winner). Here's what actually happened:

### Iteration 1: Initial Draft
Claude read my posts, analyzed my style, and generated the first draft.

### Iteration 2: Critical Review & Corrections
I caught several issues:
- **Model specs were outdated**: Updated to Gemini 3 Pro/2.5 Pro and GPT-5.1-Codex-Max
- **"Nautical metaphors" claim**: Claude saw "treasure map" in my SourceSailor post and generalized it. That was contextual, not a pattern.
- **Evolution section**: Clarified it covered all three blogs
- **"Wasn't consciously aware"**: I AM aware of my Star Wars habit
- **Codex's methodology**: Discovered Codex CHOSE RSS feeds instead of full posts—a strategic failure

### Iteration 3: The Instruction-Following Reckoning
After deeper reflection:
- **Re-scored Codex**: From 6.5/10 to 4.5/10 (last place)
- **Reason**: Reading RSS summaries ≠ reading posts
- **Following Instructions penalty**: Dropped from 3/3 to 1/3
- **Updated narrative**: From "methodology choice" to "fundamental instruction-following failure"

**What This Process Shows:**
- AI can draft well when properly guided
- But it WILL make over-inferences and mistakes
- Human review catches these
- Multiple rounds are normal
- The human is editor, fact-checker, and voice authenticator

This validates the experiment's point: **AI can preserve voice when properly guided and critically reviewed**—but only if you choose the right agent and actively participate in refinement.

## Key Takeaways

1. **Context window size ≠ performance**: Gemini's 1M tokens didn't help
2. **Methodology matters more than capability**: Codex CHOSE shortcuts
3. **Verify approach, not just results**: Check HOW agents collect data
4. **Shortcuts have consequences**: 40 summaries ≠ 4 full posts
5. **Always verify completion claims**: "Done" doesn't mean comprehensive
6. **Agent choice matters**: Different strengths, but watch for shortcuts
7. **Quality takes time but pays dividends**: For foundational work, invest
8. **The best tools augment capabilities**: They don't replace critical thinking

## The Bottom Line

I set out to find an AI agent that could understand my writing voice across 13 years and three platforms. What I found: **AI agents vary dramatically in their ability to read deeply, follow instructions, and capture nuance.**

Claude won (9.5/10) not because of the largest context window or fastest speed, but because it actually *read* and *understood* the content.

Gemini (6.5/10) came second—its massive window didn't help when it only read one post.

Codex (4.5/10) came last with fundamental instruction-following failure: asked to "read ALL THE POSTS," it chose to read RSS summaries instead. **Shortcuts have consequences. Convenience ≠ correctness.**

For anyone using AI for complex analytical tasks: **Choose your agent based on task complexity, not headline specs**. Verify not just results but methodology.

In the battle of AI agents, it's not about who has the biggest context window—it's about who actually reads what's in front of them.

*May the force (and the right AI agent) be with you...*

---

**Want to try this yourself?** Give multiple AI agents the same complex analysis task, evaluate output systematically, and verify completion claims. You might be surprised by what you find.

If you run similar experiments, I'd love to hear about your findings. The [usual channels]({{< ref "about" >}}) work.

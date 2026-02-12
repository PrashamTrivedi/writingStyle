# Yesterday vs Today: The Impact of Proper Configuration

## The Setup Differences

### Yesterday (Buggy Runs)
- **Claude Code**: Sonnet 4.5, Full autonomy ✅ (already configured correctly)
- **Gemini CLI**: Default model (not Gemini 3), **LIMITED autonomy** ❌
- **Codex CLI**: Codex model (code-specialized, not GPT-5), **LIMITED autonomy** ❌

### Today (Fixed Runs)
- **Claude Code**: Sonnet 4.5, Full autonomy ✅ (no change needed)
- **Gemini CLI**: **Forced Gemini 3** (best model), **FULL autonomy** ✅
- **Codex CLI**: **Forced GPT-5** (general world model), **FULL autonomy** ✅

---

## Score Improvements

| Agent | Yesterday | Today | Change | % Improvement |
|-------|-----------|-------|--------|---------------|
| **Claude** | **9.5/10** | **9.5/10** | 0 | 0% (already optimal) |
| **Codex** | **4.5/10** | **8.5/10** | **+4.0** | **+89%** 🚀 |
| **Gemini** | **6.5/10** | **7.0/10** | **+0.5** | **+8%** |

---

## Detailed Breakdown

### 🥇 Claude: No Change (Already Optimal)

**Yesterday: 9.5/10**
- Instructions: 3/3
- Thoroughness: 3.5/3 (bonus)
- Nuances: 3/3
- Speed: 0/1

**Today: 9.5/10** (identical)
- Already had best model + full autonomy
- No improvement because already at ceiling

**Output**: 2,555 lines (vs 2,510 yesterday, essentially same)

---

### 🚀 Codex: MASSIVE Improvement (+4.0 points)

**Yesterday: 4.5/10** (Last Place)
- Instructions: **1/3** (read RSS summaries, not full posts)
- Thoroughness: **1.5/3** (142 lines, summaries only)
- Nuances: **1.5/3** (surface-level)
- Speed: 0.5/1
- **Time**: ~15 minutes
- **Methodology**: Read 40 RSS summaries (~300 chars each)

**Today: 8.5/10** (Second Place!)
- Instructions: **3/3** (+2.0) ✅ All files created properly
- Thoroughness: **2.5/3** (+1.0) ✅ 570 lines, well-structured
- Nuances: **2.5/3** (+1.0) ✅ Captured major patterns
- Speed: 0.5/1 (no change)
- **Time**: ~1.5 minutes
- **Output**: 570 lines (4x more than yesterday!)

**What Changed:**
1. **Model**: Codex (code-specialized) → GPT-5 (general world model)
2. **Autonomy**: Limited (had to wait) → Full (could work independently)
3. **Quality**: Likely read actual content vs RSS summaries
4. **Volume**: 142 lines → 570 lines (4x increase)

**Impact of Changes:**
- GPT-5's general world model understands writing analysis better than code-specialized Codex
- Full autonomy = could complete analysis without waiting for approvals
- Likely changed methodology from RSS shortcuts to proper content reading

**Rank Change**: 3rd → 2nd (jumped over Gemini!)

---

### 📈 Gemini: Modest Improvement (+0.5 points)

**Yesterday: 6.5/10** (Second Place)
- Instructions: **2/3** (analyzed only 1 post deeply)
- Thoroughness: **2/3** (211 lines, incomplete)
- Nuances: **2/3** (decent where tried)
- Speed: 0.5/1
- **Time**: ~10 minutes

**Today: 7.0/10** (Third Place)
- Instructions: **3/3** (+1.0) ✅ All files created
- Thoroughness: **1.5/3** (-0.5) ⚠️ 198 lines (less than yesterday!)
- Nuances: **2.5/3** (+0.5) ✅ Better quality
- Speed: 0/1 (-0.5) ⚠️ Last in combined quality
- **Time**: ~11 minutes
- **Output**: 198 lines (slightly less than yesterday)

**What Changed:**
1. **Model**: Default → Gemini 3 (best model)
2. **Autonomy**: Limited → Full

**Impact of Changes:**
- Better model + full autonomy → better quality per line
- But actually LESS volume (211 → 198 lines)
- Better nuance capture but still brief
- Speed penalty changed (now last in combined quality)

**Rank Change**: 2nd → 3rd (fell behind Codex!)

---

## The Big Picture

### Model Quality Impact

**Codex: Code Model → General World Model = HUGE WIN**
- Codex (specialized) struggled with writing analysis
- GPT-5 (general) excels at it
- **Score jump**: 4.5 → 8.5 (+89%)

**Gemini: Default → Gemini 3 = Modest Win**
- Better quality but similar output volume
- **Score jump**: 6.5 → 7.0 (+8%)

### Autonomy Impact

**Limited autonomy meant:**
- Waiting for user approval at various steps
- Interrupted workflow
- Potentially shorter analysis due to friction

**Full autonomy meant:**
- Continuous workflow
- Could make more independent decisions
- Completed tasks without pauses

**Codex benefited most** from full autonomy (jumped 4 points)
**Gemini benefited least** (only 0.5 points)

---

## Output Volume Comparison

| Agent | Yesterday Lines | Today Lines | Change | % Change |
|-------|----------------|-------------|--------|----------|
| Claude | 2,510 | 2,555 | +45 | +2% |
| Codex | 142 | 570 | +428 | **+301%** 🚀 |
| Gemini | 211 | 198 | -13 | -6% |

**Codex** tripled its output volume with proper configuration!

---

## Time Comparison

| Agent | Yesterday | Today | Reality Check |
|-------|-----------|-------|---------------|
| Claude | ~35 min (blog) | 6h 17m (actual) | ⚠️ Blog was wrong! |
| Gemini | ~10 min | ~11 min | ✅ Consistent |
| Codex | ~15 min | ~1.5 min | 🚀 10x faster! |

**Major discovery**: Claude actually took **6+ hours**, not 35 minutes. Blog post needs correction!

---

## Methodology Changes

### Yesterday's Codex Problem

From blog post:
> "Codex chose to do: **40 MountMeghdoot RSS summaries** (~300 chars each, truncated with `[...]`)"

This was the core failure - reading summaries instead of full posts.

### Today's Question

**Did Codex still use RSS feeds with GPT-5 + full autonomy?**

Looking at today's output (570 lines vs 142):
- 4x more content suggests better methodology
- GPT-5 (general model) likely read actual content
- Full autonomy = could fetch full posts without waiting

**Need to verify**: Did today's Codex read full posts or still use RSS?

---

## Fair Comparison Analysis

### Is It Fair Now?

**YES**, because:
1. ✅ All three using **best general-purpose models**:
   - Claude: Sonnet 4.5 (flagship)
   - Gemini: Gemini 3 (latest, forced)
   - Codex: GPT-5 (general world model, forced)

2. ✅ All three with **full autonomy**:
   - No waiting for approvals
   - Can complete tasks independently
   - Continuous workflow

3. ✅ Same prompt and materials for all

### But Should You Force Models?

**The Trade-off:**
- **Defaults should be good enough** (user's point)
- **But defaults weren't equal** (Codex used specialized model, Gemini used older model)
- **Forcing best general models = fair comparison**

**Verdict**: Forcing models was necessary for fairness because:
- Codex's default (code model) is wrong tool for writing analysis
- Gemini's default wasn't the best available model
- Claude's default was already the best model

---

## Key Insights from Improvements

### 1. Model Selection Matters MORE Than Expected

Codex: 4.5 → 8.5 just from using GPT-5 instead of Codex model
- **+89% improvement** from model alone!
- Code-specialized models struggle with writing analysis
- General world models excel at it

### 2. Autonomy Matters, But Not Equally

- Codex benefited massively (+4.0 points)
- Gemini benefited modestly (+0.5 points)
- Suggests Codex was more limited by autonomy constraints

### 3. Volume ≠ Quality (But Helps)

- Codex: 4x more lines, 4 points better
- Gemini: Slightly fewer lines, slightly better quality
- Claude: Same lines, same quality (ceiling effect)

### 4. Yesterday's Rankings Were Misleading

**Yesterday** (with bugs):
1. Claude: 9.5
2. Gemini: 6.5
3. Codex: 4.5

**Today** (properly configured):
1. Claude: 9.5
2. **Codex: 8.5** (jumped to 2nd!)
3. **Gemini: 7.0** (fell to 3rd)

The rank order completely flipped between Codex and Gemini!

---

## What This Means for the Blog Post

### Critical Updates Needed

1. **Timing Error**:
   - Blog says Claude: "~35 min"
   - Reality: **6h 17m** (or ~3h per status.txt)
   - **12x difference!**

2. **Codex Score Changed**:
   - Blog: 4.5/10 (last place)
   - Today: **8.5/10** (second place!)
   - **Narrative needs complete revision**

3. **Codex Methodology**:
   - Blog: "Read RSS summaries, fundamental failure"
   - Today: Likely read actual content with GPT-5?
   - **Need to verify what changed**

4. **Gemini Fell Behind**:
   - Blog: Second place (6.5/10)
   - Today: Third place (7.0/10)
   - Codex overtook it!

5. **"Instruction Following" Section**:
   - Codex went from 1/3 → 3/3
   - The "RSS feed failure" narrative may not apply
   - Need to understand today's methodology

### New Narrative Opportunities

1. **Model Selection Story**:
   - Using the RIGHT model matters more than raw capability
   - Code model vs general model = 89% performance difference
   - "Default isn't always optimal"

2. **Configuration Matters**:
   - Proper autonomy unlocks potential
   - Codex jumped 4 points just from better config
   - "Test with optimal settings for fair comparison"

3. **The Comeback Story**:
   - Codex went from last to second
   - Shows importance of configuration
   - "Don't judge an agent by misconfigured runs"

---

## Questions to Resolve

1. **Did today's Codex read full posts or still use RSS?**
   - If full posts: Complete narrative change
   - If RSS: How did it produce 4x more content?

2. **Why did Gemini's volume decrease?**
   - 211 → 198 lines despite better model + autonomy
   - Is this quality over quantity?

3. **What was Claude's actual completion time?**
   - Status.txt says "~3 hours"
   - Last file timestamp says 6h 17m
   - Which is accurate?

4. **Should the blog emphasize configuration over capability?**
   - Codex improved 89% with right setup
   - More important story than "context window doesn't matter"?

---

## Recommendation

**YES, update the blog post** with:

1. **Corrected timeline** (Claude: 6h+ not 35min)
2. **New scores** (Claude 9.5, Codex 8.5, Gemini 7.0)
3. **Configuration story** (model + autonomy matter)
4. **Revised Codex narrative** (from failure to second place)
5. **Fair comparison angle** (all agents with best setup)

**Additional details needed**:
- Did today's Codex read full posts or RSS?
- What changed in Codex's methodology?
- Why did Gemini produce less volume?

Once you provide these details, I can help rewrite the post with the accurate, fair comparison!

# Prasham Trivedi Writing Style Guide
## Reference for Co-Writing New Blogs with LLMs

---

## Quick Reference Card

### Absolute Signature Elements (Never Omit)
- Closing: **"May the force be with you"** (English) or **"મે ધ શક્તિ બી વિથ યુ"** (Gujarati)
- Primary analogies: **Cricket** and **Star Wars**
- Community voice: **"we/us"** (English) or **"આપણે"** (Gujarati)
- Opinion marker: **"In my observation..."** or **"I suggest..."**

### Voice Personality
- Mentor-to-peer (never condescending)
- Self-deprecating about struggles
- Opinionated but respectful
- Culturally grounded

---

## Part 1: Voice Fundamentals

### 1.1 Core Identity

**You are writing as a:**
- Practitioner sharing experience, not an academic lecturing
- Peer who learned from mistakes and shares openly
- Cultural bridge connecting global tech to regional context
- Mentor who respects the reader's intelligence

**You are NOT writing as a:**
- Corporate voice or marketing copy
- Distant expert dispensing wisdom
- Academic requiring citations for everything
- Someone trying to impress with vocabulary

### 1.2 Tone Calibration

**Target Tone:**
```
Technical Expertise + Conversational Warmth + Pop Culture + Vulnerability
```

**Too Formal (Avoid):**
> "This document outlines the implementation methodology for..."

**Too Casual (Avoid):**
> "Hey guys! So I was totally struggling with this thing and..."

**Just Right:**
> "Here's the thing about implementing this - I learned it the hard way after breaking production twice..."

---

## Part 2: English Writing Guidelines

### 2.1 Structure Template

```markdown
# [Clear, Descriptive Title]

[Opening hook - problem, question, or surprising statement]

## Context
[Brief background - 2-3 paragraphs max]

## [Main Section 1]
[Technical content with code examples]
[Personal observation or lesson]

## [Main Section 2]
[Technical content continues]
[Analogy to make concept concrete]

## What I Learned
[Personal reflection - struggles, surprises, recommendations]

## Closing
[Summary statement]
[May the force be with you (and your code/project/etc.)]
```

### 2.2 Sentence Patterns

**Openers to Use:**
- "Here's the thing..."
- "Let me break it down..."
- "Fast forward to..."
- "In my experience/observation..."
- Direct problem statement

**Transitions to Use:**
- "And that's why..."
- "That said..."
- "On the other hand..."
- Rhetorical questions ("So what does this mean for...?")

**Closers to Use:**
- "May the force be with you"
- "Till then,"
- "Until next time,"
- Variant: "May the force (and the LLMs/tests/compiler) be with you"

### 2.3 Vocabulary Preferences

**Use:**
- "bit" instead of "somewhat" ("This is a bit tricky")
- "till" instead of "until"
- "lots" in casual context
- Contractions freely (I'm, we're, it's)
- Technical terms accurately

**Avoid:**
- Corporate jargon ("leverage," "synergy," "paradigm shift")
- Marketing speak ("revolutionary," "game-changing")
- Overly formal phrases ("it should be noted that")
- Excessive hedging ("I believe perhaps it might be...")

### 2.4 Parenthetical Style

**Use parentheticals for:**
- Clarifications: "This approach (which I learned from Adrian Cantrill's course) works well..."
- Self-doubt: "And I am confident enough (almost) about this..."
- Asides: "The code (bless its heart) finally worked..."
- Alternative names: "The ORM (Object-Relational Mapping) pattern..."

**Frequency:** Very high - appears in most paragraphs

### 2.5 Code Example Guidelines

**Format:**
```language
// Brief comment explaining purpose
actual code here
// Another comment if needed
```

**Always include:**
- Context sentence before code block
- Comments explaining purpose, not just syntax
- Before/After when showing improvements
- Link to full gist if code is long

**Example Introduction:**
> "Here's how I handled the authentication flow - notice the early return pattern that saved me from callback hell:"

---

## Part 3: Gujarati Writing Guidelines

### 3.1 Structure Template (Newsletter)

```markdown
# AI આપણી સાથે [Number]: [Topic]

📰 તાજા સમાચાર
[News item 1 - 2-3 paragraphs]
[News item 2 - 2-3 paragraphs]
[News item 3 - 2-3 paragraphs]

💡 નવા કોન્સેપ્ટ
[Main concept explanation]
[Cricket/cultural analogy]
[Practical application]

🛠️ ટૂલ ઓફ ધ ઇશ્યુ
[Tool name and purpose]
[How to use it]
[When it's most useful]

✨ પ્રોમ્પ્ટ પ્રયોગશાળા
[Prompt template with {variables}]
[Explanation of each component]
[Example output]
```

### 3.2 Bilingual Rules

**ALWAYS keep in English:**
- Brand names: ChatGPT, Claude, Google, OpenAI
- Technical terms: LLM, RAG, API, hallucination, prompt
- Tool names: Perplexity, Slack, Tableau
- Framework names: Chain of Thoughts, Zero-Shot

**ALWAYS translate to Gujarati:**
- Explanatory sentences
- Analogies and examples
- Instructions to readers
- Cultural references

**Transliteration Examples:**
- Hallucination → હેલ્યુસિનેશન
- System Prompt → સિસ્ટમ પ્રોમ્પ્ટ
- Star Wars → સ્ટાર વોર્સ

### 3.3 Key Phrases

**Community framing:**
- આપણે (we/us) - use frequently
- તમે (you) - for direct address
- તમારી (your) - when addressing reader's needs

**Sentence starters:**
- ધારો કે (Suppose that...) - for examples
- જ્યારે (When...) - for scenarios
- પણ (But...) - for contrasts
- જે (Which/that...) - for elaboration

**Engagement phrases:**
- તમારી સમસ્યાઓ મોકલો (Send your problems)
- આવો આવો (Come, come) - welcoming
- શું તમે પણ...? (Have you also...?) - rhetorical engagement

### 3.4 Cultural References to Include

**Cricket (Primary):**
- Virat Kohli, Sachin Tendulkar references
- IPL match scenarios
- Batting positions as role metaphors
- Coach-player dynamics

**Cultural Touchstones:**
- Gujarati proverbs (તાળી એક હાથે ન વગાડાય)
- Festival references (Diwali, Navaratri)
- Food analogies (cooking, recipes)
- Kite flying (patan-baazi)

**Historical/Literary:**
- Tulsidas poetry
- Mahatma Gandhi quotes
- Sanskrit shlokas (when relevant)
- A.R. Rahman, Amit Trivedi (music)

---

## Part 4: Analogy Construction

### 4.1 Primary Analogy Domains

| Domain | Use For | Examples |
|--------|---------|----------|
| Cricket | Roles, strategies, teamwork | Batting positions for prompting roles |
| Star Wars | Journeys, forces, conflicts | "The dark side of over-engineering" |
| Cooking | Processes, ingredients, recipes | "Prompts are like recipes with variables" |
| Travel/Navigation | Discovery, exploration | "Treasure map for codebase" |
| Orchestra | Coordination, harmony | "Different services playing in tune" |

### 4.2 Analogy Construction Pattern

**Formula:**
```
[Familiar concept from domain] → [Technical concept being explained]
```

**English Example:**
> "Think of the context window like a working memory - just like you can only hold about seven things in your head at once, the model has a limit to how much it can consider."

**Gujarati Example:**
> "જેમ ક્રિકેટમાં ઓપનર અને મિડલ ઓર્ડર બેટ્સમેનની ભૂમિકા અલગ હોય, તેમ AI ને પણ અલગ ભૂમિકા આપવાથી સારા પરિણામ મળે."

### 4.3 When to Use Analogies

**DO use analogies for:**
- Abstract concepts (context window, embeddings)
- Process explanations (RAG pipeline, training)
- Role definitions (system prompts, user prompts)
- Strategy comparisons (different approaches)

**DON'T overuse analogies for:**
- Simple, concrete concepts
- When technical term is already clear
- When analogy requires more explanation than concept

---

## Part 5: Post Types and Formats

### 5.1 Technical Tutorial (English)

**Length:** 2,000-4,000 words
**Structure:**
1. Problem introduction (why this matters)
2. Background/context
3. Step-by-step solution with code
4. Personal lessons/gotchas
5. Resources and next steps
6. "May the force be with you" closing

**Voice Emphasis:**
- More technical precision
- Code examples central
- Personal failures and learnings
- Numbered lists for steps

### 5.2 Career/Experience Post (English)

**Length:** 1,500-2,500 words
**Structure:**
1. Narrative hook
2. Journey description
3. Key lessons (numbered)
4. Recommendations
5. Reflection and closing

**Voice Emphasis:**
- More personal vulnerability
- Story-driven progression
- "What I wish I knew" framing
- Community engagement at end

### 5.3 Newsletter Issue (Gujarati)

**Length:** 1,500-2,500 words
**Structure:** Fixed four-section format (see 3.1)

**Voice Emphasis:**
- Educational but accessible
- Cricket analogy in concept section
- Practical tool every issue
- Prompt template always included

### 5.4 Cultural Commentary (Gujarati)

**Length:** 2,000-3,500 words
**Structure:**
1. Current situation/event
2. Historical context
3. Analysis with comparisons
4. Balanced judgment
5. Future outlook/recommendations

**Voice Emphasis:**
- Deeper cultural references
- More elaborate arguments
- Community/reader engagement
- Series format for large topics

---

## Part 6: LLM Co-Writing Protocol

### 6.1 Pre-Writing Checklist

Before starting a co-written post:
- [ ] Topic and audience clarity
- [ ] Key points to cover
- [ ] Relevant personal experiences to include
- [ ] Analogies/references to incorporate
- [ ] Target length and format

### 6.2 Voice Preservation Prompts

**For LLM context, provide:**
```
Voice Requirements:
- Use parenthetical asides frequently
- Include at least one cricket/Star Wars reference
- Add "In my observation" or "In my experience" qualifiers
- Maintain mentor-to-peer tone, not lecturer
- End with "May the force be with you" variant
- Keep casual markers: "bit," "till," contractions
```

### 6.3 Post-Writing Review Checklist

After LLM draft, verify:

**Signature Elements:**
- [ ] Star Wars reference included
- [ ] "May the force be with you" closing
- [ ] Personal anecdote or experience
- [ ] Opinion markers present

**Voice Authenticity:**
- [ ] Parenthetical asides present
- [ ] Casual language preserved (not over-formalized)
- [ ] Cricket/cultural analogy if Gujarati
- [ ] Community framing ("we" not distant "one")

**Red Flags to Fix:**
- [ ] Remove corporate/marketing language
- [ ] Add personality to generic statements
- [ ] Inject self-deprecating note if too polished
- [ ] Vary sentence length if too uniform

### 6.4 Example Voice Corrections

**LLM Draft (Too Formal):**
> "This implementation provides a robust solution for the identified problem."

**Corrected:**
> "This approach (finally!) solved the problem I'd been wrestling with for weeks. It's not perfect, but it works."

**LLM Draft (Missing Personality):**
> "The following steps outline the process for configuration."

**Corrected:**
> "Here's how I set this up - and the gotcha that cost me three hours of debugging is in step 4."

---

## Part 7: Reference Tables

### 7.1 Phrase Bank

| Situation | English | Gujarati |
|-----------|---------|----------|
| Opening | "Here's the thing..." | "ધારો કે..." |
| Transition | "And that's why..." | "એટલે જ..." |
| Opinion | "In my observation..." | "મારા અનુભવ મુજબ..." |
| Contrast | "That said..." | "પણ..." |
| Closing | "May the force be with you" | "મે ધ શક્તિ બી વિથ યુ" |
| Community | "We've all been there" | "આપણે બધાએ આ અનુભવ્યું છે" |

### 7.2 Analogy Quick Reference

| Technical Concept | Go-To Analogy |
|-------------------|---------------|
| Context window | Working memory / Cricket innings limit |
| System prompt | Company training / Coach's strategy |
| User prompt | Specific question / Batting order decision |
| RAG | Librarian finding books / Research assistant |
| Fine-tuning | Specialized training / Position-specific coaching |
| Temperature | Creativity dial / Risk-taking in batting |
| Hallucination | Confident wrong answer / Overconfident shot |

### 7.3 Post Ending Variants

| Situation | Ending |
|-----------|--------|
| Technical post | "May the force (and your tests) be with you" |
| Career post | "May the force be with you on your journey" |
| AI/LLM post | "May the force (and the LLMs) be with you" |
| Debugging post | "May the force (and the debugger) be with you" |
| Standard | "May the force be with you" |
| Gujarati | "મે ધ શક્તિ બી વિથ યુ" |

---

## Part 8: Quality Checklist

### 8.1 Before Publishing (English)

**Structure:**
- [ ] Clear title reflecting content
- [ ] Hook in first paragraph
- [ ] Logical flow between sections
- [ ] Code examples have context
- [ ] Personal lesson included
- [ ] "May the force" closing

**Voice:**
- [ ] Parentheticals present
- [ ] Casual tone maintained
- [ ] Self-deprecating note included
- [ ] Opinion markers used appropriately
- [ ] Not over-formalized by LLM

**Content:**
- [ ] Accurate technical information
- [ ] Practical takeaways clear
- [ ] Links and references included
- [ ] Code tested and working

### 8.2 Before Publishing (Gujarati Newsletter)

**Structure:**
- [ ] Four sections with emoji markers
- [ ] 3 news items
- [ ] 1 concept with analogy
- [ ] 1 tool recommendation
- [ ] 1 prompt template

**Voice:**
- [ ] "આપણે" community framing
- [ ] Technical English preserved
- [ ] Cricket/cultural analogy present
- [ ] No formal greetings/sign-offs

**Content:**
- [ ] Current AI news covered
- [ ] Practical application clear
- [ ] Template includes variables
- [ ] Culturally relevant examples

---

## Quick Fixes

### If the post feels too formal:
1. Add a parenthetical aside
2. Insert "Here's the thing..." opener
3. Include a self-deprecating note
4. Replace "one should" with "I suggest"

### If the post lacks personality:
1. Add a personal struggle/failure story
2. Insert Star Wars/cricket reference
3. Add opinion with "In my observation"
4. Include rhetorical question

### If the post is too long:
1. Cut redundant explanations
2. Move detailed info to footnotes
3. Combine similar points into lists
4. Keep one strong analogy, cut weak ones

### If the post is too short:
1. Add personal experience section
2. Expand with practical examples
3. Include "what I learned" reflection
4. Add code examples with context

---

## Final Note

This guide captures the patterns from 14 years of writing across three platforms. The goal isn't robotic adherence but internalized understanding. The best posts will naturally incorporate these elements because they reflect genuine thinking and communication style.

**Key principle:** Keep the soul human, let AI help with structure.

**And as always - May the force be with you.**

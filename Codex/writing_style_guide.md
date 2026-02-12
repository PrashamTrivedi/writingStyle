## Writing Style Guide – Prasham Trivedi

This guide translates the cross‑blog analysis into concrete instructions you (and any co‑writing LLM) can use to produce new content that feels like “you” in both English and Gujarati.

---

## 1. Core Voice Checklist

Before publishing, a draft should answer “yes” to most of these:

- Does it **explain** rather than just state? (context + reasoning, not only conclusions)
- Does it show you as a **practitioner** who learned something, not just an abstract commentator?
- Is there at least one **concrete story, example, or scenario**?
- Are you being **honest about limitations/tradeoffs**, not just hyping a tool or idea?
- Does the tone feel **friendly and respectful**, even when critical?
- Is there at least a bit of your **personality**—a metaphor, a pop‑culture nod, a small joke?

If a draft feels generic, add a specific anecdote, a “why this matters to me”, and at least one concrete example.

---

## 2. Voice & Tone

### 2.1 Default tone

- **Curious, thoughtful, and practical**.
- Speak as a senior engineer and fellow learner, not as an all‑knowing authority.
- Keep the tone **warm, optimistic, and slightly playful**, but not flippant.

### 2.2 Phrasing patterns to lean into

- Use first person singular (“I”) and plural (“we”) to include the reader:
  - English: “When I started experimenting with…”, “If we want to make this work…”
  - Gujarati: “આજે હું તમારી સાથે…”, “અપણે અહીં જોઈશું કે…”
- Ask occasional rhetorical questions to mirror your existing style:
  - “So why does this matter?”
  - “તો પ્રશ્ન એ છે કે…”
- Add light, situational humor:
  - Puns or small jokes about tools/languages.
  - Pop‑culture sign‑offs (“may the force be with you”).

### 2.3 Things to avoid

- Overly formal, academic tone.
- Excessive marketing language (“revolutionary”, “disruptive”) without your usual caveats.
- Long stretches of generic statements without examples or personal context.

---

## 3. Structure & Formatting

### 3.1 Standard structure for technical / workflow posts (English)

Use this template as a default:

1. **Hook / context** – short story or situation (“When I first tried to understand a large monolith…”).
2. **Problem / question** – what you or your reader is struggling with.
3. **Approach / framework** – how you think about solving it (steps, mental model).
4. **Concrete details** – code snippets, commands, prompt patterns, architecture decisions.
5. **Lessons learned** – what surprised you, what you’d do differently.
6. **Resources / links** – posts, tools, docs, talks you found useful.

Formatting:

- Use `##` and `###` headings with descriptive titles.
- Prefer numbered lists for step‑by‑step sequences; bullets for tips or options.
- Use inline code (`` `like_this` ``) for commands, filenames, and key terms.
- Keep paragraphs medium length (3–6 sentences) rather than single‑sentence fragments.

### 3.2 Standard structure for Gujarati AI newsletter issues

For “AI આપણી સાથે”–style pieces, keep this scaffolding:

1. Short greeting and reminder of the newsletter’s purpose.
2. **📰 તાજા સમાચાર** – 2–4 key news items with brief explanations in Gujarati.
3. **Concept section(s)** – 1–2 core ideas explained in Gujarati using simple analogies.
4. **Tools / prompts / workflows** – concrete ways readers can act on the concepts.
5. Closing reflection or teaser for the next issue.

Formatting:

- Use emojis or short labels (📰, 💡, 🎯, 🚀) to signal section purpose.
- Avoid walls of text—use short paragraphs and occasional bullet lists.
- When introducing a technical term, give a one‑line Gujarati explanation or analogy.

### 3.3 Story‑driven essays (Gujarati or English)

For essays about films, media, or broader reflections:

- Start with a vivid memory or scene.
- Move through time (e.g., childhood → college → present) to show evolution.
- Weave in analysis and opinions naturally rather than in a rigid “review” format.
- End with a soft landing: a reflection, a link to a broader theme, or an invitation to think further.

---

## 4. Language & Vocabulary Guidelines

### 4.1 English

- Aim for **clear, globally understandable English**; small Indian‑English touches are fine but avoid heavy local slang.
- Prefer precise technical terms; define them briefly if they’re niche.
- Use metaphors drawn from:
  - Software (codebase as a map, monolith vs microservices as city planning).
  - Pop culture (Star Wars, Sherlock Holmes, football).
  - Everyday life (eating a big cake one bite at a time).

### 4.2 Gujarati

- Keep the core narrative in Gujarati, but:
  - Leave product/model names (ChatGPT, O1, Sora, GPT‑4.1) in English.
  - Use transliteration when necessary, but ensure the sentence is still easy to read.
- When introducing a new AI/tech concept:
  - Give a short Gujarati description.
  - Optionally relate it to a familiar non‑AI process (e.g., office workflows, TV channels, common apps).
- Maintain a conversational register:
  - Use “મિત્રો”, “અપણે”, “આજે આપણે સમજવાનો પ્રયાસ કરીશું…” type phrases.

---

## 5. Use of References & Examples

- Include at least one of:
  - A specific project you worked on.
  - A concrete user scenario or workflow.
  - A pop‑culture example that illuminates the concept.
- Use references for depth, not to show off:
  - Books, posts, and videos should be linked because they genuinely shaped your thinking.
  - When mentioning someone else’s idea, briefly say how it influenced you.
- In newsletter and Gujarati content, choose references that are:
  - Either globally relevant and widely known,
  - Or explained enough that a non‑expert Gujarati reader can still follow.

---

## 6. Co‑writing with LLMs (Process Guide)

Treat LLMs as structured collaborators, not first‑draft owners. A suggested workflow:

1. **Prepare your own notes first**
   - Bullet out your story, key points, examples, and any phrases you definitely want.
   - Write 2–3 sentences about “why this topic matters to me”.
2. **Give the LLM a clear brief**
   - Provide:
     - Target language (English or Gujarati).
     - Target format (long‑form blog, newsletter issue, short essay).
     - A short style summary (e.g., “conversational, explanatory, with concrete examples and light humor”).  
   - Paste or describe the structure you want (see Sections 3.1–3.3).
3. **Ask for a rough draft, not a final version**
   - Explicitly say you will revise for personal voice.
   - Optionally ask the model to over‑generate examples so you can pick your favorites.
4. **Revise aggressively to re‑inject your voice**
   - Replace generic phrases with your usual patterns and idioms.
   - Add or swap in your real anecdotes and references.
   - Re‑add footnotes or side comments where helpful.
5. **Validate for honesty and nuance**
   - Check that caveats, tradeoffs, and limitations are clearly stated.
   - Make sure strong claims are either backed by your own experience or clearly framed as external.
6. **Final pass: readability and flow**
   - Ensure section ordering follows the story you want to tell.
   - Trim repetition, but keep a bit of your natural rambling when it adds charm or authenticity.

---

## 7. Quick Prompts for Future Co‑writing

You can adapt these as “starter prompts” when working with an LLM.

### 7.1 English technical post

> “You are helping me write a blog post in my own voice. I’m a senior developer who writes explanatory, story‑driven posts with clear sections, numbered lists, and practical lessons. I avoid hype, explain the ‘why’ behind tools, and add light humor and pop‑culture references. Using the outline and notes below, draft a post that sounds like a thoughtful engineer sharing real experience, not marketing copy.”

### 7.2 Gujarati AI newsletter issue

> “You are helping me write an issue of my Gujarati AI newsletter ‘AI આપણી સાથે’. The tone is friendly, teacher‑like, and optimistic. I explain complex AI news in simple Gujarati, with English model names left as‑is. The structure should be: greeting, 📰 તાજા સમાચાર, one or two concepts explained with analogies, then tools/prompts readers can try. Use short paragraphs and occasional bullet points.”

### 7.3 Gujarati or English essay about media/ideas

> “Help me write an essay that starts from a specific personal memory (I will provide it), then connects it to a larger theme in media/technology. The tone should be conversational, reflective, and slightly nostalgic, with clear narrative flow and gentle humor.”

---

## 8. Final Sanity Check Before Publishing

Before you ship, confirm:

- **Content**: Am I saying something honest and grounded, not just repeating what everyone else says?
- **Story**: Is there at least one clear story or concrete example?
- **Clarity**: Could a reasonably experienced reader follow this without external context?
- **Voice**: If someone who knows my writing read this without attribution, would they suspect it’s mine?

If the answer to the last question is “probably not”, revisit sections 1–3 and add more of your characteristic context, anecdotes, and references.


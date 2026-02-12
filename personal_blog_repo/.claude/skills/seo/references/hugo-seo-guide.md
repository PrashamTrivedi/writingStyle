# Hugo Blog SEO Best Practices

## Frontmatter Optimization

### Essential Fields

**title**: 50-60 characters
- Front-load primary keyword
- Make it compelling (include numbers, power words, questions)
- Example: "10 AI Agent Mistakes That Cost Me 20 Hours (And How to Avoid Them)"

**description**: 150-160 characters
- Include primary keyword naturally
- Add value proposition
- Include call-to-action if space allows
- Example: "Real-world comparison of 3 AI coding agents tested on writing analysis. Claude scored 9.5/10. Learn which agent fits your workflow."

**meta**: Similar to description, optimized for social sharing
- Can be slightly different focus than description
- Test on Twitter/LinkedIn preview

**url**: 3-5 words, keyword-rich slug
- Use hyphens, not underscores
- Avoid stop words (a, the, in, on) unless necessary
- Example: "ai-agent-comparison-results" vs "the-ai-agent-comparison"

**keywords**: 8-15 relevant keywords/phrases
- Primary keyword first
- Include long-tail variations
- Mix broad and specific terms
- Example: ["AI agent comparison", "Claude vs Gemini", "best AI coding agent"]

**tags**: 3-7 focused tags
- Use for internal taxonomy
- Should match your site's existing tag structure
- More specific than keywords

## Content Structure

### Opening (First 100 words)
- Include primary keyword naturally
- Hook the reader immediately
- Set clear expectations
- Example: Start with a problem, surprising stat, or bold claim

### Heading Hierarchy
- One H1 only (your title)
- 3-5 H2 sections for 1000-1500 word posts
- Use H3 for subsections within H2s
- Include keywords in 1-2 H2 headings naturally

### Paragraph Length
- Max 3-4 sentences per paragraph
- Mix short (1-2 sentence) and medium (3-4 sentence) paragraphs
- Use line breaks generously

### Lists and Formatting
- Use bullet lists for 3+ similar items
- Use numbered lists for sequential steps
- Bold key takeaways
- Use code blocks for technical content

## Keyword Strategy

### Keyword Placement Priority
1. Title (mandatory)
2. First 100 words (mandatory)
3. At least one H2 heading
4. Naturally throughout body (1-2% density)
5. Image alt text
6. URL slug

### Keyword Density
- Target: 1-2% of total words
- Too low (<0.5%): Search engines won't identify topic
- Too high (>3%): Looks like spam

### Long-tail Keywords
- Use natural variations in body text
- Target question-based keywords in H2s
- Example: Instead of just "AI agents", also use "how to choose AI coding agent", "best AI agent for Python"

## Internal Linking

### Best Practices
- 3-5 internal links per post
- Link to related posts on similar topics
- Use descriptive anchor text (not "click here")
- Link early in the post (within first 300 words if possible)

### Hugo-specific
- Use relative URLs: `/posts/related-post` not full URLs
- Consider creating "pillar posts" and linking related posts back
- Use Hugo's `ref` shortcode for type-safe linking

## Images

### Requirements
- Every image needs descriptive alt text
- Alt text should include keyword if natural
- Optimize image file size (use WebP format)
- Descriptive filenames: `ai-agent-comparison-chart.webp` not `image1.webp`

### Recommended
- One image per 300-500 words
- Featured image (Hugo `image` frontmatter field)
- Screenshots, diagrams, or charts for technical posts
- Use Hugo's image processing for responsive images

## Readability

### Sentence Length
- Average: 15-20 words per sentence
- Mix short (5-10 words) and longer (20-25 words) sentences
- Avoid sentences over 30 words

### Transition Words
Use liberally for flow:
- Addition: furthermore, moreover, additionally
- Contrast: however, nevertheless, conversely
- Cause/Effect: therefore, consequently, thus
- Time: meanwhile, subsequently, finally

### Writing Style
- Active voice (85%+ of sentences)
- Second person ("you") for blogs
- Conversational tone
- Break up technical jargon with examples

## Technical SEO for Hugo

### Sitemap
- Hugo auto-generates `sitemap.xml`
- Ensure it's submitted to Google Search Console
- Check `robots.txt` isn't blocking it

### Canonical URLs
- Set `canonifyURLs = true` in config
- Use absolute URLs in frontmatter

### Meta Tags
Hugo template should include:
```html
<meta name="description" content="{{ .Description }}">
<meta property="og:title" content="{{ .Title }}">
<meta property="og:description" content="{{ .Params.meta | default .Description }}">
```

### Performance
- Minify HTML/CSS/JS in Hugo config
- Use CDN (CloudFront for S3)
- Enable compression
- Lazy load images

## Post-Publication Checklist

1. ✅ Google Search Console: Submit URL for indexing
2. ✅ Check mobile preview (responsive design)
3. ✅ Test load speed (PageSpeed Insights)
4. ✅ Share on social (check preview cards)
5. ✅ Monitor analytics after 48 hours
6. ✅ Update internal links from older posts to this one

## Quick Wins

If time is limited, prioritize:
1. Title optimization (50-60 chars, keyword-rich)
2. Description (150-160 chars, compelling)
3. Primary keyword in first 100 words
4. At least 3 H2 headings with clear structure
5. 2-3 internal links to related posts
6. All images have alt text

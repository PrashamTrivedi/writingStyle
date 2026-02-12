---
name: hugo-seo-optimizer
description: Content SEO optimization for Hugo blog posts written in Markdown. Use when the user has finished writing a blog post and wants to optimize it for search engines. Analyzes frontmatter (title, description, keywords, URL) and content structure (headings, readability, keyword placement) to provide actionable recommendations for improving search rankings.
license: Complete terms in LICENSE.txt
---

# Hugo SEO Optimizer

Optimize Hugo blog posts for search engines after writing. Analyzes markdown content and frontmatter to identify SEO issues and provide specific, actionable improvements.

## Workflow

### 1. Run SEO Analysis

Execute the analysis script on the blog post:

```bash
python scripts/analyze_post.py /path/to/blog-post.md
```

The script outputs a scored report covering:
- **Frontmatter**: Title length, description length, keywords, URL slug
- **Content Structure**: Word count, heading hierarchy, paragraph length, images
- **Keyword Optimization**: Keyword placement, density, distribution
- **Readability**: Sentence length, transitions, flow

Each section gets a score out of 10, with specific issues listed.

### 2. Review Recommendations

The report includes prioritized recommendations like:
- Expand title to 50-60 characters
- Add primary keyword to first 100 words
- Break up long paragraphs
- Add more H2 subheadings for structure
- Include internal links to related posts

### 3. Apply Improvements

Work through recommendations in order. For frontmatter changes (title, description, keywords), edit the YAML directly. For content changes (structure, keywords, readability), edit the markdown body.

### 4. Re-analyze

Run the script again after making changes to verify improvements:

```bash
python scripts/analyze_post.py /path/to/blog-post.md
```

Aim for an overall score of 8+/10 before publishing.

## Key Optimization Areas

### Frontmatter
- **Title**: 50-60 chars, keyword-rich, compelling
- **Description**: 150-160 chars, includes primary keyword and value proposition
- **Keywords**: 8-15 relevant terms, primary keyword first
- **URL**: 3-5 word slug, keyword-focused

### Content
- **Word count**: 1000-2000 words for standard posts
- **Heading structure**: One H1, 3-5 H2s, logical hierarchy
- **Paragraphs**: Max 3-4 sentences each
- **Images**: One per 300-500 words, all with alt text

### Keywords
- Primary keyword in title, first 100 words, at least one H2
- 1-2% keyword density throughout body
- Natural variations and long-tail keywords

### Readability
- Average sentence length: 15-20 words
- Use transition words for flow
- Active voice, conversational tone

## Reference Materials

For detailed best practices, refer to:
- `references/hugo-seo-guide.md` - Comprehensive Hugo-specific SEO guide

This reference covers:
- Frontmatter field optimization
- Keyword placement strategies
- Internal linking best practices
- Hugo-specific technical SEO
- Post-publication checklist

Load this reference when the user needs deeper guidance on any aspect of blog SEO beyond what the analysis script provides.

## JSON Output

For programmatic use or integration with other tools:

```bash
python scripts/analyze_post.py /path/to/blog-post.md --json
```

Returns structured JSON with all analysis data and recommendations.

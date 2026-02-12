#!/usr/bin/env python3
"""
Hugo Blog Post SEO Analyzer
Analyzes markdown blog posts with Hugo frontmatter for SEO optimization opportunities.
"""

import re
import sys
import json
from pathlib import Path
from typing import Dict, List, Any
from collections import Counter

class SEOAnalyzer:
    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self.content = self.filepath.read_text(encoding='utf-8')
        self.frontmatter = {}
        self.body = ""
        self._parse_content()
        
    def _parse_content(self):
        """Parse frontmatter and body from markdown file."""
        if not self.content.startswith('---'):
            raise ValueError("No frontmatter found in file")
        
        parts = self.content.split('---', 2)
        if len(parts) < 3:
            raise ValueError("Invalid frontmatter format")
        
        # Parse frontmatter (simple YAML parsing)
        frontmatter_text = parts[1].strip()
        for line in frontmatter_text.split('\n'):
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                
                # Handle arrays
                if value.startswith('[') and value.endswith(']'):
                    value = [v.strip().strip('"').strip("'") for v in value[1:-1].split(',')]
                
                self.frontmatter[key] = value
        
        self.body = parts[2].strip()
    
    def analyze(self) -> Dict[str, Any]:
        """Run complete SEO analysis."""
        return {
            "overall_score": self._calculate_score(),
            "frontmatter_analysis": self._analyze_frontmatter(),
            "content_analysis": self._analyze_content(),
            "keyword_analysis": self._analyze_keywords(),
            "readability_analysis": self._analyze_readability(),
            "recommendations": self._generate_recommendations()
        }
    
    def _analyze_frontmatter(self) -> Dict[str, Any]:
        """Analyze frontmatter SEO elements."""
        issues = []
        scores = {}
        
        # Title analysis
        title = self.frontmatter.get('title', '')
        title_len = len(title)
        if title_len < 30:
            issues.append(f"Title too short ({title_len} chars). Optimal: 50-60 characters.")
            scores['title'] = 3
        elif title_len > 70:
            issues.append(f"Title too long ({title_len} chars). Optimal: 50-60 characters.")
            scores['title'] = 6
        elif 50 <= title_len <= 60:
            scores['title'] = 10
        else:
            scores['title'] = 8
        
        # Description analysis
        desc = self.frontmatter.get('description', '')
        desc_len = len(desc)
        if desc_len < 120:
            issues.append(f"Description too short ({desc_len} chars). Optimal: 150-160 characters.")
            scores['description'] = 4
        elif desc_len > 165:
            issues.append(f"Description too long ({desc_len} chars). Optimal: 150-160 characters.")
            scores['description'] = 6
        elif 150 <= desc_len <= 160:
            scores['description'] = 10
        else:
            scores['description'] = 8
        
        # Meta description
        meta = self.frontmatter.get('meta', '')
        if not meta:
            issues.append("Missing 'meta' field for social sharing.")
            scores['meta'] = 0
        else:
            scores['meta'] = 10
        
        # URL slug
        url = self.frontmatter.get('url', '')
        if not url:
            issues.append("Missing URL slug.")
            scores['url'] = 0
        elif len(url.split('-')) < 3:
            issues.append("URL slug could be more descriptive (use 3-5 words).")
            scores['url'] = 6
        else:
            scores['url'] = 10
        
        # Keywords
        keywords = self.frontmatter.get('keywords', [])
        if not keywords:
            issues.append("No keywords defined.")
            scores['keywords'] = 0
        elif len(keywords) < 5:
            issues.append(f"Only {len(keywords)} keywords. Aim for 8-15 relevant keywords.")
            scores['keywords'] = 5
        elif len(keywords) > 20:
            issues.append(f"Too many keywords ({len(keywords)}). Focus on 8-15 most relevant.")
            scores['keywords'] = 6
        else:
            scores['keywords'] = 10
        
        avg_score = sum(scores.values()) / len(scores) if scores else 0
        
        return {
            "score": round(avg_score, 1),
            "issues": issues,
            "details": {
                "title_length": title_len,
                "description_length": desc_len,
                "meta_length": len(meta),
                "url_slug": url,
                "keyword_count": len(keywords) if isinstance(keywords, list) else 0
            }
        }
    
    def _analyze_content(self) -> Dict[str, Any]:
        """Analyze content structure and formatting."""
        issues = []
        scores = {}
        
        # Word count
        words = len(self.body.split())
        if words < 600:
            issues.append(f"Content is short ({words} words). Aim for 1000-2000 words for better SEO.")
            scores['length'] = 4
        elif words > 3000:
            issues.append(f"Content is very long ({words} words). Consider breaking into series.")
            scores['length'] = 7
        elif 1000 <= words <= 2000:
            scores['length'] = 10
        else:
            scores['length'] = 8
        
        # Heading structure
        h1_count = len(re.findall(r'^# ', self.body, re.MULTILINE))
        h2_count = len(re.findall(r'^## ', self.body, re.MULTILINE))
        h3_count = len(re.findall(r'^### ', self.body, re.MULTILINE))
        
        if h1_count > 1:
            issues.append(f"Multiple H1 headings ({h1_count}). Use only one H1 (usually the title).")
            scores['headings'] = 4
        elif h2_count == 0:
            issues.append("No H2 headings. Structure content with clear subheadings.")
            scores['headings'] = 5
        elif h2_count < 3 and words > 1000:
            issues.append(f"Only {h2_count} H2 headings for {words} words. Add more structure.")
            scores['headings'] = 7
        else:
            scores['headings'] = 10
        
        # Paragraph analysis
        paragraphs = [p for p in self.body.split('\n\n') if p.strip() and not p.strip().startswith('#')]
        long_paragraphs = [p for p in paragraphs if len(p.split()) > 100]
        
        if long_paragraphs:
            issues.append(f"{len(long_paragraphs)} paragraphs over 100 words. Break them up for readability.")
            scores['paragraphs'] = 6
        else:
            scores['paragraphs'] = 10
        
        # Image analysis
        images = re.findall(r'!\[([^\]]*)\]', self.body)
        if not images:
            issues.append("No images found. Visual content improves engagement.")
            scores['images'] = 5
        else:
            missing_alt = [img for img in images if not img.strip()]
            if missing_alt:
                issues.append(f"{len(missing_alt)} images missing alt text.")
                scores['images'] = 6
            else:
                scores['images'] = 10
        
        avg_score = sum(scores.values()) / len(scores) if scores else 0
        
        return {
            "score": round(avg_score, 1),
            "issues": issues,
            "details": {
                "word_count": words,
                "h1_count": h1_count,
                "h2_count": h2_count,
                "h3_count": h3_count,
                "paragraph_count": len(paragraphs),
                "long_paragraphs": len(long_paragraphs),
                "image_count": len(images)
            }
        }
    
    def _analyze_keywords(self) -> Dict[str, Any]:
        """Analyze keyword usage and placement."""
        issues = []
        keywords = self.frontmatter.get('keywords', [])
        
        if not keywords:
            return {
                "score": 0,
                "issues": ["No keywords defined to analyze."],
                "details": {}
            }
        
        # Extract primary keyword (first one)
        primary_keyword = keywords[0].lower() if isinstance(keywords, list) and keywords else ""
        
        # Check keyword in title
        title = self.frontmatter.get('title', '').lower()
        title_has_keyword = primary_keyword in title
        
        # Check keyword in first 100 words
        first_100 = ' '.join(self.body.split()[:100]).lower()
        keyword_in_intro = primary_keyword in first_100
        
        # Check keyword in headings
        headings = re.findall(r'^#+\s+(.+)$', self.body, re.MULTILINE)
        headings_with_keyword = sum(1 for h in headings if primary_keyword in h.lower())
        
        # Calculate keyword density
        body_lower = self.body.lower()
        keyword_count = body_lower.count(primary_keyword)
        word_count = len(self.body.split())
        keyword_density = (keyword_count / word_count * 100) if word_count > 0 else 0
        
        score = 10
        
        if not title_has_keyword:
            issues.append(f"Primary keyword '{primary_keyword}' not in title.")
            score -= 3
        
        if not keyword_in_intro:
            issues.append(f"Primary keyword '{primary_keyword}' not in first 100 words.")
            score -= 3
        
        if headings_with_keyword == 0:
            issues.append(f"Primary keyword '{primary_keyword}' not in any headings.")
            score -= 2
        
        if keyword_density < 0.5:
            issues.append(f"Keyword density too low ({keyword_density:.2f}%). Aim for 1-2%.")
            score -= 1
        elif keyword_density > 3:
            issues.append(f"Keyword density too high ({keyword_density:.2f}%). May look like spam. Aim for 1-2%.")
            score -= 2
        
        return {
            "score": max(0, score),
            "issues": issues,
            "details": {
                "primary_keyword": primary_keyword,
                "in_title": title_has_keyword,
                "in_intro": keyword_in_intro,
                "in_headings": headings_with_keyword,
                "keyword_count": keyword_count,
                "keyword_density": round(keyword_density, 2)
            }
        }
    
    def _analyze_readability(self) -> Dict[str, Any]:
        """Analyze content readability."""
        issues = []
        
        # Average sentence length
        sentences = re.split(r'[.!?]+', self.body)
        sentences = [s.strip() for s in sentences if s.strip()]
        avg_sentence_length = sum(len(s.split()) for s in sentences) / len(sentences) if sentences else 0
        
        score = 10
        
        if avg_sentence_length > 25:
            issues.append(f"Average sentence length is {avg_sentence_length:.1f} words. Aim for 15-20 words.")
            score -= 3
        elif avg_sentence_length < 10:
            issues.append(f"Average sentence length is {avg_sentence_length:.1f} words. Sentences too short.")
            score -= 1
        
        # Check for transition words
        transition_words = ['however', 'therefore', 'moreover', 'furthermore', 'additionally', 
                           'consequently', 'meanwhile', 'nevertheless', 'thus', 'hence']
        body_lower = self.body.lower()
        transitions_found = sum(1 for word in transition_words if word in body_lower)
        
        if transitions_found < 3:
            issues.append("Use more transition words for better flow (however, therefore, etc.).")
            score -= 2
        
        return {
            "score": max(0, score),
            "issues": issues,
            "details": {
                "avg_sentence_length": round(avg_sentence_length, 1),
                "sentence_count": len(sentences),
                "transition_words_found": transitions_found
            }
        }
    
    def _generate_recommendations(self) -> List[str]:
        """Generate actionable recommendations."""
        recommendations = []
        
        # Title optimization
        title = self.frontmatter.get('title', '')
        if len(title) < 50:
            recommendations.append(f"📝 Expand title to 50-60 chars (currently {len(title)}). Make it more specific and keyword-rich.")
        
        # Description optimization
        desc = self.frontmatter.get('description', '')
        if len(desc) < 150:
            recommendations.append(f"📝 Expand description to 150-160 chars (currently {len(desc)}). Include primary keyword and call-to-action.")
        
        # Content structure
        word_count = len(self.body.split())
        h2_count = len(re.findall(r'^## ', self.body, re.MULTILINE))
        if word_count > 800 and h2_count < 4:
            recommendations.append("📚 Add more H2 subheadings to improve scannability. Aim for one every 200-300 words.")
        
        # Keyword usage
        keywords = self.frontmatter.get('keywords', [])
        if keywords and isinstance(keywords, list):
            primary_keyword = keywords[0].lower()
            if primary_keyword not in self.frontmatter.get('title', '').lower():
                recommendations.append(f"🎯 Add primary keyword '{primary_keyword}' to title naturally.")
        
        # Internal linking
        link_count = len(re.findall(r'\[([^\]]+)\]\(([^)]+)\)', self.body))
        if link_count < 3:
            recommendations.append("🔗 Add 3-5 internal links to related posts for better site structure.")
        
        # Images
        images = re.findall(r'!\[([^\]]*)\]', self.body)
        if len(images) < 2 and word_count > 800:
            recommendations.append("🖼️ Add more images (aim for one every 300-500 words) to break up text.")
        
        # Call to action
        if 'subscribe' not in self.body.lower() and 'comment' not in self.body.lower():
            recommendations.append("💬 Add a call-to-action at the end (comments, newsletter, related reading).")
        
        return recommendations
    
    def _calculate_score(self) -> float:
        """Calculate overall SEO score."""
        frontmatter = self._analyze_frontmatter()
        content = self._analyze_content()
        keywords = self._analyze_keywords()
        readability = self._analyze_readability()
        
        # Weighted average
        overall = (
            frontmatter['score'] * 0.3 +
            content['score'] * 0.3 +
            keywords['score'] * 0.25 +
            readability['score'] * 0.15
        )
        
        return round(overall, 1)
    
    def print_report(self):
        """Print human-readable report."""
        analysis = self.analyze()
        
        print("=" * 80)
        print(f"SEO ANALYSIS: {self.filepath.name}")
        print("=" * 80)
        print(f"\n🎯 OVERALL SEO SCORE: {analysis['overall_score']}/10\n")
        
        sections = [
            ("📄 FRONTMATTER", analysis['frontmatter_analysis']),
            ("📝 CONTENT STRUCTURE", analysis['content_analysis']),
            ("🔑 KEYWORD OPTIMIZATION", analysis['keyword_analysis']),
            ("📖 READABILITY", analysis['readability_analysis'])
        ]
        
        for title, section in sections:
            print(f"{title}: {section['score']}/10")
            if section['issues']:
                for issue in section['issues']:
                    print(f"  ⚠️  {issue}")
            print()
        
        if analysis['recommendations']:
            print("💡 TOP RECOMMENDATIONS:")
            for rec in analysis['recommendations']:
                print(f"  {rec}")
            print()
        
        print("=" * 80)
    
    def export_json(self) -> str:
        """Export analysis as JSON."""
        return json.dumps(self.analyze(), indent=2)


def main():
    if len(sys.argv) < 2:
        print("Usage: python analyze_post.py <path-to-markdown-file> [--json]")
        sys.exit(1)
    
    filepath = sys.argv[1]
    output_json = '--json' in sys.argv
    
    try:
        analyzer = SEOAnalyzer(filepath)
        
        if output_json:
            print(analyzer.export_json())
        else:
            analyzer.print_report()
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

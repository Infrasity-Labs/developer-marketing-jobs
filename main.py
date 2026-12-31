import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

from fetchers import (
    remoteok, 
    remotive, 
    adzuna,  # Make sure fetchers/adzuna.py exists!
    arbeitnow, 
    greenhouse,
    ashby, 
    yc_ats,
    greenhouse_commoncrawl,
    yc_workatastartup,
    lever,          # NEW
    workable,       # NEW
    remotefront, 
    jobicy,           # NEW
    himalayas,        # NEW
    weworkremotely,   # NEW
    devreljobs,
    devreljob,
    exitfive,
    superpath,
    themincave,
    thejobsapi,
)

# --- CONFIG ---
CATEGORIES = [
    {
        "label": "Developer Advocate / DevRel",
        "description": "Advocates, evangelists and developer-experience engineers who help developers adopt a product through talks, sample code, content and community feedback.",
        "keywords": [
            "api evangelist",
            "community evangelist",
            "developer advocate",
            "developer community manager",
            "developer educator",
            "developer evangelist",
            "developer experience",
            "developer experience engineer",
            "developer marketing",
            "developer outreach manager",
            "developer programs manager",
            "developer relations",
            "developer relations engineer",
            "developer relations manager",
            "developer success",
            "developer success engineer",
            "devrel",
            "devrel engineer",
            "devrel lead",
            "devrel manager",
            "dx engineer",
            "field engineer devrel",
            "head of developer relations",
            "head of devrel",
            "lead developer advocate",
            "open source advocate",
            "platform evangelist",
            "principal developer advocate",
            "senior developer advocate",
            "staff developer advocate",
            "technical advocate",
            "technical community manager",
            "technical evangelist",
            "vp devrel",
            "vp of developer relations",
        ],
    },
    {
        "label": "Technical Writing & Documentation",
        "description": "Technical writers, docs engineers and information architects who own documentation, API references and developer guides.",
        "keywords": [
            "api documentation writer",
            "api writer",
            "content engineer",
            "developer documentation",
            "developer documentation manager",
            "docs engineer",
            "docs lead",
            "docs manager",
            "docs platform engineer",
            "documentation architect",
            "documentation engineer",
            "documentation lead",
            "documentation manager",
            "documentation specialist",
            "documentation strategist",
            "documentation writer",
            "head of documentation",
            "information architect",
            "knowledge base manager",
            "lead technical writer",
            "principal technical writer",
            "senior technical writer",
            "staff technical writer",
            "technical author",
            "technical communication",
            "technical content",
            "technical content writer",
            "technical documentation lead",
            "technical editor",
            "technical writer",
            "content developer",
            "staff content developer",
        ],
    },
    {
        "label": "Developer Marketing",
        "description": "Marketers who reach a technical audience: content, campaigns, lifecycle and growth aimed at developers.",
        "keywords": [
            "api marketing manager",
            "brand marketing",
            "content director",
            "content lead",
            "content manager",
            "content marketing",
            "content marketing manager",
            "content strategist",
            "developer brand manager",
            "developer content creator",
            "developer content manager",
            "developer education manager",
            "developer growth marketer",
            "developer marketer",
            "developer marketing manager",
            "developer marketing director",
            "developer audience",
            "developer growth",
            "developer growth manager",
            "developer community marketing",
            "devtools marketing",
            "devtool marketing",
            "developer tools marketing",
            "developer product marketing",
            "technical marketer",
            "technical marketing lead",
            "technical marketing specialist",
            "field marketing developer",
            "developer marketing",
            "developer marketing lead",
            "developer marketing specialist",
            "senior developer marketer",
            "lead developer marketer",
            "developer programs manager",
            "director of developer marketing",
            "github led growth",
            "github marketing",
            "head of content",
            "head of developer marketing",
            "inbound marketing",
            "marketing and sales specialist",
            "marketing content",
            "senior developer marketing manager",
            "technical content",
            "technical content lead",
            "technical content strategist",
            "technical marketing manager",
            "vp developer marketing",
        ],
    },
    {
        "label": "Product Marketing",
        "description": "Positioning, messaging and launch roles that connect a product to its market and its buyers.",
        "keywords": [
            "competitive intelligence manager",
            "director of product marketing",
            "director product marketing",
            "go to market",
            "go-to-market manager",
            "growth & product marketing",
            "growth and product marketing",
            "growth product marketing",
            "gtm",
            "gtm lead",
            "gtm manager",
            "gtm strategist",
            "head of product marketing",
            "lead product marketer",
            "market intelligence manager",
            "pmm",
            "principal pmm",
            "principal product marketing manager",
            "product launch",
            "product launch manager",
            "product marketer",
            "product marketing",
            "product marketing & growth",
            "product marketing analyst",
            "product marketing and growth",
            "product marketing director",
            "product marketing lead",
            "product marketing leadership",
            "product marketing manager",
            "product messaging",
            "product positioning",
            "senior product marketing",
            "senior product marketing manager",
            "solutions marketing",
            "solutions marketing lead",
            "solutions marketing manager",
            "staff product marketing manager",
            "technical marketing",
            "technical product marketing manager",
            "vp product marketing",
        ],
    },
    {
        "label": "Growth & Demand Generation",
        "description": "Roles that own acquisition, demand generation and pipeline, from growth leads to directors.",
        "keywords": [
            "acquisition marketing manager",
            "business growth manager",
            "chief growth marketing",
            "demand gen lead",
            "demand gen manager",
            "demand generation lead",
            "demand generation manager",
            "director demand gen",
            "director demand generation",
            "director growth marketing",
            "director of demand gen",
            "director of demand generation",
            "director of growth",
            "director of growth marketing",
            "growth & marketing",
            "growth & strategy",
            "growth analyst",
            "growth and marketing",
            "growth and strategy",
            "growth director",
            "growth generalist",
            "growth hacker",
            "growth lead",
            "growth manager",
            "growth marketer",
            "growth marketing",
            "growth marketing lead",
            "growth marketing manager",
            "growth marketing specialist",
            "growth operations",
            "growth operations manager",
            "growth product manager",
            "growth strategist",
            "head of demand generation",
            "head of growth",
            "head of growth & marketing",
            "head of growth and marketing",
            "head of growth marketing",
            "head of strategy and growth",
            "lifecycle marketing",
            "lifecycle marketing manager",
            "performance marketing",
            "performance marketing manager",
            "product growth manager",
            "retention marketing manager",
            "sales & marketing specialist",
            "sales and marketing specialist",
            "senior growth manager",
            "senior growth marketer",
            "senior growth marketing",
            "senior lifecycle marketing manager",
            "senior performance marketing manager",
            "strategy & growth",
            "strategy and growth",
            "strategy and growth lead",
            "user acquisition manager",
            "vice president demand generation",
            "vice president growth",
            "vice president of demand generation",
            "vice president of growth",
            "vice president, growth",
            "vp demand generation",
            "vp growth",
            "vp growth marketing",
            "vp of demand generation",
        ],
    },
    {
        "label": "Marketing Leadership",
        "description": "Senior leadership that runs the marketing function: VP, CMO, director and head-of roles.",
        "keywords": [
            "brand marketing director",
            "brand marketing lead",
            "chief marketing",
            "chief marketing officer",
            "cmo",
            "deputy cmo",
            "director of marketing",
            "evp marketing",
            "fractional cmo",
            "global head of marketing",
            "group marketing director",
            "head of brand",
            "head of brand & communications",
            "head of brand and communications",
            "head of brand marketing",
            "head of global marketing",
            "head of marketing",
            "interim cmo",
            "marketing chief",
            "marketing director",
            "marketing executive",
            "marketing lead",
            "marketing leadership",
            "marketing operations director",
            "marketing vp",
            "part time cmo",
            "regional marketing director",
            "senior director marketing",
            "svp marketing",
            "svp of marketing",
            "vice president brand",
            "vice president marketing",
            "vice president of brand",
            "vice president of marketing",
            "vp brand",
            "vp marketing",
            "vp of brand",
            "vp of marketing",
        ],
    },
    {
        "label": "Community",
        "description": "Roles that build and run developer and user communities: forums, Discord and Slack, events and open-source programs.",
        "keywords": [
            "ambassador program manager",
            "community & content",
            "community & digital collaborations",
            "community & partnerships",
            "community advocate",
            "community and content",
            "community and digital",
            "community and partnerships",
            "community builder",
            "community director",
            "community engagement",
            "community engagement manager",
            "community evangelist",
            "community growth",
            "community growth manager",
            "community lead",
            "community manager",
            "community marketing manager",
            "community operations",
            "community operations manager",
            "community partnerships",
            "community programs manager",
            "community strategist",
            "community success manager",
            "content & community",
            "content and community",
            "content, community",
            "developer community manager",
            "digital collaborations",
            "digital community manager",
            "director of community",
            "discord community manager",
            "forum manager",
            "head of community",
            "head of community engagement",
            "lead community manager",
            "online community manager",
            "principal community manager",
            "senior community manager",
            "slack community manager",
            "technical community manager",
            "vp community",
        ],
    },
    {
        "label": "Full Stack Marketing",
        "description": "Generalist marketers who cover content, demand gen and lifecycle in a single role, common at early-stage startups.",
        "keywords": [
            "full stack content marketer",
            "full stack demand generation",
            "full stack growth",
            "full stack growth marketer",
            "full stack marketer",
            "full stack marketing",
            "full stack marketing lead",
            "full stack marketing manager",
            "full-stack content marketer",
            "full-stack demand generation",
            "full-stack growth",
            "full-stack growth marketer",
            "full-stack marketer",
            "full-stack marketing",
            "full-stack marketing lead",
            "full-stack marketing manager",
            "fullstack growth",
            "fullstack marketer",
            "fullstack marketing",
            "fullstack marketing manager",
            "generalist marketer",
            "generalist marketing manager",
            "marketing generalist",
            "senior full stack marketer",
            "senior full stack marketing manager",
            "senior full-stack marketer",
            "senior full-stack marketing manager",
            "senior fullstack marketer",
            "senior fullstack marketing manager",
            "senior marketing generalist",
            "t-shaped marketer",
        ],
    },
    {
        "label": "SEO / GEO / AEO",
        "description": "Search, generative-engine (GEO) and answer-engine (AEO) optimization, focused on being found by search engines and AI assistants.",
        "whole_word": True,
        "keywords": [
            "seo",
            "seo manager",
            "seo specialist",
            "seo strategist",
            "seo executive",
            "seo expert",
            "seo & aio manager",
            "seo/aeo manager",
            "aeo",
            "aio manager",
            "geo specialist",
            "geo strategist",
            "answer engine optimization",
            "generative engine optimization",
            "ai search optimization",
            "search engine optimization",
        ],
    },


]
MAX_AGE_DAYS = 90
MAX_JOBS_PER_CATEGORY = 1000
README_PATH = Path("README.md")
# --------------

def _norm(text):
    """Lowercase and drop commas so "Director, Demand Generation" matches "director demand generation"."""
    return " ".join(text.lower().replace(",", " ").split())

def categorize(job, cats=None):
    """Return the first category label this job matches, or None."""
    if cats is None:
        cats = CATEGORIES
    
    text = _norm(job["title"] + " " + " ".join(job.get("tags", [])))
    for cat in cats:
        if cat.get("whole_word"):
            # Short keywords like "seo" must not match inside "Seoul"
            if any(re.search(r"(?<![a-z0-9])" + re.escape(_norm(kw)) + r"(?![a-z0-9])", text)
                   for kw in cat["keywords"]):
                return cat["label"]
        elif any(_norm(kw) in text for kw in cat["keywords"]):
            return cat["label"]
    return None

def is_recent(job):
    """Check if job was posted within MAX_AGE_DAYS."""
    posted = job.get("posted", "")
    
    # Handle empty/missing dates
    if not posted:
        return True
    
    # Handle integer timestamps (Unix epoch)
    if isinstance(posted, int):
        try:
            dt = datetime.fromtimestamp(posted, tz=timezone.utc)
        except:
            return True
    
    # Handle string dates
    elif isinstance(posted, str):
        try:
            # Remove 'Z' and replace with '+00:00' for ISO format
            posted_cleaned = posted.replace("Z", "+00:00")
            dt = datetime.fromisoformat(posted_cleaned)
        except:
            # Try parsing as timestamp string
            try:
                dt = datetime.fromtimestamp(int(posted), tz=timezone.utc)
            except:
                return True
    else:
        return True
    
    # Ensure timezone-aware
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    
    age = (datetime.now(timezone.utc) - dt).days
    return age <= MAX_AGE_DAYS

def dedupe(jobs):
    seen = set()
    out = []
    for j in jobs:
        key = (j["company"].lower().strip(), j["title"].lower().strip())
        if key in seen:
            continue
        seen.add(key)
        out.append(j)
    return out

def format_table(jobs):
    """Format a list of jobs as a markdown table."""
    if not jobs:
        return "_No open roles in the last 90 days._\n"
    
    lines = [
        "| Role | Company | Location | Apply |",
        "|------|---------|----------|-------|",
    ]
    for j in jobs[:MAX_JOBS_PER_CATEGORY]:
        title = (j.get("title", "") or "").replace("|", "/")[:80]
        company = (j.get("company", "") or "").replace("|", "/")[:40]
        location = (j.get("location", "") or "").replace("|", "/")[:30]
        url = j.get("url", "#")
        
        lines.append(f"| {title} | {company} | {location} | [→]({url}) |")
    
    return "\n".join(lines) + "\n"

def build_sections(jobs, yc_jobs, active_categories=None):
    if active_categories is None:
        active_categories = CATEGORIES
    
    buckets = {cat["label"]: [] for cat in active_categories}
    for j in jobs:
        label = categorize(j, active_categories)
        if label:
            buckets[label].append(j)
    
    # YC buckets
    yc_buckets = {cat["label"]: [] for cat in active_categories}
    for j in yc_jobs:
        label = categorize(j, active_categories)
        if label:
            yc_buckets[label].append(j)

    # Build markdown sections
    sections = []
    total = 0
    
    # Regular categorized jobs
    for cat in CATEGORIES:
        label = cat["label"]
        cat_jobs = buckets[label]
        
        sections.append(f"## {label}\n")
        if cat.get("description"):
            sections.append(f"_{cat['description']}_\n")
        sections.append(format_table(cat_jobs))
        
        if cat_jobs:
            total += len(cat_jobs[:MAX_JOBS_PER_CATEGORY])
    
    # Add YC jobs section with categories
    sections.append("## Y Combinator Startups\n")
    sections.append("_Open roles at Y Combinator-backed startups, grouped by the same categories._\n")
    
    yc_total = 0
    for cat in CATEGORIES:
        label = cat["label"]
        yc_cat_jobs = yc_buckets[label]
        
        if yc_cat_jobs:
            sections.append(f"### {label}\n")
            sections.append(format_table(yc_cat_jobs))
            yc_total += len(yc_cat_jobs[:MAX_JOBS_PER_CATEGORY])
    
    if yc_total == 0:
        sections.append("_No categorized YC jobs found in the last 90 days._\n")
    
    total += yc_total
    
    return "\n".join(sections), total

def update_readme(content_md):
    """Replace job section in README between markers."""
    content = README_PATH.read_text(encoding="utf-8")
    
    start_marker = "<!-- JOBS:START -->"
    end_marker = "<!-- JOBS:END -->"
    
    start_idx = content.find(start_marker)
    end_idx = content.find(end_marker)
    
    if start_idx == -1 or end_idx == -1:
        print("❌ ERROR: Job markers not found in README.md")
        print(f"  Looking for: {start_marker}")
        print(f"  and: {end_marker}")
        return
    
    # Rebuild: keep before + new jobs + keep after
    new_content = (
        content[:start_idx + len(start_marker)] +
        "\n\n" + content_md + "\n" +
        content[end_idx:]
    )
    
    README_PATH.write_text(new_content, encoding="utf-8")
    size_kb = len(new_content) / 1024
    print(f"✅ Updated README.md ({size_kb:.1f} KB)")

def sort_key(job):
    """Convert posted date to comparable format for sorting."""
    posted = job.get("posted", "")
    
    # Handle integer timestamps
    if isinstance(posted, int):
        return posted
    
    # Handle string dates
    if isinstance(posted, str) and posted:
        try:
            dt = datetime.fromisoformat(posted.replace("Z", "+00:00"))
            return int(dt.timestamp())
        except:
            return 0
    
    # Default for missing dates
    return 0

def main():
    all_jobs = []
    yc_jobs = []
    
    # Only include working fetchers
    fetchers = [
        remoteok, 
        remotive, 
        adzuna, 
        arbeitnow,
        greenhouse,
        ashby, 
        yc_ats,
        greenhouse_commoncrawl,
        yc_workatastartup,
        lever,          # NEW
        workable,       # NEW
        remotefront, 
        jobicy,           # NEW
        himalayas,        # NEW
        weworkremotely,   # NEW
        devreljobs,
        devreljob,
        exitfive,
        superpath,
        themincave,
        thejobsapi,
    ]
    import os
    
    if os.getenv("ANTHROPIC_API_KEY"):
        print("🤖 Expanding job categories with Claude...")
        from skills.keyword_expander import get_expanded_categories
        active_categories = get_expanded_categories(CATEGORIES)
        print(f"✅ Using expanded categories")
    else:
        print("⚡ Using original categories (set ANTHROPIC_API_KEY for smarter matching)")
        active_categories = CATEGORIES
    
    for fetcher in fetchers:    
        try:
            jobs = fetcher.fetch()
            
            # Separate YC jobs
            for job in jobs:
                if job.get("source") == "YC":
                    yc_jobs.append(job)
                else:
                    all_jobs.append(job)
            
            print(f"✓ Fetched from {fetcher.__name__}: {len(jobs)} jobs")
        except Exception as e:
            print(f"✗ Failed {fetcher.__name__}: {e}")

    # Filter: must match a category AND be recent (non-YC jobs)
    filtered = [j for j in all_jobs if categorize(j) and is_recent(j)]
    deduped = dedupe(filtered)
    deduped.sort(key=sort_key, reverse=True)
    
    # Dedupe YC jobs separately
    yc_deduped = dedupe(yc_jobs)
    yc_deduped.sort(key=sort_key, reverse=True)

    print(f"\nTotal fetched: {len(all_jobs) + len(yc_jobs)}")
    print(f"Categorized: {len(filtered)}")
    print(f"After dedup: {len(deduped)}")
    print(f"YC jobs: {len(yc_deduped)}")
    
    content_md, total = build_sections(deduped, yc_deduped)
    
    update_readme(content_md)
    print(f"📊 Total jobs in README: {total}")

if __name__ == "__main__":
    main()

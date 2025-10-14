import random
import re
import requests
import click

def fetch_trending_repos(lang=None, limit=10):
    url = 'https://api.github.com/search/repositories'
    params = {
        'q': f'stars:>1000 created:>2025-01-01' + (f' language:{lang}' if lang else ''),
        'sort': 'stars',
        'order': 'desc',
        'per_page': limit
    }
    headers = {'Accept': 'application/vnd.github.v3+json'}
    # Optional: Add 'Authorization': 'token YOUR_TOKEN' for higher rate limits
    response = requests.get(url, params=params, headers=headers)
    if response.status_code != 200:
        raise Exception(f"GitHub API error: {response.status_code}")
    return response.json()['items']

def extract_keywords(description):
    if not description:
        return []
    words = re.findall(r'\b\w+\b', description.lower())
    common = {'a', 'an', 'the', 'for', 'to', 'with', 'in', 'on', 'and', 'of', 'is', 'by'}
    keywords = [w for w in words if w not in common and len(w) > 3]
    return list(set(keywords))  # Unique

def generate_idea(repos):
    if not repos:
        return "No trending repos found. Try again later."

    # Pick random elements
    repo1 = random.choice(repos)
    repo2 = random.choice(repos)
    kw1 = random.sample(extract_keywords(repo1['description'] or ''), min(3, len(extract_keywords(repo1['description'] or ''))))
    kw2 = random.sample(extract_keywords(repo2['description'] or ''), min(2, len(extract_keywords(repo2['description'] or ''))))
    lang = repo1.get('language', 'Python')

    templates = [
        f"Build a {', '.join(kw1)} tool inspired by {repo1['name']}, but for {', '.join(kw2)} using {lang}.",
        f"Create an open-source alternative to {repo2['name']} that integrates {', '.join(kw1)} for better {random.choice(kw2)}.",
        f"Develop a {lang} library combining {', '.join(kw1)} from {repo1['name']} with {', '.join(kw2)} for efficient {random.choice(kw1)}."
    ]
    return random.choice(templates)

@click.command()
@click.option('--num', default=3, help='Number of ideas to generate.')
@click.option('--lang', default=None, help='Filter by programming language.')
@click.option('--output', default=None, help='Output file to save ideas.')
def main(num, lang, output):
    try:
        repos = fetch_trending_repos(lang, limit=20)  # Fetch more for variety
        ideas = [generate_idea(repos) for _ in range(num)]

        output_text = '\n'.join([f"Idea {i+1}: {idea}" for i, idea in enumerate(ideas)])
        print(output_text)

        if output:
            with open(output, 'w') as f:
                f.write(output_text)
            print(f"Ideas saved to {output}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()

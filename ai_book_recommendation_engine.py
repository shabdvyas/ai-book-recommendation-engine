"""AI Book Recommendation Engine - genre, mood and length scoring."""

BOOKS = [
    {"title": "The Alchemist", "author": "Paulo Coelho", "genres": {"fiction", "philosophy"},
     "moods": {"inspired", "calm"}, "pages": 208, "rating": 4.2},
    {"title": "Atomic Habits", "author": "James Clear", "genres": {"self-help", "psychology"},
     "moods": {"motivated", "focused"}, "pages": 320, "rating": 4.8},
    {"title": "Harry Potter and the Philosopher's Stone", "author": "J.K. Rowling",
     "genres": {"fantasy", "fiction"}, "moods": {"happy", "adventurous"}, "pages": 309, "rating": 4.9},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "genres": {"fantasy", "adventure"},
     "moods": {"adventurous", "happy"}, "pages": 310, "rating": 4.7},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "genres": {"history", "science"},
     "moods": {"curious", "focused"}, "pages": 443, "rating": 4.6},
    {"title": "The Silent Patient", "author": "Alex Michaelides", "genres": {"thriller", "mystery"},
     "moods": {"tense", "curious"}, "pages": 336, "rating": 4.1},
    {"title": "Wings of Fire", "author": "A.P.J. Abdul Kalam", "genres": {"biography", "inspiration"},
     "moods": {"inspired", "motivated"}, "pages": 180, "rating": 4.7},
    {"title": "Ikigai", "author": "Hector Garcia", "genres": {"self-help", "philosophy"},
     "moods": {"calm", "inspired"}, "pages": 208, "rating": 4.3},
    {"title": "Dune", "author": "Frank Herbert", "genres": {"sci-fi", "adventure"},
     "moods": {"adventurous", "tense"}, "pages": 688, "rating": 4.8},
    {"title": "The Guide", "author": "R.K. Narayan", "genres": {"fiction", "classic"},
     "moods": {"calm", "curious"}, "pages": 220, "rating": 4.4},
    {"title": "Deep Work", "author": "Cal Newport", "genres": {"self-help", "productivity"},
     "moods": {"focused", "motivated"}, "pages": 304, "rating": 4.5},
    {"title": "And Then There Were None", "author": "Agatha Christie",
     "genres": {"mystery", "thriller"}, "moods": {"tense", "curious"}, "pages": 272, "rating": 4.6},
]


def score_book(book, favourite_genres, mood, max_pages):
    genre_hits = book["genres"] & favourite_genres
    score = len(genre_hits) * 30
    reasons = [f"matches genre '{g}'" for g in sorted(genre_hits)]
    if mood in book["moods"]:
        score += 25
        reasons.append(f"fits your '{mood}' mood")
    if book["pages"] <= max_pages:
        score += 10
        reasons.append(f"only {book['pages']} pages")
    else:
        score -= min(20, (book["pages"] - max_pages) // 25)
    score += round((book["rating"] - 4.0) * 10)
    return score, reasons


def recommend(favourite_genres, mood, max_pages=350, top_n=4, already_read=()):
    scored = []
    for book in BOOKS:
        if book["title"] in already_read:
            continue
        score, reasons = score_book(book, set(favourite_genres), mood, max_pages)
        scored.append({**book, "score": score, "reasons": reasons})
    return sorted(scored, key=lambda b: b["score"], reverse=True)[:top_n]


def reading_time_days(pages, pages_per_day=30):
    return -(-pages // pages_per_day)  # ceiling division


def main():
    print("AI Book Recommendation Engine")
    profiles = [
        ("Student who wants motivation", {"self-help", "biography"}, "motivated", 350),
        ("Weekend fantasy escape", {"fantasy", "adventure"}, "adventurous", 400),
        ("Calm evening read", {"philosophy", "fiction"}, "calm", 250),
    ]
    for label, genres, mood, max_pages in profiles:
        print(f"\n{label} (genres: {', '.join(sorted(genres))}, mood: {mood}, max {max_pages} pages)")
        for i, book in enumerate(recommend(genres, mood, max_pages), 1):
            days = reading_time_days(book["pages"])
            print(f"  {i}. {book['title']} by {book['author']} - score {book['score']}, "
                  f"rating {book['rating']}, ~{days} days at 30 pages/day")
            print(f"     Why: {'; '.join(book['reasons']) or 'highly rated all-rounder'}")


if __name__ == "__main__":
    main()

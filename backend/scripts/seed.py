"""Seed the database with categories and prompts from data/prompts.json.

Usage (from backend/):
    python -m scripts.seed
"""

import json
import sys
from pathlib import Path

# Resolve paths relative to this file so the script works from any CWD.
BACKEND_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BACKEND_DIR / "data" / "prompts.json"

# Ensure the app package is importable when running as a module.
sys.path.insert(0, str(BACKEND_DIR))

from app.database import SessionLocal, init_db  # noqa: E402
from app.models import Category, Prompt  # noqa: E402


def load_json() -> dict:
    if not DATA_FILE.exists():
        sys.exit(f"ERROR: data file not found at {DATA_FILE}")
    try:
        with DATA_FILE.open() as f:
            return json.load(f)
    except json.JSONDecodeError as exc:
        sys.exit(f"ERROR: malformed JSON in {DATA_FILE}: {exc}")


def seed() -> None:
    try:
        data = load_json()
        categories_data = data.get("categories", [])
    except (KeyError, TypeError):
        sys.exit("ERROR: prompts.json must have a top-level 'categories' array.")

    init_db()
    db = SessionLocal()
    try:
        new_categories = 0
        new_prompts = 0

        for cat_entry in categories_data:
            slug = cat_entry["slug"]
            name = cat_entry["name"]
            prompts_texts = cat_entry.get("prompts", [])

            # Upsert category by slug
            category = db.query(Category).filter_by(slug=slug).first()
            if category is None:
                category = Category(name=name, slug=slug)
                db.add(category)
                db.flush()  # get the id without committing
                new_categories += 1

            # Insert prompts that don't already exist for this category
            existing_texts = {
                row[0]
                for row in db.query(Prompt.text).filter_by(category_id=category.id).all()
            }
            for text in prompts_texts:
                if text not in existing_texts:
                    db.add(Prompt(text=text, category_id=category.id))
                    new_prompts += 1

        db.commit()

        total_cats = db.query(Category).count()
        total_prompts = db.query(Prompt).count()
        print(
            f"Categories: {total_cats} ({new_categories} new), "
            f"Prompts: {total_prompts} ({new_prompts} new)"
        )
    except Exception as exc:
        db.rollback()
        sys.exit(f"ERROR: seed failed — {exc}")
    finally:
        db.close()


if __name__ == "__main__":
    seed()

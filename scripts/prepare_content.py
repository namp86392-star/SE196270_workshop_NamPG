"""Add Hugo navigation metadata without rewriting report prose.

The repository's original Markdown is the source of truth. This one-time
migration is idempotent so it can be rerun after adding more report pages.
"""

from pathlib import Path
import json
import re


ROOT = Path(__file__).resolve().parents[1] / "content"
SECTIONS = [
    ("1-Worklog", "Worklog", "Nhật ký thực tập"),
    ("2-Proposal", "Proposal", "Đề xuất"),
    ("3-BlogsPosted", "Blogs Posted", "Bài viết"),
    ("4-EventParticipated", "Events Participated", "Sự kiện tham gia"),
    ("5-Workshop", "Workshop", "Workshop"),
    ("6-Self-evaluation", "Self-Assessment", "Tự đánh giá"),
    ("7-Feedback", "Sharing and Feedback", "Chia sẻ và phản hồi"),
]


def add_frontmatter(path: Path, title: str, weight: int, number: str) -> None:
    body = path.read_text(encoding="utf-8") if path.exists() else ""
    if body.lstrip().startswith("+++"):
        return
    metadata = (
        "+++\n"
        f"title = {json.dumps(title, ensure_ascii=False)}\n"
        f"weight = {weight}\n"
        f"pre = {json.dumps(f'<b>{number} </b>')}\n"
        "+++\n"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(metadata + ("\n" + body.lstrip("\ufeff\n") if body.strip() else ""), encoding="utf-8")


for section_number, (folder, english, vietnamese) in enumerate(SECTIONS, 1):
    section = ROOT / folder
    for lang, title in (("en", english), ("vi", vietnamese)):
        section_index = section / ("_index.md" if lang == "en" else "_index.vi.md")
        if not section_index.exists() and folder in {"1-Worklog", "4-EventParticipated"}:
            intro = (
                "The entries below contain the available internship records.\n\n"
                if lang == "en" else
                "Các mục dưới đây là những nội dung thực tập hiện có.\n\n"
            )
            section_index.write_text(intro + "{{< children >}}\n", encoding="utf-8")
        add_frontmatter(section_index, title, section_number, f"{section_number}.")

    for child in sorted(section.iterdir()):
        if not child.is_dir():
            continue
        if folder == "1-Worklog":
            match = re.search(r"Week(\d+)$", child.name)
            if not match:
                continue
            item_number = int(match.group(1))
            titles = (f"Week {item_number} Worklog", f"Tuần {item_number}")
        elif folder == "4-EventParticipated":
            match = re.search(r"even(\d+)$", child.name)
            if not match:
                continue
            item_number = int(match.group(1))
            titles = (("Cloud Mastery" if item_number == 3 else f"Event {item_number}"),
                      ("Cloud Mastery" if item_number == 3 else f"Sự kiện {item_number}"))
        else:
            continue
        for lang, title in (("en", titles[0]), ("vi", titles[1])):
            page = child / ("index.md" if lang == "en" else "index.vi.md")
            if page.exists():
                add_frontmatter(page, title, item_number, f"{section_number}.{item_number}.")


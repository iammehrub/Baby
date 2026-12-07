import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
cfg = json.loads((ROOT / "config/production.json").read_text(encoding="utf-8"))
topics = [
    ("The Little Train Learns ABC", "phonics", "A friendly train visits letter stations and practises simple letter sounds."),
    ("Count the Friendly Jungle Animals", "numbers", "A gentle counting adventure introduces numbers one to ten."),
    ("Colors Around Us", "colors", "A curious character discovers colors through fruit, toys and nature."),
    ("The Sharing Song", "kindness", "Friends learn to take turns and share toys.")
]
plan = {
    "week_of": date.today().isoformat(),
    "channel": cfg["channel_name"],
    "language": cfg["language"],
    "videos": [
        {
            "episode": i,
            "title": title,
            "pillar": pillar,
            "premise": premise,
            "target_duration_seconds": 210,
            "status": "brief_only",
            "scene_beats": [
                "0:00–0:15: visual hook",
                "0:15–1:00: introduce the learning idea",
                "1:00–2:00: repeat with clear visual examples",
                "2:00–3:00: song/story participation",
                "3:00–3:30: recap and friendly ending"
            ]
        } for i, (title, pillar, premise) in enumerate(topics, 1)
    ],
    "notice": "Planning scaffold only. No AI video generation or YouTube upload occurs in this step."
}
out = ROOT / "output"
out.mkdir(exist_ok=True)
path = out / "weekly_plan.json"
path.write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Created {path}")

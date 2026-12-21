#!/usr/bin/env python3
"""One-off: collect older saved Reels beyond the latest-100 window.

Reads a wider window of the saved list, skipping items whose metadata cannot
be extracted (deleted or unavailable media), downloads Reels not already in
seen_pks.json into a new run directory and updates the seen state.
Read-only against the account; same delays as the upstream collector.
"""
from __future__ import annotations

import json
import time
from datetime import datetime
from pathlib import Path

from instagrapi import Client
from instagrapi.extractors import extract_media_v1

ROOT = Path("/mnt/d/MIRA_HUB/03_WORK_PROJECTS/instagram-saved-reels/reel-research")
SESSION = ROOT / "ig_session.json"
AMOUNT = 20
MAX_NEW = 20


def fetch_saved(client: Client, amount: int) -> tuple[list, int]:
    """Walk the saved-posts feed, skipping items that fail to extract."""
    items, skipped, next_max_id = [], 0, ""
    while len(items) < amount:
        params = {"include_igtv_preview": "false"}
        if next_max_id:
            params["max_id"] = next_max_id
        result = client.private_request("feed/saved/posts/", params=params)
        batch = result.get("items") or []
        for raw in batch:
            try:
                items.append(extract_media_v1(raw.get("media", raw)))
            except Exception:
                skipped += 1
                continue
        next_max_id = result.get("next_max_id", "") or result.get("max_id", "")
        if not batch or not next_max_id:
            break
    if skipped:
        print(f"skipped_unavailable={skipped}", flush=True)
    return items[:amount]


def main() -> int:
    client = Client()
    client.delay_range = [2, 5]
    client.load_settings(str(SESSION))
    client.account_info()

    seen_path = ROOT / "seen_pks.json"
    seen = set(json.loads(seen_path.read_text(encoding="utf-8"))) if seen_path.is_file() else set()

    items = fetch_saved(client, AMOUNT)
    reels = [i for i in items if i.media_type == 2 and i.product_type == "clips"]
    fresh = [i for i in reels if str(i.pk) not in seen][:MAX_NEW]
    print(f"window={len(items)} reels={len(reels)} new={len(fresh)}", flush=True)
    if not fresh:
        print("NO_NEW_REELS", flush=True)
        return 0

    run_dir = ROOT / "runs" / (datetime.now().strftime("%Y%m%d_%H%M%S") + "_older")
    videos = run_dir / "videos"
    videos.mkdir(parents=True, exist_ok=False)
    manifest_path = run_dir / "collection_manifest.json"
    manifest: list[dict] = []

    for position, item in enumerate(fresh, 1):
        if not item.video_url:
            print(f"WARN skip pk={item.pk}: no video_url", flush=True)
            continue
        try:
            destination = videos / f"{position:02d}_{item.pk}.mp4"
            path = Path(client.video_download(item.pk, folder=videos))
            if path != destination:
                path.replace(destination)
            if not (destination.is_file() and destination.stat().st_size > 100_000):
                print(f"WARN unverified pk={item.pk}", flush=True)
                continue
        except Exception as exc:
            print(f"WARN download failed pk={item.pk} {type(exc).__name__}", flush=True)
            continue
        manifest.append({
            "collection_position": position,
            "pk": str(item.pk),
            "code": item.code,
            "taken_at": item.taken_at.isoformat() if item.taken_at else None,
            "caption": item.caption_text or "",
            "permalink": f"https://instagram.com/reel/{item.code}" if item.code else "",
            "video_path": str(destination),
            "download_status": "downloaded_verified",
            "bytes": destination.stat().st_size,
        })
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{position:02d}/{len(fresh)} downloaded_verified {item.code}", flush=True)
        time.sleep(1.2)

    if not manifest:
        print("NO_NEW_REELS (all fresh items unavailable)", flush=True)
        return 0
    seen.update(row["pk"] for row in manifest)
    seen_path.write_text(json.dumps(sorted(seen)), encoding="utf-8")
    print(f"COMPLETE manifest={manifest_path} new={len(manifest)} total_seen={len(seen)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""公開用データの参照の検査（標準ライブラリだけ）。

本文のパス（`content/text/` の中だけを指せる）と、指標の ID の重なり・参照を確かめる。
失敗の行は `<ファイル>: <欄のパス>: スキーマ` の形で、見つけた値は出さない。
"""
import datetime
import json
from pathlib import Path

# 本文のパスを持つ欄: (ファイル, 欄の名前) [assumed]
TEXT_FIELDS = (("overview", "concept_text"), ("architecture", "summary_text"))


def _text_path_ok(value, content_dir):
    if not isinstance(value, str) or not value:
        return False
    if value.startswith("/") or ":" in value or "\\" in value:
        return False
    parts = value.split("/")
    if ".." in parts or "" in parts or parts[0] != "text":
        return False
    # 記号リンクの `text` と、記号リンクのファイルは読まない（外のファイルを開かない）
    if (Path(content_dir) / "text").is_symlink() or (Path(content_dir) / value).is_symlink():
        return False
    base = (Path(content_dir) / "text").resolve()
    try:
        target = (Path(content_dir) / value).resolve()
        target.relative_to(base)
        if not target.is_file():
            return False
        target.read_text(encoding="utf-8")
    except (OSError, ValueError):
        return False
    return True


def check_text_paths(content_dir, loaded):
    """loaded: {セクション名: 読んだ JSON}。断る行の一覧を返す。"""
    lines = []
    for section, field in TEXT_FIELDS:
        data = loaded.get(section)
        if not isinstance(data, dict):
            continue
        if not _text_path_ok(data.get(field), content_dir):
            lines.append(f"{Path(content_dir) / (section + '.json')}: $.{field}: スキーマ")
    return lines


def check_metric_ids(content_dir, overview, metrics):
    """metrics の id の重なり、metric_highlights の重なりと未知の ID を断る行を返す。"""
    # 型の誤りは check_dirs がすでに行を出している。ここでは何もせずに返す
    if not isinstance(overview, dict) or not isinstance(metrics, dict):
        return []
    metric_list = metrics.get("metrics")
    highlights = overview.get("metric_highlights")
    if not isinstance(metric_list, list) or not isinstance(highlights, list):
        return []
    lines = []
    ids = []
    for i, m in enumerate(metric_list):
        mid = m.get("id") if isinstance(m, dict) else None
        if mid in ids:
            lines.append(f"{Path(content_dir) / 'metrics.json'}: $.metrics[{i}].id: スキーマ")
        ids.append(mid)
    seen = []
    for j, h in enumerate(highlights):
        if not isinstance(h, str) or h in seen or h not in ids:
            lines.append(f"{Path(content_dir) / 'overview.json'}: $.metric_highlights[{j}]: スキーマ")
        seen.append(h)
    # 状況の指標（status.metrics）も同じ決まり。ページの中で tile が重ならないよう、抜粋とも重ねない
    status = overview.get("status")
    status_ids = status.get("metrics") if isinstance(status, dict) else None
    if isinstance(status_ids, list):
        seen_status = []
        for j, h in enumerate(status_ids):
            if not isinstance(h, str) or h in seen_status or h in seen or h not in ids:
                lines.append(f"{Path(content_dir) / 'overview.json'}: $.status.metrics[{j}]: スキーマ")
            seen_status.append(h)
    return lines


def check_development(content_dir, development):
    """development.json の型で書けない決まりを断る行を返す: プロジェクトの名前の重なり・`project` の参照・
    `resolution` の有無（課題だけが持つ）・日付が暦にあること。型の誤りは check_dirs が出しているので黙る。"""
    if not isinstance(development, dict):
        return []
    path = Path(content_dir) / "development.json"
    projects = development.get("projects")
    if not isinstance(projects, list):
        return []
    lines = []
    names = []
    for i, p in enumerate(projects):
        name = p.get("name") if isinstance(p, dict) else None
        if name in names:
            lines.append(f"{path}: $.projects[{i}].name: スキーマ")
        names.append(name)
        # 完了したプロジェクトの進捗は 100（型の誤りはスキーマの行が出す）
        progress = p.get("progress") if isinstance(p, dict) else None
        if (isinstance(p, dict) and p.get("status") == "done" and isinstance(progress, int)
                and not isinstance(progress, bool) and progress != 100):
            lines.append(f"{path}: $.projects[{i}].progress: スキーマ")
    for section in ("history", "next"):
        items = development.get(section)
        if not isinstance(items, list):
            continue
        for i, item in enumerate(items):
            if not isinstance(item, dict):
                continue
            if item.get("project") not in names:
                lines.append(f"{path}: $.{section}[{i}].project: スキーマ")
            if section != "history":
                continue
            # `resolution` は課題と解決・人の判断だけが持つ。完了・新機能は題だけ [assumed]
            if "resolution" in item and item.get("kind") in ("done", "feature"):
                lines.append(f"{path}: $.history[{i}].resolution: スキーマ")
            if "resolution" not in item and item.get("kind") in ("issue", "intervention"):
                lines.append(f"{path}: $.history[{i}]: スキーマ")
            date = item.get("date")
            if isinstance(date, str):
                try:
                    datetime.date.fromisoformat(date)
                except ValueError:
                    lines.append(f"{path}: $.history[{i}].date: スキーマ")
    return lines


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

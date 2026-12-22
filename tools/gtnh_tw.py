#!/usr/bin/env python3
"""GTNH 繁體中文（台灣）語言包統一工具鏈（純 Python 標準函式庫）。

子指令：
  normalize   套用或檢查 tools/rules/terms.json 台灣用語正規化規則
  verify      執行結構、XML、Markdown、用語冪等、Git 差異與隱私洩漏檢查
  diff-game   唯讀比對本機遊戲實例的模組缺鍵、任務書／GregTech 差異與 jar 補丁狀態
  sync-game   安全同步語言檔到本機遊戲實例（預設 dry-run，--apply 會先備份並保留執行時 GT key）
  package     驗證通過後打包乾淨 Release ZIP、SHA256SUMS.txt 與驗證報告

本機私有設定（可選）：
  自動讀取 ../local/env.json（不會被提交至公開倉庫），也可用環境變數 GTNH_GAME_DIR 或參數覆寫。
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile


REPO_ROOT = Path(__file__).resolve().parents[1]
RULES_PATH = Path(__file__).resolve().parent / "rules" / "terms.json"
ALLOWED_TOKENS_PATH = Path(__file__).resolve().parent / "rules" / "allowed_token_changes.json"
DEFAULT_ENV_PATH = REPO_ROOT.parent / "local" / "env.json"

# 受保護的格式記號（用於 --base 差異檢查）
PLACEHOLDER_RE = re.compile(
    r"%material|%%|%(?:\d+\$)?[-#+ 0,(]*\d*(?:\.\d+)?[a-zA-Z]"
)
FORMAT_CODE_RE = re.compile(r"§.")
TAG_RE = re.compile(r"\[[^\]\r\n]+\]|<[^>\r\n]+>")
URL_RE = re.compile(r"https?://[^\s\[<>]+")
ESCAPED_NL_RE = re.compile(r"\\n|\\r")
# 標籤內的中文是顯示文字（例如 [url=xxx 顯示文字]、<參數名>），改字不影響功能，比對時忽略
CJK_RE = re.compile(r"[\u2e80-\u9fff\uff00-\uffef]+")

# 通用隱私模式（掃描非 .lang 的倉庫文件與腳本，避免本機路徑、私人信箱與 IP 外洩）
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
LOCAL_PATH_RE = re.compile(r"(?:/Users/[A-Za-z0-9._-]+/|[A-Za-z]:\\Users\\[A-Za-z0-9._-]+\\)")

SAFE_EMAIL_DOMAINS = ("users.noreply.github.com", "example.com", "example.org")
SAFE_IPV4_PREFIXES = ("127.", "0.", "192.168.", "10.")
SAFE_IPV4_EXACT = {"255.255.255.255"}


def load_local_env() -> dict[str, str]:
    """載入 ../local/env.json（若存在），並把相對路徑解析成絕對路徑。"""
    if not DEFAULT_ENV_PATH.is_file():
        return {}
    raw = json.loads(DEFAULT_ENV_PATH.read_text(encoding="utf-8"))
    base = DEFAULT_ENV_PATH.parent
    resolved: dict[str, str] = {}
    for k, v in raw.items():
        if not isinstance(v, str):
            continue
        if k in {"game_dir", "backup_dir", "release_dir", "privacy_patterns_file"}:
            p = Path(v).expanduser()
            resolved[k] = str(p if p.is_absolute() else (base / p).resolve())
        else:
            resolved[k] = v
    return resolved


def resolve_game_dir(arg_game: Path | None, local_env: dict[str, str]) -> Path:
    if arg_game is not None:
        return arg_game.expanduser().resolve()
    env_var = os.environ.get("GTNH_GAME_DIR")
    if env_var:
        return Path(env_var).expanduser().resolve()
    if "game_dir" in local_env:
        return Path(local_env["game_dir"]).expanduser().resolve()
    raise SystemExit("錯誤：未指定遊戲實例路徑。請傳入 --game、設定 GTNH_GAME_DIR 或建立 ../local/env.json。")


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(root), *args])


def iter_lang_files(root: Path) -> list[Path]:
    files: list[Path] = []
    gt_lang = root / "GregTech_zh_TW.lang"
    if gt_lang.is_file():
        files.append(gt_lang)
    config_dir = root / "config"
    if config_dir.is_dir():
        files.extend(sorted(config_dir.rglob("*.lang")))
    return files


def normalize_key(raw_key: str, is_gt: bool) -> str:
    k = raw_key.strip().lstrip("\ufeff")
    if is_gt and k.startswith("S:"):
        k = k[2:].strip('"')
    return k


def parse_entries(text: str, is_gt: bool = False) -> list[tuple[str, str]]:
    result: list[tuple[str, str]] = []
    for line in text.splitlines():
        stripped = line.lstrip("\ufeff").lstrip()
        if "=" not in line or stripped.startswith("#"):
            continue
        raw_k, v = line.split("=", 1)
        if is_gt and not raw_k.strip().startswith("S:"):
            continue
        result.append((normalize_key(raw_k, is_gt), v))
    return result


def protected_tokens(value: str) -> dict[str, list[str]]:
    tags = [CJK_RE.sub("", tag) for tag in TAG_RE.findall(value)]
    return {
        "placeholders": PLACEHOLDER_RE.findall(value),
        "format_codes": FORMAT_CODE_RE.findall(value),
        "tags": [tag for tag in tags if tag not in ("[]", "<>")],
        "urls": URL_RE.findall(value),
        "escaped_newlines": ESCAPED_NL_RE.findall(value),
    }


def load_allowed_token_changes(path: Path = ALLOWED_TOKENS_PATH) -> set[tuple[str, str]]:
    """讀取刻意修正格式記號的清單（譯文原本就和英文原文不符，或新版原文改了參數）。"""
    if not path.is_file():
        return set()
    data = json.loads(path.read_text(encoding="utf-8"))
    return {(rel, key) for rel, keys in data["files"].items() for key in keys}


def load_rules(path: Path = RULES_PATH) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    for section in ("global_regex", "quest_regex"):
        for item in data.get(section, []):
            item["_compiled"] = re.compile(item["pattern"])
    return data


def _is_exempt(rule: dict, rel_path: str, key: str) -> bool:
    if key in rule.get("exempt_keys", ()):
        return True
    if rel_path in rule.get("exempt_files", ()):
        return True
    return False


def apply_rules_to_value(
    value: str,
    rel_path: str,
    key: str,
    rules: dict,
    is_gt: bool,
    is_quest: bool,
    stat: collections.Counter,
) -> str:
    nv = value
    for rule in rules.get("global_literal", ()):
        if _is_exempt(rule, rel_path, key):
            continue
        src, dst = rule["from"], rule["to"]
        if src in nv:
            stat[f"lit:{src}->{dst}"] += nv.count(src)
            nv = nv.replace(src, dst)

    for rule in rules.get("global_regex", ()):
        if _is_exempt(rule, rel_path, key):
            continue
        nv2, n = rule["_compiled"].subn(rule["to"], nv)
        if n:
            stat[f"re:{rule['pattern']}->{rule['to']}"] += n
            nv = nv2

    if is_gt:
        for rule in rules.get("gregtech_only_literal", ()):
            if _is_exempt(rule, rel_path, key):
                continue
            src, dst = rule["from"], rule["to"]
            if src in nv:
                stat[f"gt:{src}->{dst}"] += nv.count(src)
                nv = nv.replace(src, dst)

    if is_quest:
        for rule in rules.get("quest_regex", ()):
            if _is_exempt(rule, rel_path, key):
                continue
            nv2, n = rule["_compiled"].subn(rule["to"], nv)
            if n:
                stat[f"quest:{rule['pattern']}->{rule['to']}"] += n
                nv = nv2

    return nv


def run_normalize_on_files(
    root: Path,
    files: list[Path],
    rules: dict,
    write: bool = False,
) -> tuple[dict[str, list[dict]], collections.Counter]:
    quest_set = set(rules.get("quest_files", ()))
    diffs: dict[str, list[dict]] = {}
    stat: collections.Counter = collections.Counter()

    for path in files:
        rel = path.relative_to(root).as_posix()
        is_gt = path.name == "GregTech_zh_TW.lang"
        is_quest = rel in quest_set
        raw = path.read_bytes().decode("utf-8")
        lines = raw.split("\n")
        file_diffs: list[dict] = []

        for idx, line in enumerate(lines):
            if "=" not in line or line.lstrip().startswith("#"):
                continue
            ending = "\r" if line.endswith("\r") else ""
            body = line[:-1] if ending else line
            raw_k, value = body.split("=", 1)
            if is_gt and not raw_k.strip().startswith("S:"):
                continue
            key = normalize_key(raw_k, is_gt)
            new_val = apply_rules_to_value(value, rel, key, rules, is_gt, is_quest, stat)
            if new_val != value:
                lines[idx] = f"{raw_k}={new_val}{ending}"
                file_diffs.append({
                    "line": idx + 1,
                    "key": key,
                    "before": value,
                    "after": new_val,
                })

        if file_diffs:
            diffs[rel] = file_diffs
            if write:
                path.write_bytes("\n".join(lines).encode("utf-8"))

    return diffs, stat


def cmd_normalize(args: argparse.Namespace) -> int:
    rules = load_rules()
    if args.files:
        files = [Path(f).resolve() for f in args.files]
    else:
        files = iter_lang_files(REPO_ROOT)

    write = not (args.check or args.dry_run)
    diffs, stat = run_normalize_on_files(REPO_ROOT, files, rules, write=write)

    total_changes = sum(len(v) for v in diffs.values())
    mode = "CHECK" if args.check else ("DRY-RUN" if args.dry_run else "APPLIED")
    print(f"[normalize:{mode}] 掃描 {len(files)} 檔，變動 {len(diffs)} 檔 / {total_changes} 條。")
    for rule_name, count in stat.most_common():
        print(f"  {count:5d}  {rule_name}")

    if diffs and (args.check or args.dry_run or args.verbose):
        shown = 0
        for rel, items in diffs.items():
            for item in items:
                if shown >= args.limit:
                    break
                print(f"  DIFF {rel}:{item['line']} ({item['key']})")
                print(f"    - {item['before'][:140]}")
                print(f"    + {item['after'][:140]}")
                shown += 1
            if shown >= args.limit:
                break
        if total_changes > shown:
            print(f"  ... 其餘 {total_changes - shown} 條省略（可用 --limit 調整）")

    if args.check and total_changes > 0:
        return 1
    return 0


def load_privacy_patterns(path: Path | None) -> list[str]:
    if not path or not path.is_file():
        return []
    patterns: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            patterns.append(s)
    return patterns


def check_privacy(root: Path, custom_patterns: list[str]) -> list[str]:
    errors: list[str] = []
    # 掃描倉庫內所有非二進位檔（語言檔僅套用 custom_patterns，避免遊戲內虛構字串誤報）
    try:
        tracked = [root / p for p in git(root, "ls-files").decode("utf-8").splitlines()]
    except subprocess.CalledProcessError:
        tracked = [p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts]

    # 也把未追蹤但將要提交的新檔納入（排除 .git/ 與 __pycache__/）
    candidate_set = {p for p in tracked if p.is_file()}
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if any(part in {".git", "__pycache__"} for part in p.parts):
            continue
        if p.name == ".DS_Store":
            continue
        candidate_set.add(p)

    lower_custom = [(pat, pat.lower()) for pat in custom_patterns]
    self_path = Path(__file__).resolve()

    for path in sorted(candidate_set):
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        # 1. 本機自訂敏感詞（全檔掃描）
        if lower_custom:
            text_lower = text.lower()
            for orig, low in lower_custom:
                if low in text_lower:
                    errors.append(f"privacy:{rel}: 命中本機敏感詞規則（已遮蔽）")
                    break

        # 2. 通用隱私模式（掃描非 .lang 檔與非工具自身正則定義行）
        if path.suffix == ".lang" or path.resolve() == self_path:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for match in EMAIL_RE.findall(line):
                domain = match.split("@", 1)[1].lower()
                if not any(domain == d or domain.endswith("." + d) for d in SAFE_EMAIL_DOMAINS):
                    errors.append(f"privacy:{rel}:{lineno}: 偵測到疑似私人電子郵件 {match}")
            for match in LOCAL_PATH_RE.findall(line):
                errors.append(f"privacy:{rel}:{lineno}: 偵測到本機絕對路徑 {match}")
            for ip in IPV4_RE.findall(line):
                parts = [int(x) for x in ip.split(".")]
                if any(p > 255 for p in parts):
                    continue
                if ip in SAFE_IPV4_EXACT or ip.startswith(SAFE_IPV4_PREFIXES):
                    continue
                # 排除像 GregTech 5.09.51.482 或軟體四段版本號（首段 < 10 且像版號）
                if parts[0] < 10:
                    continue
                errors.append(f"privacy:{rel}:{lineno}: 偵測到疑似公開 IP 位址 {ip}")

    return errors


def check_gregtech_braces(gt_path: Path) -> list[str]:
    if not gt_path.is_file():
        return ["missing GregTech_zh_TW.lang"]
    text = gt_path.read_text(encoding="utf-8")
    errors: list[str] = []
    if "languagefile {" not in text:
        errors.append("GregTech_zh_TW.lang: 缺少 'languagefile {' 區塊起點")
    stripped = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    if not stripped or stripped[-1] != "}":
        errors.append("GregTech_zh_TW.lang: 檔尾缺少關閉大括號 '}'")
    return errors


def _md_heading_slug(text: str) -> str:
    text = re.sub(r"[*`]|<[^>]*>", "", text).strip().lower()
    text = re.sub(r"[()（）]", "", text)
    return re.sub(r"[\s\-_]+", "-", text)


def check_markdown(root: Path) -> tuple[int, int, list[str]]:
    """檢查 GT5U 機器提示（tooltip/*.md）與 GuideNH 指南（guidenh/_zh_tw/**/*.md）。

    提示檔的指令寫成 {名稱:參數}，大括號不成對或冒號變成全形時，遊戲會顯示紅字錯誤；
    指南檔則確認頁首、程式碼區塊與站內標題連結沒有斷掉。
    """
    errors: list[str] = []
    config = root / "config"
    tooltips = sorted(config.rglob("lang/zh_TW/tooltip/**/*.md"))
    guides = sorted(config.rglob("guidenh/_zh_tw/**/*.md"))
    headings: dict[Path, set[str]] = {}
    texts: dict[Path, str] = {}
    for path in [*tooltips, *guides]:
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{rel}: UTF-8 解碼失敗: {exc}")
            continue
        if "\ufffd" in text:
            errors.append(f"{rel}: 含有亂碼字元 U+FFFD")
        texts[path] = text

    for path in tooltips:
        rel = path.relative_to(root).as_posix()
        for no, line in enumerate(texts.get(path, "").splitlines(), 1):
            plain = re.sub(r"\\.", "", line)
            if plain.count("{") != plain.count("}"):
                errors.append(f"{rel}:{no}: 大括號不成對")
            for name in re.findall(r"\{([^:{}]*)", plain):
                if not re.fullmatch(r"[A-Za-z0-9_/#-]+", name):
                    errors.append(f"{rel}:{no}: 指令名稱不正確「{name[:20]}」（檢查是否用了全形冒號）")

    for path in guides:
        text = texts.get(path, "")
        rel = path.relative_to(root).as_posix()
        if text.startswith("---\n") and "\n---" not in text[4:]:
            errors.append(f"{rel}: 頁首（front matter）沒有結尾")
        if len(re.findall(r"^\s*```", text, re.M)) % 2:
            errors.append(f"{rel}: 程式碼區塊沒有結尾")
        headings[path.resolve()] = {
            _md_heading_slug(h) for h in re.findall(r"^#+ +(.+)$", text, re.M)
        }
    for path in guides:
        rel = path.relative_to(root).as_posix()
        for target in re.findall(r"\]\(([^)\s]+)\)", texts.get(path, "")):
            link, _, anchor = target.partition("#")
            if "://" in target or ":" in link or link.startswith("/") or not anchor:
                continue
            page = (path.parent / link).resolve() if link else path.resolve()
            if page in headings and _md_heading_slug(anchor) not in headings[page]:
                errors.append(f"{rel}: 連結的標題不存在「{target}」")
    return len(tooltips), len(guides), errors


def run_verify(
    base: str | None = None,
    allow_key_changes: bool = False,
    privacy_file: Path | None = None,
) -> tuple[dict, int]:
    errors: list[str] = []
    files = iter_lang_files(REPO_ROOT)

    # 1. 語言檔 UTF-8 與基本統計
    total_entries = 0
    total_dups = 0
    total_empty = 0
    for path in files:
        is_gt = path.name == "GregTech_zh_TW.lang"
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{path.relative_to(REPO_ROOT)}: UTF-8 解碼失敗: {exc}")
            continue
        ent = parse_entries(text, is_gt=is_gt)
        counts = collections.Counter(k for k, _ in ent)
        total_entries += len(ent)
        total_dups += sum(n - 1 for n in counts.values())
        total_empty += sum(1 for _, v in ent if not v.strip())

    errors.extend(check_gregtech_braces(REPO_ROOT / "GregTech_zh_TW.lang"))

    # 2. XML 語法檢查
    xml_files = sorted((REPO_ROOT / "config").rglob("*.xml")) if (REPO_ROOT / "config").is_dir() else []
    for xp in xml_files:
        try:
            ET.parse(xp)
        except ET.ParseError as exc:
            errors.append(f"{xp.relative_to(REPO_ROOT)}: XML 語法錯誤: {exc}")

    # 2b. Markdown 機器提示與指南
    tooltip_files, guide_files, md_errors = check_markdown(REPO_ROOT)
    errors.extend(md_errors)

    # 3. 用語規則冪等檢查
    rules = load_rules()
    norm_diffs, norm_stat = run_normalize_on_files(REPO_ROOT, files, rules, write=False)
    norm_total = sum(len(v) for v in norm_diffs.values())
    if norm_total > 0:
        for rel, items in norm_diffs.items():
            for item in items[:5]:
                errors.append(
                    f"normalize:{rel}:{item['line']} ({item['key']}): 未符合用語規則"
                )
        if norm_total > 5 * len(norm_diffs):
            errors.append(f"normalize: 另有更多未符合規則項目（合計 {norm_total} 條）")

    # 4. 選配：與指定 Git 基準的結構回歸檢查
    changed_values: dict[str, int] = {}
    base_rev = None
    allowed_tokens = load_allowed_token_changes()
    allowed_used = 0
    if base:
        base_rev = git(REPO_ROOT, "rev-parse", base).decode("utf-8").strip()
        for path in files:
            rel = path.relative_to(REPO_ROOT).as_posix()
            is_gt = path.name == "GregTech_zh_TW.lang"
            try:
                before = git(REPO_ROOT, "show", f"{base}:{rel}").decode("utf-8")
            except subprocess.CalledProcessError:
                # 新增檔案
                continue
            now = path.read_text(encoding="utf-8")
            if before == now:
                continue
            old_ent = parse_entries(before, is_gt=is_gt)
            new_ent = parse_entries(now, is_gt=is_gt)
            old_map = dict(old_ent)
            new_map = dict(new_ent)
            if not allow_key_changes:
                if len(before.splitlines()) != len(now.splitlines()):
                    errors.append(f"diff:{rel}: 行數變動（若刻意新增／刪除 key，請加 --allow-key-changes）")
                if [k for k, _ in old_ent] != [k for k, _ in new_ent]:
                    errors.append(f"diff:{rel}: key 或順序變動")
            count = 0
            for key, new_val in new_map.items():
                if key not in old_map:
                    continue
                old_val = old_map[key]
                if old_val == new_val:
                    continue
                count += 1
                if not new_val.strip():
                    errors.append(f"diff:{rel}: {key}: 變成空值")
                if protected_tokens(old_val) != protected_tokens(new_val):
                    if (rel, key) in allowed_tokens:
                        allowed_used += 1
                    else:
                        errors.append(
                            f"diff:{rel}: {key}: 受保護格式記號變動"
                            "（確認和英文原文一致後，可加入 tools/rules/allowed_token_changes.json）"
                        )
            if count:
                changed_values[rel] = count

    # 5. 隱私洩漏檢查
    custom_patterns = load_privacy_patterns(privacy_file)
    errors.extend(check_privacy(REPO_ROOT, custom_patterns))

    report = {
        "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
        "head": git(REPO_ROOT, "rev-parse", "HEAD").decode("utf-8").strip(),
        "base": base_rev,
        "language_files": len(files),
        "xml_files": len(xml_files),
        "markdown_tooltips": tooltip_files,
        "markdown_guides": guide_files,
        "entries": total_entries,
        "existing_duplicate_keys": total_dups,
        "existing_empty_values": total_empty,
        "normalization_idempotent": norm_total == 0,
        "normalization_pending_changes": norm_total,
        "privacy_custom_rules_loaded": len(custom_patterns),
        "changed_values": changed_values,
        "allowed_token_changes_used": allowed_used,
        "total_changed_values": sum(changed_values.values()),
        "errors": errors,
        "ok": len(errors) == 0,
    }
    return report, (0 if not errors else 1)


def cmd_verify(args: argparse.Namespace) -> int:
    local_env = load_local_env()
    privacy_file = args.privacy_file
    if privacy_file is None and "privacy_patterns_file" in local_env:
        privacy_file = Path(local_env["privacy_patterns_file"])

    report, code = run_verify(
        base=args.base,
        allow_key_changes=args.allow_key_changes,
        privacy_file=privacy_file,
    )
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return code


def inspect_patch_status(mods_dir: Path) -> list[dict]:
    """唯讀檢查已知需要補丁的模組 jar 在此遊戲實例的版本與狀態。"""
    results: list[dict] = []
    jars = sorted(mods_dir.rglob("*.jar")) if mods_dir.is_dir() else []

    # Extra Utilities: 檢查 ItemNodeUpgrade.class 是否仍含英文常數
    eu_jars = [j for j in jars if j.name.lower().startswith("extrautilities-")]
    for jar in eu_jars:
        cls = "com/rwtema/extrautils/item/ItemNodeUpgrade.class"
        status = "unknown"
        with zipfile.ZipFile(jar) as zf:
            if cls in zf.namelist():
                data = zf.read(cls)
                has_en = b"Right click to select items to filter" in data
                has_zh = "右鍵點擊以選擇要過濾的物品".encode("utf-8") in data
                if has_zh and not has_en:
                    status = "already_patched"
                elif has_en:
                    status = "needs_patch_compatible"
                else:
                    status = "class_changed_check_manually"
        results.append({"mod": "ExtraUtilities", "jar": jar.name, "status": status})

    # IronChest: 檢查內建 zh_TW.lang 是否仍把 STEEL 寫成 銀箱
    ic_jars = [j for j in jars if re.match(r"^ironchest-[0-9]", j.name, re.I)]
    for jar in ic_jars:
        lang = "assets/ironchest/lang/zh_TW.lang"
        status = "unknown"
        with zipfile.ZipFile(jar) as zf:
            if lang in zf.namelist():
                text = zf.read(lang).decode("utf-8", "replace")
                if "tile.ironchest:STEEL.name=銀箱" in text:
                    status = "needs_patch_compatible"
                elif "tile.ironchest:STEEL.name=鋼箱" in text:
                    status = "already_fixed_or_patched"
                else:
                    status = "lang_changed_check_manually"
        results.append({"mod": "IronChest", "jar": jar.name, "status": status})

    # CoreMod / YAMCore / GregTech 版本偵測（供升級紀錄與伺服器端參考）
    for mod_label, pattern in (
        ("GTNHCoreMod", r"^gtnewhorizonscoremod-"),
        ("YAMCore", r"^yamcore-"),
        ("GregTech", r"^gregtech-"),
    ):
        for jar in jars:
            if re.match(pattern, jar.name, re.I):
                results.append({"mod": mod_label, "jar": jar.name, "status": "detected"})

    return results


def cmd_diff_game(args: argparse.Namespace) -> int:
    local_env = load_local_env()
    game_dir = resolve_game_dir(args.game, local_env)
    if not game_dir.is_dir():
        raise SystemExit(f"錯誤：找不到遊戲實例目錄：{game_dir}")

    # 1. 收集倉庫已涵蓋的所有 key
    repo_keys: set[str] = set()
    for path in iter_lang_files(REPO_ROOT):
        is_gt = path.name == "GregTech_zh_TW.lang"
        for k, _ in parse_entries(path.read_text(encoding="utf-8", errors="replace"), is_gt=is_gt):
            repo_keys.add(k)

    # 2. 掃描遊戲 mods/*.jar 的 en_US / zh_TW
    have_keys = set(repo_keys)
    jar_english: dict[str, dict[str, str]] = collections.defaultdict(dict)
    mods_dir = game_dir / "mods"
    jar_count = 0
    if mods_dir.is_dir():
        for jar in sorted(mods_dir.rglob("*.jar")):
            jar_count += 1
            try:
                with zipfile.ZipFile(jar) as archive:
                    for name in archive.namelist():
                        lower = name.lower()
                        if lower.endswith("zh_tw.lang"):
                            txt = archive.read(name).decode("utf-8", "replace")
                            have_keys.update(k for k, _ in parse_entries(txt))
                        elif lower.endswith("en_us.lang"):
                            txt = archive.read(name).decode("utf-8", "replace")
                            for k, v in parse_entries(txt):
                                jar_english[jar.name][k] = v
            except zipfile.BadZipFile:
                continue

    missing_by_jar: list[dict] = []
    total_jar_missing = 0
    for jar_name, entries_map in sorted(jar_english.items()):
        missing = sorted(k for k, v in entries_map.items() if k not in have_keys and v.strip())
        if missing:
            total_jar_missing += len(missing)
            missing_by_jar.append({
                "jar": jar_name,
                "missing_count": len(missing),
                "sample_keys": missing[:5],
            })
    missing_by_jar.sort(key=lambda x: (-x["missing_count"], x["jar"]))

    # 3. 比對任務書（forceload/betterquesting 的 zh_CN 或 en_US vs 倉庫 zh_TW）
    bq_diff: dict = {}
    repo_bq = REPO_ROOT / "config/txloader/forceload/betterquesting/lang/zh_TW.lang"
    game_bq_dir = game_dir / "config/txloader/forceload/betterquesting/lang"
    if repo_bq.is_file() and game_bq_dir.is_dir():
        repo_bq_keys = {k for k, _ in parse_entries(repo_bq.read_text(encoding="utf-8", errors="replace"))}
        for candidate in ("en_US.lang", "zh_CN.lang"):
            gp = game_bq_dir / candidate
            if gp.is_file():
                game_bq_keys = {k for k, _ in parse_entries(gp.read_text(encoding="utf-8", errors="replace"))}
                added = sorted(game_bq_keys - repo_bq_keys)
                removed = sorted(repo_bq_keys - game_bq_keys)
                bq_diff[candidate] = {
                    "game_keys": len(game_bq_keys),
                    "repo_keys": len(repo_bq_keys),
                    "missing_in_repo": len(added),
                    "only_in_repo": len(removed),
                    "sample_missing": added[:5],
                }

    # 4. 比對 GregTech 語言檔（遊戲本機 GregTech_zh_TW.lang / GregTech_zh_CN.lang vs 倉庫）
    gt_diff: dict = {}
    repo_gt = REPO_ROOT / "GregTech_zh_TW.lang"
    if repo_gt.is_file():
        repo_gt_keys = {k for k, _ in parse_entries(repo_gt.read_text(encoding="utf-8", errors="replace"), is_gt=True)}
        for fname in ("GregTech_zh_TW.lang", "GregTech_zh_CN.lang", "GregTech_en_US.lang", "GregTech.lang"):
            gp = game_dir / fname
            if gp.is_file():
                g_keys = {k for k, _ in parse_entries(gp.read_text(encoding="utf-8", errors="replace"), is_gt=True)}
                extra = sorted(g_keys - repo_gt_keys)
                gt_diff[fname] = {
                    "game_keys": len(g_keys),
                    "repo_keys": len(repo_gt_keys),
                    "only_in_game": len(extra),
                    "sample_only_in_game": extra[:5],
                }

    # 5. 比對 txloader/forceload 或 load 內其他模組是否有遊戲新增的 zh_CN 而倉庫無 zh_TW
    patch_status = inspect_patch_status(mods_dir)

    report = {
        "game_instance_name": game_dir.parent.name,
        "jars_scanned": jar_count,
        "repo_unique_keys": len(repo_keys),
        "jar_missing_total": total_jar_missing,
        "jar_missing_mod_count": len(missing_by_jar),
        "top_missing_jars": missing_by_jar[: args.top],
        "betterquesting_forceload": bq_diff,
        "gregtech_lang": gt_diff,
        "patch_and_core_jars": patch_status,
    }

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"=== GTNH 實例唯讀盤點：{game_dir.parent.name} ===")
    print(f"已掃描模組 jar：{jar_count} 個｜倉庫唯一 key：{len(repo_keys):,} 條")
    print(f"jar en_US 缺鍵合計：{total_jar_missing:,} 條（分散於 {len(missing_by_jar)} 個 jar）")
    if missing_by_jar:
        print(f"\n前 {min(args.top, len(missing_by_jar))} 個缺鍵最多的 jar：")
        for item in missing_by_jar[: args.top]:
            print(f"  {item['missing_count']:6d}  {item['jar']}  (例: {', '.join(item['sample_keys'][:2])})")

    if bq_diff:
        print("\nBetterQuesting forceload 比對：")
        for src, info in bq_diff.items():
            print(
                f"  vs {src}: 遊戲 {info['game_keys']:,} / 倉庫 {info['repo_keys']:,} "
                f"| 倉庫缺少 {info['missing_in_repo']:,} | 僅倉庫有 {info['only_in_repo']:,}"
            )

    if gt_diff:
        print("\nGregTech 主檔比對：")
        for fname, info in gt_diff.items():
            print(
                f"  vs {fname}: 遊戲 {info['game_keys']:,} / 倉庫 {info['repo_keys']:,} "
                f"| 遊戲多出 {info['only_in_game']:,}"
            )

    if patch_status:
        print("\n核心模組版本與已知 jar 補丁相容狀態：")
        for item in patch_status:
            print(f"  - {item['mod']:14s}  {item['jar']}  [{item['status']}]")

    return 0


def is_minecraft_running() -> bool:
    try:
        out = subprocess.check_output(["pgrep", "-af", "java"], text=True, stderr=subprocess.DEVNULL)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False
    for line in out.splitlines():
        if any(tok in line for tok in ("net.minecraft", "launchwrapper", "PrismLauncher", "GT_New_Horizons")):
            return True
    return False


def merge_gregtech_lang(repo_text: str, game_text: str) -> tuple[str, int]:
    """以倉庫 GregTech_zh_TW.lang 為主，保留本機遊戲執行時獨有的 key。"""
    repo_keys = {k for k, _ in parse_entries(repo_text, is_gt=True)}
    extra_lines: list[str] = []
    seen_extra: set[str] = set()

    for line in game_text.splitlines():
        if "=" not in line or line.lstrip().startswith("#"):
            continue
        raw_k, _ = line.split("=", 1)
        if not raw_k.strip().startswith("S:"):
            continue
        key = normalize_key(raw_k, is_gt=True)
        if key not in repo_keys and key not in seen_extra:
            seen_extra.add(key)
            extra_lines.append(line)

    if not extra_lines:
        return repo_text, 0

    # 插在最後一個 '}' 之前，確保 Forge Configuration 結構完整
    lines = repo_text.splitlines(keepends=True)
    insert_idx = None
    for i in range(len(lines) - 1, -1, -1):
        if lines[i].strip() == "}":
            insert_idx = i
            break
    if insert_idx is None:
        raise ValueError("GregTech_zh_TW.lang 缺少結尾 '}'")

    nl = "\r\n" if "\r\n" in repo_text else "\n"
    preserved_block = [f"    # Preserved local runtime keys{nl}"] + [ln + nl for ln in extra_lines]
    merged = "".join(lines[:insert_idx] + preserved_block + lines[insert_idx:])
    return merged, len(extra_lines)


def cmd_sync_game(args: argparse.Namespace) -> int:
    local_env = load_local_env()
    game_dir = resolve_game_dir(args.game, local_env)
    if not game_dir.is_dir():
        raise SystemExit(f"錯誤：找不到遊戲實例目錄：{game_dir}")

    if args.apply and not args.force and is_minecraft_running():
        raise SystemExit("錯誤：偵測到 Minecraft 正在執行。請先完整關閉遊戲再同步（或加 --force 強制寫入）。")

    backup_root = (
        args.backup_dir.expanduser().resolve()
        if args.backup_dir
        else Path(local_env.get("backup_dir", str(REPO_ROOT.parent / "local" / "game-backups"))).resolve()
    )

    # 收集所有要同步的檔案
    config_files = sorted(
        p for p in (REPO_ROOT / "config").rglob("*")
        if p.is_file() and p.name != ".DS_Store"
    )
    to_copy: list[tuple[Path, Path]] = []
    for src in config_files:
        rel = src.relative_to(REPO_ROOT)
        dst = game_dir / rel
        if not dst.is_file() or dst.read_bytes() != src.read_bytes():
            to_copy.append((src, dst))

    # GregTech_zh_TW.lang 合併預覽
    repo_gt = REPO_ROOT / "GregTech_zh_TW.lang"
    game_gt = game_dir / "GregTech_zh_TW.lang"
    repo_gt_text = repo_gt.read_text(encoding="utf-8")
    preserved_count = 0
    if game_gt.is_file():
        game_gt_text = game_gt.read_text(encoding="utf-8", errors="replace")
        merged_gt_text, preserved_count = merge_gregtech_lang(repo_gt_text, game_gt_text)
        gt_changed = merged_gt_text.encode("utf-8") != game_gt.read_bytes()
    else:
        merged_gt_text = repo_gt_text
        gt_changed = True

    mode = "APPLY" if args.apply else "DRY-RUN"
    print(f"[sync-game:{mode}] 目標實例：{game_dir.parent.name}")
    print(f"  config/ 需更新或新增檔案：{len(to_copy)} 個")
    print(f"  GregTech_zh_TW.lang：{'需更新' if gt_changed else '已一致'}（保留本機執行時獨有 key：{preserved_count} 條）")

    if not args.apply:
        for src, _ in to_copy[:15]:
            print(f"    - {src.relative_to(REPO_ROOT)}")
        if len(to_copy) > 15:
            print(f"    ... 其餘 {len(to_copy) - 15} 個檔案")
        print("（以上為預覽，未寫入遊戲實例；加上 --apply 才會備份並實際同步。）")
        return 0

    if not to_copy and not gt_changed:
        print("所有檔案皆已最新，無需寫入。")
        return 0

    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_dir = backup_root / f"game-sync-{stamp}"
    backup_dir.mkdir(parents=True, exist_ok=True)

    backed_up = 0
    for src, dst in to_copy:
        rel = src.relative_to(REPO_ROOT)
        if dst.is_file():
            b_dst = backup_dir / rel
            b_dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dst, b_dst)
            backed_up += 1
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

    if gt_changed:
        if game_gt.is_file():
            shutil.copy2(game_gt, backup_dir / "GregTech_zh_TW.lang")
            backed_up += 1
        game_gt.write_text(merged_gt_text, encoding="utf-8")

    print(f"同步完成！已備份 {backed_up} 個原始檔案至：{backup_dir}")
    return 0


def cmd_package(args: argparse.Namespace) -> int:
    local_env = load_local_env()
    privacy_file = Path(local_env["privacy_patterns_file"]) if "privacy_patterns_file" in local_env else None

    if not args.skip_verify:
        report, code = run_verify(base=args.base, allow_key_changes=args.allow_key_changes, privacy_file=privacy_file)
        if code != 0:
            print(json.dumps(report, ensure_ascii=False, indent=2))
            raise SystemExit("錯誤：verify 未通過，已中止打包。")
    else:
        report = {"skipped_verify": True, "head": git(REPO_ROOT, "rev-parse", "HEAD").decode("utf-8").strip()}

    out_root = (
        args.out_dir.expanduser().resolve()
        if args.out_dir
        else Path(local_env.get("release_dir", str(REPO_ROOT.parent / "發布檔"))).resolve()
    )
    version = args.version
    version_dir = out_root / version
    version_dir.mkdir(parents=True, exist_ok=True)

    zip_path = version_dir / f"GTNH-zh_TW-{version}.zip"
    include_top = ["GregTech_zh_TW.lang", "LICENSE", "README.md"]
    packaged_files: list[Path] = []
    for name in include_top:
        p = REPO_ROOT / name
        if p.is_file():
            packaged_files.append(p)
    for p in sorted((REPO_ROOT / "config").rglob("*")):
        if p.is_file() and p.name != ".DS_Store" and not any(part.startswith(".") for part in p.relative_to(REPO_ROOT).parts):
            packaged_files.append(p)

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in packaged_files:
            arcname = p.relative_to(REPO_ROOT).as_posix()
            zf.write(p, arcname)

    sha256 = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    (version_dir / "SHA256SUMS.txt").write_text(f"{sha256}  {zip_path.name}\n", encoding="utf-8")

    ver_path = version_dir / f"verification-{version}.json"
    ver_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    size_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f"[package] 已產出乾淨發布包（共 {len(packaged_files)} 檔，不含 tools/、docs/、.git）：")
    print(f"  ZIP     : {zip_path} ({size_mb:.2f} MB)")
    print(f"  SHA256  : {sha256}")
    print(f"  驗證報告: {ver_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p_norm = sub.add_parser("normalize", help="套用或檢查台灣用語正規化規則")
    p_norm.add_argument("--check", action="store_true", help="只檢查不修改，有差異時回傳非零結束碼")
    p_norm.add_argument("--dry-run", action="store_true", help="只預覽差異不修改，結束碼為 0")
    p_norm.add_argument("--verbose", action="store_true", help="套用時一併顯示抽樣差異")
    p_norm.add_argument("--limit", type=int, default=20, help="最多顯示幾條差異預覽（預設 20）")
    p_norm.add_argument("files", nargs="*", help="只處理指定 .lang 檔案（預設全庫）")
    p_norm.set_defaults(func=cmd_normalize)

    p_ver = sub.add_parser("verify", help="執行結構、XML、用語冪等與隱私洩漏檢查")
    p_ver.add_argument("--base", help="選配：與指定 Git 基準做結構與受保護記號比對（如 HEAD 或 origin/main）")
    p_ver.add_argument("--allow-key-changes", action="store_true", help="搭配 --base 時允許行數與 key 增減")
    p_ver.add_argument("--privacy-file", type=Path, help="選配：指定額外敏感詞黑名單檔")
    p_ver.add_argument("--json", type=Path, help="選配：將 JSON 報告寫入檔案")
    p_ver.set_defaults(func=cmd_verify)

    p_diff = sub.add_parser("diff-game", help="唯讀比對本機遊戲實例的缺鍵與版本差異")
    p_diff.add_argument("--game", type=Path, help=".minecraft 路徑（預設讀 ../local/env.json 或 GTNH_GAME_DIR）")
    p_diff.add_argument("--top", type=int, default=20, help="顯示前幾個缺鍵最多的 jar（預設 20）")
    p_diff.add_argument("--json", type=Path, help="選配：將盤點報告輸出為 JSON")
    p_diff.set_defaults(func=cmd_diff_game)

    p_sync = sub.add_parser("sync-game", help="同步翻譯到本機遊戲實例（預設 dry-run，加 --apply 才寫入）")
    p_sync.add_argument("--game", type=Path, help=".minecraft 路徑（預設讀 ../local/env.json 或 GTNH_GAME_DIR）")
    p_sync.add_argument("--backup-dir", type=Path, help="備份根目錄（預設讀 ../local/env.json）")
    p_sync.add_argument("--apply", action="store_true", help="實際執行備份並寫入遊戲實例")
    p_sync.add_argument("--force", action="store_true", help="忽略 Minecraft 執行中檢查")
    p_sync.set_defaults(func=cmd_sync_game)

    p_pkg = sub.add_parser("package", help="先執行 verify，通過後打包乾淨 Release ZIP")
    p_pkg.add_argument("--version", required=True, help="版本標籤，例如 v0.1.7")
    p_pkg.add_argument("--out-dir", type=Path, help="輸出根目錄（預設讀 ../local/env.json 的 release_dir）")
    p_pkg.add_argument("--base", help="選配：傳給 verify 的 Git 基準")
    p_pkg.add_argument("--allow-key-changes", action="store_true", help="搭配 --base 允許 key 增減")
    p_pkg.add_argument("--skip-verify", action="store_true", help="略過 verify（不建議）")
    p_pkg.set_defaults(func=cmd_package)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

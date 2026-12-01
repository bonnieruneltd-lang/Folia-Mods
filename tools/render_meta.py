#!/usr/bin/env python3
"""Render MODS-META.md + data/mods_meta.csv from folia_versions.json, projects_meta.json, alt_map.tsv."""
import csv, json

ROWS = json.load(open("/workspace/data/folia_versions.json"))
META = json.load(open("/workspace/data/projects_meta.json"))
ALTS = {}
for line in open("/workspace/data/alt_map.tsv"):
    if not line.strip():
        continue
    num, entry, name, slug, ver, kind, parity, note = line.rstrip("\n").split("\t")
    ALTS.setdefault(int(num), []).append({"name": name, "slug": slug, "version": ver,
                                          "kind": kind, "parity": parity})


def merged(row):
    m = META.get(row["slug"] or "", {})
    alts = ALTS.get(row["num"], [])
    prim = [a for a in alts if a["name"] != "none"]
    alt_txt = "; ".join(f"{a['name']} {a['version']}".strip() for a in prim) if prim else ""
    return {
        "num": row["num"],
        "name": row["name"],
        "shipped_version": row["shipped_version"],
        "side": row["side"],
        "packs": row["packs"],
        "kind": row["kind"],
        "slug": row["slug"] or "",
        "project_id": m.get("id", ""),
        "title": m.get("title", ""),
        "project_type": m.get("project_type", ""),
        "loaders": ",".join(m.get("loaders") or []),
        "client_side": m.get("client_side", ""),
        "server_side": m.get("server_side", ""),
        "downloads": m.get("downloads", ""),
        "followers": m.get("followers", ""),
        "license": m.get("license", ""),
        "source_url": m.get("source_url") or "",
        "wiki_url": m.get("wiki_url") or "",
        "issues_url": m.get("issues_url") or "",
        "url": f"https://modrinth.com/{m.get('project_type','mod')}/{row['slug']}" if row["slug"] else "",
        "folia_verdict": row["verdict"],
        "folia_version": row["folia_version"] or "",
        "alternative": alt_txt,
        "alt_slug": "; ".join(a["slug"] for a in prim if a["slug"]),
        "alt_parity": "; ".join(sorted({a["parity"] for a in prim})),
    }


def md_table(rows):
    out = ["| # | Mod (shipped) | Slug / project ID | Type | Loaders | Modrinth side (C/S) | Downloads | Licence | Folia 1.20.1 | Alternative |",
           "|---|---------------|-------------------|------|---------|-----------|-----------|---------|-------------|------------|"]
    for r in rows:
        slug = f"[{r['slug']}]({r['url']})<br>`{r['project_id']}`" if r["slug"] else "—"
        side = f"{r['client_side'][:3]}/{r['server_side'][:3]}" if r["client_side"] else "—"
        dl = f"{r['downloads']:,}" if isinstance(r["downloads"], int) else "—"
        lic = (r["license"] or "—").replace("LicenseRef-", "")
        out.append(
            f"| {r['num']} | {r['name']} ({r['shipped_version']}) | {slug} | {r['project_type'] or '—'} | "
            f"{r['loaders'] or '—'} | {side} | {dl} | {lic} | {r['folia_verdict']}"
            f"{' `' + r['folia_version'] + '`' if r['folia_version'] else ''} | {r['alternative'] or '—'} |"
        )
    return "\n".join(out)


def main():
    rows = [merged(r) for r in ROWS]
    fields = ["num", "name", "shipped_version", "side", "packs", "kind", "slug", "project_id",
              "title", "project_type", "loaders", "client_side", "server_side", "downloads", "followers",
              "license", "url", "source_url", "wiki_url", "issues_url", "folia_verdict", "folia_version",
              "alternative", "alt_slug", "alt_parity"]
    with open("/workspace/data/mods_meta.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    json.dump(rows, open("/workspace/data/mods_meta.json", "w"), indent=2)

    known = [r for r in rows if r["slug"]]
    total_dl = sum(r["downloads"] for r in known if isinstance(r["downloads"], int))
    lic = {}
    for r in known:
        key = (r["license"] or "unknown").replace("LicenseRef-", "")
        lic[key] = lic.get(key, 0) + 1
    lics = ", ".join(f"{k} ({v})" for k, v in sorted(lic.items(), key=lambda kv: -kv[1]))

    parts = [f"""# UNE Modpack \u2014 mod metadata list

Every record in the pack list, with its Modrinth identity and the Folia verdict/alternative that
`ALTERNATIVES.md` maps it to. Machine-readable twins: `data/mods_meta.json`, `data/mods_meta.csv`.

- entries: **{len(rows)}** \u2014 **{len(known)}** with a Modrinth project, {len(rows)-len(known)} without
- combined Modrinth downloads of the shipped projects: **{total_dl:,}**
- licences: {lics}
- side column is Modrinth's own `client_side`/`server_side` (req = required, opt = optional, uns = unsupported)

"""]
    cats = []
    for r in rows:
        c = next(x["category"] for x in ROWS if x["num"] == r["num"])
        if c not in cats:
            cats.append(c)
    for cat in cats:
        block = [r for r in rows if next(x["category"] for x in ROWS if x["num"] == r["num"]) == cat]
        parts.append(f"\n## {cat} ({len(block)})\n")
        parts.append(md_table(block))
    open("/workspace/MODS-META.md", "w").write("\n".join(parts) + "\n")
    print(f"wrote MODS-META.md ({len(rows)} rows), data/mods_meta.csv, data/mods_meta.json")


if __name__ == "__main__":
    main()

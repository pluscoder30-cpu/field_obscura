"""Snapshot builders for FIELD OBSCURA.

Two surfaces, honestly labelled, per the Stage 8 snapshot contract:

* `engine_ax` — the tree from the engine's own CDP Accessibility
  domain (`Accessibility.getFullAXTree`), nested by childIds. This
  is the surface the delivered tree already carries; the conversion
  verifies it (battery check 4) rather than building it.
* `dom_derived` — a tree derived from `DOM.getDocument`, with roles
  mapped from tags and names from text/attributes. Labelled derived,
  always: the label never outruns the surface.

Both produce the contract's node shape: {ref, role, name?, text?,
href?, alt?, children[]}, refs unique.
"""

from __future__ import annotations


def ax_snapshot(cdp, url: str, fetch_date: str, engine_name: str) -> tuple[dict, list]:
    """Fetch the engine AX tree and nest it into a contract snapshot.

    Returns (snapshot, flat_nodes) — the flat list is the engine's own
    node order, for the node-for-node expectation check.
    """
    result = cdp.call("Accessibility.getFullAXTree")
    flat = result.get("nodes", [])
    by_id: dict[str, dict] = {}
    for i, n in enumerate(flat):
        node_id = n.get("nodeId", f"ax-{i}")
        role = (n.get("role") or {}).get("value") or "generic"
        name = (n.get("name") or {}).get("value")
        node = {"ref": f"ax:{node_id}", "role": role}
        if name:
            node["name"] = name
        if role == "StaticText" and name:
            node["text"] = name
        node["children"] = []
        by_id[node_id] = (node, n)
    root = None
    child_ids = set()
    for node_id, (node, raw) in by_id.items():
        for cid in raw.get("childIds", []):
            child_ids.add(cid)
            if cid in by_id:
                node["children"].append(by_id[cid][0])
    for node_id, (node, raw) in by_id.items():
        if node_id not in child_ids:
            root = node
            break
    if root is None and by_id:
        root = next(iter(by_id.values()))[0]
    snap = {
        "url": url,
        "fetch_date": fetch_date,
        "ax_source": "engine_ax",
        "engine": engine_name,
        "root": root,
    }
    return snap, flat


_TAG_ROLES = {
    "H1": "heading", "H2": "heading", "H3": "heading", "H4": "heading",
    "H5": "heading", "H6": "heading", "NAV": "navigation", "MAIN": "main",
    "A": "link", "IMG": "image", "FORM": "form", "BUTTON": "button",
    "LABEL": "LabelText", "P": "paragraph", "BODY": "RootWebArea",
    "HTML": "generic",
}


def _dom_node_to_contract(node: dict, counter: list) -> dict | None:
    node_type = node.get("nodeType")
    if node_type == 3:  # text
        text = (node.get("nodeValue") or "").strip()
        if not text:
            return None
        counter[0] += 1
        return {"ref": f"dom:{counter[0]}", "role": "StaticText",
                "name": text, "text": text, "children": []}
    if node_type != 1:
        return None
    tag = node.get("nodeName", "")
    if tag in ("SCRIPT", "STYLE", "HEAD", "META", "TITLE", "LINK"):
        return None
    counter[0] += 1
    out = {"ref": f"dom:{counter[0]}",
           "role": _TAG_ROLES.get(tag, "generic"), "children": []}
    attrs = {}
    raw_attrs = node.get("attributes", [])
    for i in range(0, len(raw_attrs) - 1, 2):
        attrs[raw_attrs[i]] = raw_attrs[i + 1]
    if tag == "A" and attrs.get("href"):
        out["href"] = attrs["href"]
    if tag == "IMG" and attrs.get("alt"):
        out["name"] = attrs["alt"]
        out["alt"] = attrs["alt"]
    if tag == "INPUT":
        out["role"] = "textbox"
    for child in node.get("children", []):
        converted = _dom_node_to_contract(child, counter)
        if converted is not None:
            out["children"].append(converted)
    return out


def dom_snapshot(cdp, url: str, fetch_date: str, engine_name: str) -> dict:
    """A DOM-derived snapshot of the current page, labelled derived."""
    doc = cdp.call("DOM.getDocument", {"depth": -1})
    doc_root = doc.get("root", {})
    if doc_root.get("nodeType") == 9:  # the document node: descend to <html>
        doc_root = next(
            (c for c in doc_root.get("children", [])
             if c.get("nodeName") == "HTML"),
            doc_root)
    counter = [0]
    root = _dom_node_to_contract(doc_root, counter)
    return {
        "url": url,
        "fetch_date": fetch_date,
        "ax_source": "dom_derived",
        "engine": engine_name,
        "root": root,
    }

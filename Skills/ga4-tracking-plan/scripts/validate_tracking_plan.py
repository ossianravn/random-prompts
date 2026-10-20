#!/usr/bin/env python3
"""Lint a GA4 tracking plan written with the ga4-tracking-plan template.

Reads the Markdown tables by their first column header:
  Event Name | Parameter Name | User Property | Organization Property | Item Parameter | Key Event

Checks GA4 naming rules, length limits, reserved names, parameters per event,
custom-definition budgets, key-event count, PII-shaped names, consistency between
the event dictionary and the parameter tables, and the closing reminder.

Usage: python3 validate_tracking_plan.py PLAN.md [--ga360]
Exit code 1 if any ERROR is found.
"""
import argparse
import difflib
import re
import sys
from collections import defaultdict

NAME_RE = re.compile(r"^[a-z][a-z0-9_]*$")
LOOSE_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")

RESERVED_EVENTS = {
    "ad_activeview", "ad_click", "ad_exposure", "ad_impression", "ad_query", "ad_reward",
    "adunit_exposure", "app_background", "app_clear_data", "app_exception", "app_install",
    "app_remove", "app_store_refund", "app_store_subscription_cancel",
    "app_store_subscription_convert", "app_store_subscription_renew", "app_update", "app_upgrade",
    "click", "dynamic_link_app_open", "dynamic_link_app_update", "dynamic_link_first_open",
    "error", "file_download", "first_open", "first_visit", "form_start", "form_submit",
    "in_app_purchase", "notification_dismiss", "notification_foreground", "notification_open",
    "notification_receive", "notification_send", "os_update", "page_view", "screen_view",
    "scroll", "session_start", "user_engagement", "video_complete", "video_progress",
    "video_start", "view_search_results",
}
RESERVED_EVENT_PREFIXES = ("firebase_", "google_", "ga_")

RECOMMENDED_EVENTS = {
    "ad_impression", "earn_virtual_currency", "generate_lead", "join_group", "login", "purchase",
    "refund", "search", "select_content", "share", "sign_up", "spend_virtual_currency",
    "tutorial_begin", "tutorial_complete", "add_payment_info", "add_shipping_info",
    "add_to_cart", "add_to_wishlist", "begin_checkout", "remove_from_cart", "select_item",
    "select_promotion", "view_cart", "view_item", "view_item_list", "view_promotion",
    "qualify_lead", "disqualify_lead", "working_lead", "close_convert_lead",
    "close_unconvert_lead", "level_end", "level_start", "level_up", "post_score",
    "unlock_achievement",
}
ALIASES = {
    "signup": "sign_up", "sign_up_complete": "sign_up", "register": "sign_up",
    "registration": "sign_up", "create_account": "sign_up", "sign_in": "login", "log_in": "login",
    "signin": "login", "lead": "generate_lead", "submit_lead": "generate_lead",
    "lead_submit": "generate_lead", "form_lead": "generate_lead", "lead_generated": "generate_lead",
    "contact_form_submit": "generate_lead", "submit_demo_request": "generate_lead",
    "add_cart": "add_to_cart", "checkout": "begin_checkout", "start_checkout": "begin_checkout",
    "checkout_start": "begin_checkout", "order_complete": "purchase", "transaction": "purchase",
    "order": "purchase", "site_search": "search", "search_submit": "search",
    "view_product": "view_item", "product_view": "view_item", "onboarding_start": "tutorial_begin",
    "onboarding_complete": "tutorial_complete",
}

RESERVED_PARAM_PREFIXES = ("_", "firebase_", "ga_", "google_", "gtag.")
RESERVED_PARAMS = {
    "cid", "currency", "customer_id", "customerid", "dclid", "gclid", "session_id", "sessionid",
    "sfmc_id", "sid", "srsltid", "uid", "user_id", "userid",
}
RESERVED_USER_PROPS = {
    "cid", "customer_id", "customerid", "first_open_after_install", "first_open_time",
    "first_visit_time", "google_allow_ad_personalization_signals", "last_advertising_id_reset",
    "last_deep_link_referrer", "last_gclid", "lifetime_user_engagement", "non_personalized_ads",
    "session_id", "session_number", "sessionid", "sfmc_id", "sid", "uid", "user_id", "userid",
}
BUILTIN_ITEM_PARAMS = {
    "affiliation", "coupon", "creative_name", "creative_slot", "discount", "index", "item_brand",
    "item_category", "item_category2", "item_category3", "item_category4", "item_category5",
    "item_id", "item_list_id", "item_list_name", "item_name", "item_variant", "location_id",
    "price", "promotion_id", "promotion_name", "quantity",
}
# Standard GA4 parameters: fine to use without a definition row.
STANDARD_PARAMS = BUILTIN_ITEM_PARAMS | {
    "currency", "value", "items", "transaction_id", "tax", "shipping", "shipping_tier",
    "payment_type", "customer_type", "method", "search_term", "content_type", "content_id",
    "item_id", "group_id", "lead_source", "lead_status", "disqualified_lead_reason",
    "unconvert_lead_reason", "virtual_currency_name", "level", "level_name", "success",
    "score", "character", "achievement_id", "link_url", "link_text", "link_domain",
    "link_classes", "link_id", "outbound", "file_name", "file_extension", "form_id",
    "form_name", "form_destination", "form_submit_text", "video_title", "video_url",
    "video_provider", "video_percent", "video_current_time", "video_duration", "visible",
    "page_location", "page_referrer", "page_title", "percent_scrolled", "engagement_time_msec",
}
PII_RE = re.compile(
    r"(^|_)(e_?mail|email_address|phone|phone_number|mobile|telephone|first_name|last_name|"
    r"full_name|surname|street|address|postcode|postal_code|zip|zip_code|ssn|cpr|password|"
    r"birth_?date|dob|date_of_birth|ip|ip_address|iban|card_number)($|_)"
)
CLOSING = "This tracking plan serves as a crucial foundation for consistent data collection"

LIMITS = {
    False: {"event_dims": 50, "metrics": 50, "user_dims": 25, "item_dims": 10, "key_events": 30},
    True: {"event_dims": 125, "metrics": 125, "user_dims": 100, "item_dims": 25, "key_events": 50},
}


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def error(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def split_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells = re.split(r"(?<!\\)\|", s)
    return [c.replace("\\|", "|").strip() for c in cells]


def is_row(line):
    return line.strip().startswith("|")


def is_sep(line):
    cells = split_row(line)
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c)


def norm(h):
    return re.sub(r"[`*_]", "", h).strip().lower()


def parse_tables(text):
    lines = text.splitlines()
    tables, in_code, i = [], False, 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```") or line.strip().startswith("~~~"):
            in_code = not in_code
            i += 1
            continue
        if not in_code and is_row(line) and i + 1 < len(lines) and is_sep(lines[i + 1]):
            header = [norm(h) for h in split_row(line)]
            rows, j = [], i + 2
            while j < len(lines) and is_row(lines[j]):
                rows.append(split_row(lines[j]))
                j += 1
            tables.append({"header": header, "rows": rows, "line": i + 1})
            i = j
            continue
        i += 1
    return tables


def first_name(cell):
    m = re.search(r"`([^`]+)`", cell)
    raw = m.group(1) if m else cell
    raw = raw.strip()
    if not raw or raw in {"…", "...", "-", "—"} or raw.startswith("<"):
        return None
    return raw.split()[0] if " " in raw and m is None else raw


def names_in(cell):
    found = re.findall(r"`([^`]+)`", cell)
    if found:
        return [f.strip() for f in found if f.strip()]
    return [p.strip() for p in re.split(r"[,;]", cell) if re.fullmatch(r"[A-Za-z_][\w.]*", p.strip())]


def col(header, *keys):
    for k in keys:
        for idx, h in enumerate(header):
            if h == k or h.startswith(k):
                return idx
    return None


def cell(row, idx):
    return row[idx] if idx is not None and idx < len(row) else ""


def check_name(rep, kind, name, max_len, strict=True):
    if not LOOSE_NAME_RE.match(name):
        rep.error(f"{kind} `{name}`: must start with a letter and use only letters, digits, underscores")
    elif strict and not NAME_RE.match(name):
        rep.error(f"{kind} `{name}`: use lowercase snake_case (GA4 names are case-sensitive)")
    if len(name) > max_len:
        rep.error(f"{kind} `{name}`: {len(name)} characters, limit is {max_len}")


def classify_definition(text):
    t = text.lower()
    if not t or any(x in t for x in ("built-in", "builtin", "not registered", "none", "n/a")) or t in {"no", "-"}:
        return None
    if "item" in t:
        return "item_dims"
    if "metric" in t:
        return "metrics"
    if "user" in t:
        return "user_dims"
    if "dimension" in t:
        return "event_dims"
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--ga360", action="store_true", help="use GA4 360 configuration limits")
    args = ap.parse_args()

    text = open(args.plan, encoding="utf-8").read()
    tables = parse_tables(text)
    rep = Report()
    limits = LIMITS[args.ga360]

    events = {}  # name -> dict(type, params:set, key:bool)
    params = {}  # name -> dict(events:set, all:bool, definition)
    user_props, org_props, item_params, key_event_rows = {}, {}, {}, set()

    by_first = defaultdict(list)
    for t in tables:
        if t["header"]:
            by_first[t["header"][0]].append(t)

    if not by_first.get("event name"):
        rep.error("No Event Dictionary table found (first column header must be 'Event Name')")

    for t in by_first.get("event name", []):
        h = t["header"]
        c_type, c_params, c_key = col(h, "type"), col(h, "parameters"), col(h, "key event")
        c_trig, c_rat = col(h, "trigger"), col(h, "rationale")
        for row in t["rows"]:
            name = first_name(cell(row, 0))
            if not name:
                continue
            etype = cell(row, c_type).lower()
            if name in events:
                rep.error(f"Event `{name}` is listed more than once in the Event Dictionary")
            events[name] = {
                "type": etype,
                "params": set(names_in(cell(row, c_params))),
                "key": cell(row, c_key).strip().lower().startswith(("yes", "y", "✓", "x", "true")),
            }
            if c_trig is not None and not cell(row, c_trig).strip():
                rep.error(f"Event `{name}`: Trigger is empty")
            if c_rat is not None and not cell(row, c_rat).strip():
                rep.warn(f"Event `{name}`: Rationale is empty (should cite an objective, KPI or journey stage)")
            elif c_rat is not None and not re.search(r"\b[OKJ]\d+\b", cell(row, c_rat)):
                rep.warn(f"Event `{name}`: Rationale doesn't cite an objective, KPI or journey stage (O1, K2, J3...)")

    for t in by_first.get("parameter name", []):
        h = t["header"]
        c_ev, c_def = col(h, "associated event"), col(h, "custom definition")
        for row in t["rows"]:
            name = first_name(cell(row, 0))
            if not name:
                continue
            assoc = cell(row, c_ev)
            if name in params:
                rep.error(f"Parameter `{name}` is defined more than once")
            params[name] = {
                "events": set(names_in(assoc)),
                "all": bool(re.search(r"\ball\b", assoc, re.I)),
                "definition": classify_definition(cell(row, c_def)) if c_def is not None else "event_dims",
                "raw_def": cell(row, c_def),
            }

    for t in by_first.get("user property", []):
        c_def = col(t["header"], "custom definition")
        for row in t["rows"]:
            name = first_name(cell(row, 0))
            if name:
                d = cell(row, c_def).lower() if c_def is not None else "user-scoped dimension"
                user_props[name] = not any(x in d for x in ("not registered", "none", "built-in"))

    for t in by_first.get("organization property", []):
        c_sent, c_def = col(t["header"], "sent as"), col(t["header"], "custom definition")
        for row in t["rows"]:
            name = first_name(cell(row, 0))
            if name:
                d = cell(row, c_def).lower()
                registered = c_def is None or not any(x in d for x in ("not registered", "none", "built-in", "n/a"))
                org_props[name] = (cell(row, c_sent).lower(), registered)

    for t in by_first.get("item parameter", []):
        c_def = col(t["header"], "custom definition")
        for row in t["rows"]:
            name = first_name(cell(row, 0))
            if name:
                item_params[name] = classify_definition(cell(row, c_def)) if c_def is not None else None

    for t in by_first.get("key event", []):
        for row in t["rows"]:
            name = first_name(cell(row, 0))
            if name:
                key_event_rows.add(name)

    # ---- events
    for name, ev in events.items():
        builtin = any(k in ev["type"] for k in ("automatic", "enhanced"))
        check_name(rep, "Event", name, 40)
        if name.startswith(RESERVED_EVENT_PREFIXES):
            rep.error(f"Event `{name}`: reserved prefix")
        if name in RESERVED_EVENTS and not builtin:
            rep.error(f"Event `{name}` is reserved by GA4; it can only appear as Type Automatic/Enhanced measurement")
        if builtin and name not in RESERVED_EVENTS:
            rep.warn(f"Event `{name}` is typed Automatic/Enhanced but isn't a GA4 automatic or enhanced-measurement event")
        if "recommended" in ev["type"] and name not in RECOMMENDED_EVENTS:
            rep.warn(f"Event `{name}` is typed Recommended but isn't a GA4 recommended event name")
        if "custom" in ev["type"] or not ev["type"]:
            if name in RECOMMENDED_EVENTS:
                rep.warn(f"Event `{name}` is a GA4 recommended event; set Type to Recommended and use its prescribed parameters")
            else:
                hint = ALIASES.get(name) or next(iter(difflib.get_close_matches(name, RECOMMENDED_EVENTS, 1, 0.8)), None)
                if hint:
                    rep.warn(f"Custom event `{name}` looks like recommended event `{hint}`; use the recommended name if the meaning matches")
        if not ev["type"]:
            rep.warn(f"Event `{name}`: Type is empty (Automatic, Enhanced measurement, Recommended or Custom)")
        if name in {"purchase", "refund"} and "transaction_id" not in ev["params"]:
            rep.error(f"Event `{name}` requires `transaction_id`")
        if name == "search" and "search_term" not in ev["params"]:
            rep.error("Event `search` requires `search_term`")
        if "value" in ev["params"] and "currency" not in ev["params"]:
            rep.error(f"Event `{name}` sends `value` without `currency`")
        ecommerce = {"add_payment_info", "add_shipping_info", "add_to_cart", "add_to_wishlist",
                     "begin_checkout", "purchase", "refund", "remove_from_cart", "select_item",
                     "view_cart", "view_item", "view_item_list"}
        if name in ecommerce and "items" not in ev["params"] and name != "refund":
            rep.warn(f"Ecommerce event `{name}` should send an `items` array")

    # ---- parameters
    for name, p in params.items():
        check_name(rep, "Parameter", name, 40)
        if name.startswith(RESERVED_PARAM_PREFIXES):
            rep.error(f"Parameter `{name}`: reserved prefix")
        if name in RESERVED_PARAMS and p["definition"]:
            rep.error(f"Parameter `{name}` is reserved and can't be registered as a custom definition")
        if PII_RE.search(name):
            rep.error(f"Parameter `{name}` looks like PII; GA4 must not receive personal data")
        for ev in p["events"]:
            if ev not in events:
                rep.warn(f"Parameter `{name}` is associated with `{ev}`, which isn't in the Event Dictionary")

    # parameters per event: union of dictionary column and parameter-table associations
    per_event = {n: set(e["params"]) for n, e in events.items()}
    for pname, p in params.items():
        targets = events.keys() if p["all"] else p["events"]
        for ev in targets:
            if ev in per_event:
                per_event[ev].add(pname)
    checked_undefined = set()
    for ev, ps in per_event.items():
        if len(ps) > 25:
            rep.error(f"Event `{ev}` has {len(ps)} parameters; GA4 allows 25 per event")
        for pname in sorted(ps):
            if pname in params:
                continue
            if pname not in STANDARD_PARAMS:
                rep.warn(f"Parameter `{pname}` (used by `{ev}`) isn't defined in the Event Parameters table")
            if pname in checked_undefined:
                continue
            checked_undefined.add(pname)
            check_name(rep, "Parameter", pname, 40)
            if pname.startswith(RESERVED_PARAM_PREFIXES):
                rep.error(f"Parameter `{pname}`: reserved prefix")
            if PII_RE.search(pname):
                rep.error(f"Parameter `{pname}` (used by `{ev}`) looks like PII")
    used = set().union(*per_event.values()) if per_event else set()
    for pname, p in params.items():
        if pname not in used and not p["all"] and not p["events"]:
            rep.warn(f"Parameter `{pname}` isn't used by any event")

    # ---- user and organization properties
    up_count = 0
    for name, registered in user_props.items():
        check_name(rep, "User property", name, 24)
        if name.startswith(RESERVED_PARAM_PREFIXES):
            rep.error(f"User property `{name}`: reserved prefix")
        if name in RESERVED_USER_PROPS:
            rep.error(f"User property `{name}` is reserved by GA4" + ("; use the User-ID feature for user IDs" if "id" in name else ""))
        if PII_RE.search(name):
            rep.error(f"User property `{name}` looks like PII")
        up_count += 1
    org_as_user = org_as_user_reg = org_as_param = 0
    for name, (sent, registered) in org_props.items():
        if "user" in sent:
            check_name(rep, "Organization property (user property)", name, 24)
            if name in user_props:
                continue
            org_as_user += 1
            org_as_user_reg += 1 if registered else 0
        else:
            check_name(rep, "Organization property (parameter)", name, 40)
            if name not in params and registered:
                org_as_param += 1
        if name.startswith(RESERVED_PARAM_PREFIXES) or name in RESERVED_USER_PROPS:
            rep.error(f"Organization property `{name}` uses a reserved name or prefix")
    total_user_props = up_count + org_as_user
    if total_user_props > 25:
        rep.error(f"{total_user_props} user properties; GA4 collects at most 25 per property")

    for name, d in item_params.items():
        check_name(rep, "Item parameter", name, 40)
        if name in BUILTIN_ITEM_PARAMS and d:
            rep.warn(f"Item parameter `{name}` is built-in; it needs no custom definition")

    # ---- budgets
    usage = defaultdict(int)
    for p in params.values():
        if p["definition"]:
            usage[p["definition"]] += 1
    usage["event_dims"] += org_as_param
    usage["user_dims"] += sum(1 for r in user_props.values() if r) + org_as_user_reg
    usage["item_dims"] += sum(1 for d in item_params.values() if d == "item_dims")
    keys = key_event_rows | {n for n, e in events.items() if e["key"]}
    usage["key_events"] = len(keys)
    for k, label in (("event_dims", "event-scoped dimensions"), ("metrics", "custom metrics"),
                     ("user_dims", "user-scoped dimensions"), ("item_dims", "item-scoped dimensions"),
                     ("key_events", "key events")):
        if usage[k] > limits[k]:
            rep.error(f"{usage[k]} {label}; property limit is {limits[k]}")
    if usage["event_dims"] > limits["event_dims"] * 0.5:
        rep.warn(f"Plan uses {usage['event_dims']}/{limits['event_dims']} event-scoped dimensions; leave room for the rest of the property")
    if len(keys) > 5:
        rep.warn(f"{len(keys)} key events; usually 1-5 real outcomes is right, keep micro-conversions as normal events")
    if events and not keys:
        rep.warn("No key events marked")
    for k in key_event_rows - set(events):
        rep.warn(f"Key event `{k}` isn't in the Event Dictionary")
    for k in {n for n, e in events.items() if e["key"]} - key_event_rows:
        if key_event_rows:
            rep.warn(f"`{k}` is marked as key event in the dictionary but missing from the Key events table")

    n_events = len(events)
    if n_events and not 10 <= n_events <= 30:
        rep.warn(f"{n_events} events in the dictionary; 10-30 is the usual range for a page or flow")
    if CLOSING not in text:
        rep.warn("Closing reminder is missing (keep it verbatim in English)")

    # ---- report
    types = defaultdict(int)
    for e in events.values():
        t = e["type"]
        key = ("enhanced/automatic" if any(x in t for x in ("enhanced", "automatic"))
               else "recommended" if "recommended" in t else "custom" if "custom" in t else "untyped")
        types[key] += 1
    print(f"Plan: {args.plan}")
    print(f"Events: {n_events} ({', '.join(f'{v} {k}' for k, v in sorted(types.items())) or 'none'})")
    print(f"Parameters defined: {len(params)} | User properties: {total_user_props} | Item parameters: {len(item_params)}")
    print(f"Custom definitions: event-scoped dims {usage['event_dims']}/{limits['event_dims']}, metrics {usage['metrics']}/{limits['metrics']}, "
          f"user-scoped dims {usage['user_dims']}/{limits['user_dims']}, item-scoped dims {usage['item_dims']}/{limits['item_dims']}")
    print(f"Key events: {len(keys)}/{limits['key_events']} {sorted(keys) if keys else ''}")
    print()
    for e in rep.errors:
        print(f"ERROR   {e}")
    for w in rep.warnings:
        print(f"WARNING {w}")
    if not rep.errors and not rep.warnings:
        print("OK: no issues found")
    print(f"\n{len(rep.errors)} error(s), {len(rep.warnings)} warning(s)")
    sys.exit(1 if rep.errors else 0)


if __name__ == "__main__":
    main()

"""
FORGE design system — reusable component layer.

This module contains Python helpers that render the shared UI
primitives (application shell / sidebar, page headers, KPI cards,
activity rows, empty states, etc.) on top of the CSS defined in
styles.py. Centralizing these here means individual pages don't need
to hand-roll their own HTML/CSS.

Nothing in this file touches Firebase, authentication, or any
service-layer logic — it is presentation only.
"""

import streamlit as st


# ================================================================
# CONTAINER KEYS
# ----------------------------------------------------------------
# Cards and panels are real Streamlit containers (st.container with
# a key), NOT <div>s opened in one st.markdown() call and closed in
# another. Each st.markdown() call renders as its own isolated DOM
# element, so a div opened in one call can never wrap widgets that
# come after it — it just renders as an empty box. A keyed container
# gets a stable "st-key-<key>" class that styles.py targets instead.
#
# Container keys must be unique within a run, but must also be the
# same from one rerun to the next (a changing key would remount the
# widgets inside it, e.g. dropping focus from a number input mid-
# edit). So keys come from a per-run counter that app.py resets at
# the top of every run via reset_container_keys().
# ================================================================

_KEY_STATE = "_forge_container_seq"


def reset_container_keys():
    st.session_state[_KEY_STATE] = {}


def _next_key(prefix: str) -> str:
    seq = st.session_state.setdefault(_KEY_STATE, {})
    seq[prefix] = seq.get(prefix, 0) + 1
    return f"{prefix}-{seq[prefix]}"


# ================================================================
# ICONS
# ----------------------------------------------------------------
# A small, consistent set of line icons (20x20, stroke-based) used
# throughout custom HTML components (KPI cards, activity rows, empty
# states, section headings). Real Streamlit widgets (st.button in the
# sidebar, etc.) use Streamlit's built-in Material Symbols via the
# `icon=":material/..."` parameter instead — both are visually a thin
# outline style, so they read as one consistent icon system.
# ================================================================

_ICON_SVGS = {
    "flame": '<path d="M12 2c1 3-2 4-2 7a3 3 0 1 0 6 0c0-1-.5-2-1-2 1 4-1 6-3 6a4 4 0 0 1-4-4c0-4 4-5 4-9Z"/>',
    "dumbbell": '<path d="M6.5 6.5 4 4M17.5 17.5 20 20M2 8l3 3M22 16l-3-3M5 12h1M18 12h1"/><rect x="6" y="9" width="3" height="6" rx="1"/><rect x="15" y="9" width="3" height="6" rx="1"/><path d="M9 12h6"/>',
    "scale": '<path d="M12 3v2M8 5h8M12 5 5 19h14L12 5Z"/><circle cx="12" cy="14" r="2.5"/>',
    "target": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 9.5h17M8 3v3M16 3v3"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "chart": '<path d="M4 20V10M11 20V4M18 20v-7"/><path d="M2.5 20.5h19"/>',
    "bolt": '<path d="M12 2 4 13h6l-1 9 9-12h-6l1-8Z"/>',
    "check": '<path d="M4.5 12.5 9 17l10.5-10.5"/>',
    "inbox": '<path d="M3.5 12.5h5l1.5 3h4l1.5-3h5"/><path d="M4 12.5 5.5 5A2 2 0 0 1 7.5 3.5h9A2 2 0 0 1 18.5 5l1.5 7.5v5A1.5 1.5 0 0 1 18.5 19h-13A1.5 1.5 0 0 1 4 17.5v-5Z"/>',
    "arrow-right": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "droplet": '<path d="M12 3.5c3 4 6.5 7.8 6.5 11.5a6.5 6.5 0 1 1-13 0c0-3.7 3.5-7.5 6.5-11.5Z"/>',
    "utensils": '<path d="M6.5 2.5v7.5a2 2 0 0 0 4 0V2.5M8.5 10v11.5M17.5 2.5c-1.5 0-2.5 2-2.5 5.5S16 13 17.5 13v10.5"/>',
    "trend-up": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "filter": '<path d="M3.5 5h17M6.5 12h11M10 19h4"/>',
    "bot": '<rect x="4" y="8" width="16" height="11" rx="3"/><path d="M12 8V4M9 4h6"/><circle cx="9" cy="13.5" r="1.2"/><circle cx="15" cy="13.5" r="1.2"/><path d="M8 18v2M16 18v2"/>',
    "play": '<path d="M6 4.5v15l14-7.5-14-7.5Z"/>',
    "pause": '<rect x="6" y="4.5" width="4" height="15" rx="1"/><rect x="14" y="4.5" width="4" height="15" rx="1"/>',
    "reset": '<path d="M4 12a8 8 0 1 1 2.6 5.9"/><path d="M4 17v-4h4"/>',
    "user": '<circle cx="12" cy="8" r="3.2"/><path d="M5 20c0-3.5 3-6 7-6s7 2.5 7 6"/>',
    "bell": '<path d="M6 16v-5a6 6 0 1 1 12 0v5l1.5 2.5h-15L6 16Z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
}


def icon(name: str, size: int = 18, color: str = "currentColor", stroke_width: float = 1.75) -> str:
    """Return an inline SVG string for a given icon name."""
    body = _ICON_SVGS.get(name, "")
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" '
        f'stroke-linejoin="round" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
    )


# ================================================================
# BUTTON VARIANTS
# ----------------------------------------------------------------
# Streamlit's st.button only has "primary"/"secondary"/"tertiary"
# kinds — no destructive/ghost variant. Both helpers wrap a normal
# st.button() in a keyed st.container(), which Streamlit renders
# with a stable "st-key-<key>" class (see styles.py) so the two
# variants can get their own visual treatment without needing a
# custom widget.
# ================================================================

def danger_button(label: str, key: str, material_icon: str = ":material/delete_outline:",
                   use_container_width: bool = True) -> bool:
    """A destructive-action button (Remove/Delete) with a quiet
    default look that turns red on hover/focus, rather than being
    loud all the time. Returns True if clicked, same as st.button."""
    with st.container(key=f"forge-danger-{key}"):
        return st.button(
            label,
            key=key,
            icon=material_icon,
            use_container_width=use_container_width,
        )


def ghost_button(label: str, key: str, material_icon: str = None,
                  use_container_width: bool = True) -> bool:
    """A quiet, low-emphasis text-style action (e.g. an inline
    'view all' link) — smaller and borderless compared to a normal
    secondary button. Returns True if clicked, same as st.button."""
    with st.container(key=f"forge-ghost-{key}"):
        return st.button(
            label,
            key=key,
            icon=material_icon,
            use_container_width=use_container_width,
        )


# ================================================================
# APPLICATION SHELL / SIDEBAR NAVIGATION
# ================================================================

NAV_STRUCTURE = [
    ("OVERVIEW", [
        ("Dashboard", "dashboard", ":material/space_dashboard:"),
    ]),
    ("TRACK", [
        ("Workout", "workout", ":material/fitness_center:"),
        ("Nutrition", "diet", ":material/restaurant:"),
        ("Weight", "weight", ":material/monitor_weight:"),
        ("History", "history", ":material/history:"),
    ]),
    ("INSIGHTS", [
        ("Analytics", "analytics", ":material/bar_chart:"),
        ("AI Coach", "coach", ":material/smart_toy:"),
    ]),
    ("TOOLS", [
        ("Rest Timer", "timer", ":material/timer:"),
        ("Settings", "settings", ":material/settings:"),
    ]),
]


def _initials(name: str) -> str:
    name = (name or "").strip()
    if not name:
        return "U"
    parts = name.split()
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def render_sidebar(active_page: str):
    """
    Render the persistent FORGE application shell / navigation sidebar.

    This only renders navigation chrome. It reads st.session_state.page
    to know which item is active, and writes st.session_state.page /
    triggers st.rerun() on click — the exact same session-state driven
    routing app.py already used, just moved out of giant dashboard
    cards and into a real sidebar.
    """
    with st.sidebar:
        st.markdown(
            f"""
            <div class="forge-sidebar-logo">
                <div class="forge-mark">{icon("bolt", size=16, color="#14161A")}</div>
                <div>
                    <div class="forge-sidebar-logo-text">FORGE</div>
                    <div class="forge-sidebar-logo-tag">4.0</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        for section_label, items in NAV_STRUCTURE:
            st.markdown(
                f'<div class="forge-nav-section-label">{section_label}</div>',
                unsafe_allow_html=True,
            )
            for label, page_key, mat_icon in items:
                is_active = active_page == page_key
                if st.button(
                    label,
                    key=f"nav_{page_key}",
                    icon=mat_icon,
                    use_container_width=True,
                    type="primary" if is_active else "secondary",
                ):
                    st.session_state.page = page_key
                    st.rerun()

        # Push profile/logout to the bottom of the sidebar
        st.markdown('<div class="forge-sidebar-spacer"></div>', unsafe_allow_html=True)
        st.markdown('<div class="forge-sidebar-divider"></div>', unsafe_allow_html=True)

        name = st.session_state.get("user_name", "User")
        st.markdown(
            f"""
            <div class="forge-sidebar-profile">
                <div class="forge-avatar">{_initials(name)}</div>
                <div>
                    <div class="forge-profile-name">{name or "User"}</div>
                    <div class="forge-profile-sub">View profile</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button(
            "Profile",
            key="nav_profile",
            icon=":material/account_circle:",
            use_container_width=True,
            type="primary" if active_page == "profile" else "secondary",
        ):
            st.session_state.page = "profile"
            st.rerun()

        with st.container(key="forge-quiet-logout"):
            if st.button(
                "Logout",
                key="nav_logout",
                icon=":material/logout:",
                use_container_width=True,
            ):
                st.session_state.logged_in = False
                st.session_state.user_id = None
                st.session_state.user_name = ""
                st.session_state.page = "login"
                st.rerun()


def hide_sidebar():
    """Used on login/signup screens, where no navigation should be shown."""
    st.markdown(
        """
        <style>
        section[data-testid="stSidebar"]{ display:none; }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ================================================================
# AUTH BRANDING (shared between login and signup)
# ================================================================

def auth_brand(tagline: str):
    st.markdown(
        f"""
        <div class="forge-auth-wrap">
            <div class="forge-auth-brand">
                <div class="forge-mark">{icon("bolt", size=20, color="#14161A")}</div>
                <div class="forge-auth-brand-text">FORGE 4.0</div>
            </div>
            <p class="forge-auth-tagline">{tagline}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ================================================================
# PAGE HEADER
# ================================================================

def page_header(title: str, subtitle: str = ""):
    sub_html = f'<p class="forge-page-subtitle">{subtitle}</p>' if subtitle else ""
    st.markdown(
        f"""
        <div class="forge-page-header">
            <h1 class="forge-page-title">{title}</h1>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_heading(text: str, icon_name: str = None, subtitle: str = None):
    icon_html = icon(icon_name, size=16) if icon_name else ""
    heading_class = "forge-section-heading has-subtitle" if subtitle else "forge-section-heading"
    st.markdown(
        f'<div class="{heading_class}">{icon_html}<span>{text}</span></div>',
        unsafe_allow_html=True,
    )
    if subtitle:
        st.markdown(
            f'<p class="forge-section-subtitle">{subtitle}</p>',
            unsafe_allow_html=True,
        )


# ================================================================
# KPI ROW
# ================================================================

def _kpi_card_html(icon_name, label, value, delta=None, delta_direction=None):
    """Markup for one KPI card, built as a single line with no blank
    lines or indentation — the markdown parser would otherwise end the
    HTML block at a blank line and render what follows as a code block."""
    delta_html = ""
    if delta:
        direction_class = (
            "is-positive" if delta_direction == "up"
            else "is-negative" if delta_direction == "down"
            else ""
        )
        delta_html = f'<div class="forge-kpi-delta {direction_class}">{delta}</div>'

    return (
        '<div class="forge-kpi-card">'
        f'<div class="forge-kpi-icon">{icon(icon_name, size=18)}</div>'
        '<div class="forge-kpi-text">'
        f'<div class="forge-kpi-value">{value}</div>'
        f'<div class="forge-kpi-label">{label}</div>{delta_html}'
        '</div></div>'
    )


def kpi_card(icon_name: str, label: str, value, delta: str = None, delta_direction: str = None):
    """
    delta: optional short text shown under the label (e.g. "+2.1 kg").
    delta_direction: "up" | "down" | None — controls the delta's color
    (success/danger/neutral). Both are opt-in; omitting them renders
    exactly as before, so no existing call site needs to change.
    """
    st.markdown(
        _kpi_card_html(icon_name, label, value, delta, delta_direction),
        unsafe_allow_html=True,
    )


def kpi_row(items):
    """
    items: list of (icon_name, label, value) tuples, OR
    (icon_name, label, value, delta) 4-tuples, OR
    (icon_name, label, value, delta, delta_direction) 5-tuples.
    Shorter tuples keep working exactly as before.

    Rendered as one CSS grid in a single markdown call (not st.columns):
    the grid sizes itself from the width of its own container, so it
    goes from N across to 2 across to 1 across as the space available
    shrinks — regardless of whether the sidebar is open — instead of
    squeezing every card into a sliver. See .forge-kpi-grid in styles.py.
    """
    if not items:
        return
    cards = "".join(_kpi_card_html(*item) for item in items)
    cols = min(len(items), 4)
    st.markdown(
        f'<div class="forge-kpi-grid-wrap">'
        f'<div class="forge-kpi-grid" style="--kpi-cols:{cols}">{cards}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# ================================================================
# ACTIVITY LIST
# ================================================================

def activity_row(icon_name: str, title: str, meta: str):
    st.markdown(
        f"""
        <div class="forge-activity-row">
            <div class="forge-activity-icon">{icon(icon_name, size=16)}</div>
            <div class="forge-activity-text">
                <div class="forge-activity-title">{title}</div>
                <div class="forge-activity-meta">{meta}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def empty_state(icon_name: str, title: str, subtitle: str = ""):
    sub_html = f'<div class="forge-empty-state-sub">{subtitle}</div>' if subtitle else ""
    st.markdown(
        f"""
        <div class="forge-empty-state">
            <div class="forge-empty-state-icon">{icon(icon_name, size=24)}</div>
            <div class="forge-empty-state-title">{title}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


# ================================================================
# ENTRY CARD — used for logged history items (workout sessions,
# diet entries, etc.). Introduced in Phase 2, shared by any page
# that needs to list saved records.
# ================================================================

class _KeyedContainer:
    """Base for context managers that render a real, keyed Streamlit
    container (see CONTAINER KEYS above). Subclasses set `prefix`;
    styles.py styles the resulting 'st-key-<prefix>-<n>' class."""

    prefix = ""

    def __enter__(self):
        self._container = st.container(key=_next_key(self.prefix))
        self._container.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        return self._container.__exit__(exc_type, exc_val, exc_tb)


class entry_card(_KeyedContainer):
    """Usage: with entry_card(): ... renders a bordered list-item card."""

    prefix = "forge-card"


class entry_body(_KeyedContainer):
    """Usage: with entry_body(): ... inside an entry_card — the
    divider-separated detail section below the card's header row."""

    prefix = "forge-cardbody"


def entry_card_header(icon_name: str, title: str, subtitle: str, delete_key: str = None):
    """
    Renders an icon + title/subtitle row, with an optional delete
    button aligned to the right. Returns True if the delete button
    was clicked this run (so the caller can invoke its own delete
    service function — this component never touches data itself).
    """
    if delete_key:
        col_main, col_action = st.columns([6, 1])
    else:
        col_main = st.container()
        col_action = None

    with col_main:
        st.markdown(
            f"""
            <div class="forge-entry-header">
                <div class="forge-entry-icon">{icon(icon_name, size=16)}</div>
                <div class="forge-entry-text">
                    <div class="forge-entry-title">{title}</div>
                    <div class="forge-entry-subtitle">{subtitle}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    deleted = False
    if col_action is not None:
        with col_action:
            deleted = danger_button("", delete_key, use_container_width=True)

    return deleted


def entry_line(label: str, value: str):
    """A single compact label/value line inside an entry_card body."""
    st.markdown(
        f'<div class="forge-entry-line"><strong>{label}:</strong> {value}</div>',
        unsafe_allow_html=True,
    )


def entry_notes(text: str):
    st.markdown(f'<div class="forge-entry-notes">{text}</div>', unsafe_allow_html=True)


# ================================================================
# TIMESTAMP FORMATTING
# ----------------------------------------------------------------
# Shared helper for turning a Firestore/python datetime into a
# friendly ("Today" / "Yesterday" / "DD Mon YYYY", "HH:MM AM/PM")
# pair. Mirrors the India-timezone convention already used by
# dashboard.py's recent-activity list, so timestamps read
# consistently across the whole app. Presentation-only — never
# touches the underlying data.
# ================================================================

def format_timestamp(created_at):
    from datetime import datetime, timedelta, timezone
    try:
        from zoneinfo import ZoneInfo
        tz = ZoneInfo("Asia/Kolkata")
    except Exception:
        tz = timezone.utc

    if not created_at or not hasattr(created_at, "astimezone"):
        return "", ""

    try:
        if created_at.tzinfo is None:
            created_at = created_at.replace(tzinfo=timezone.utc)

        local_time = created_at.astimezone(tz)
        today = datetime.now(tz).date()
        entry_date = local_time.date()

        if entry_date == today:
            date_str = "Today"
        elif entry_date == (today - timedelta(days=1)):
            date_str = "Yesterday"
        else:
            date_str = local_time.strftime("%d %b %Y")

        time_str = local_time.strftime("%I:%M %p")
        return date_str, time_str

    except Exception:
        return "", ""


def format_datetime_label(created_at):
    """Combined 'Today • 6:30 PM' style label for a subtitle line."""
    date_str, time_str = format_timestamp(created_at)
    if date_str and time_str:
        return f"{date_str} &nbsp;•&nbsp; {time_str}"
    return date_str or "Date unavailable"


# ================================================================
# BAR CHART
# ----------------------------------------------------------------
# Renders the same compact bar-chart pattern first used on the
# dashboard's "This Week" panel (CSS already defined in styles.py:
# .forge-bars / .forge-bar-col / .forge-bar / .forge-bar-label).
# Reused here so other pages (e.g. Analytics) don't duplicate it.
# ================================================================

def bar_chart(values, labels, highlight_index=None):
    """
    values: list of numbers (bar heights, relative to each other)
    labels: list of short strings shown under each bar
    highlight_index: optional index to render in the accent color
    """
    if not values:
        return

    max_val = max(values) if max(values) else 1
    min_val = min(values)
    span = (max_val - min_val) or 1

    bars_html = '<div class="forge-bars">'
    for i, (val, label) in enumerate(zip(values, labels)):
        height_pct = int(((val - min_val) / span) * 80) + 15
        active_class = "is-active" if i == highlight_index else ""
        bars_html += (
            '<div class="forge-bar-col">'
            f'<div class="forge-bar {active_class}" style="height:{height_pct}%;"></div>'
            f'<div class="forge-bar-label">{label}</div>'
            '</div>'
        )
    bars_html += '</div>'
    st.markdown(bars_html, unsafe_allow_html=True)


# ================================================================
# TIMER DISPLAY
# ----------------------------------------------------------------
# Large centered readout shared by the Rest Timer, Stopwatch and
# Clock views. This is the one place the design system intentionally
# allows a large type size (see styles.py .forge-timer-value).
# ================================================================

def timer_display(label: str, value: str, is_running: bool = False, sub: str = ""):
    running_class = "is-running" if is_running else ""
    sub_html = f'<div class="forge-timer-sub">{sub}</div>' if sub else ""
    st.markdown(
        f"""
        <div class="forge-timer-display">
            <div class="forge-timer-label">{label}</div>
            <div class="forge-timer-value {running_class}">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def status_badge(text: str):
    st.markdown(f'<span class="forge-badge-neutral">{text}</span>', unsafe_allow_html=True)


# ================================================================
# FEEDBACK — loading / success notifications
# ----------------------------------------------------------------
# Two small, shared wrappers so every page shows loading and
# "about to rerun" success feedback the same way, rather than each
# page reaching for st.spinner()/st.success() with its own wording
# and (in st.success()'s case) hitting the same recurring issue:
# a st.success() call placed right before st.rerun() gets cleared
# by the rerun before most users perceive it. st.toast() is built
# for exactly this situation — it's designed to survive an
# immediately-following rerun and shows as a small, deliberately
# transient notification instead of a persistent inline banner.
# This changes nothing about *when* saves/deletes happen or what
# data they touch — only which widget communicates the result.
# ================================================================

def loading(label: str = "Loading..."):
    """Thin wrapper around st.spinner for consistent wording/behavior
    across pages. Usage: with loading("Loading dashboard..."): ..."""
    return st.spinner(label)


def toast_success(message: str, material_icon: str = ":material/check_circle:"):
    st.toast(message, icon=material_icon)


def toast_info(message: str, material_icon: str = ":material/info:"):
    st.toast(message, icon=material_icon)


# ================================================================
# PROFILE HERO
# ----------------------------------------------------------------
# Avatar + name + subtitle header used at the top of the Profile
# page. Kept generic enough to reuse anywhere a "who is this" header
# is needed.
# ================================================================

def profile_hero(name: str, subtitle: str):
    st.markdown(
        f"""
        <div class="forge-profile-hero">
            <div class="forge-avatar forge-avatar-lg">{_initials(name)}</div>
            <div class="forge-profile-hero-text">
                <div class="forge-profile-hero-name">{name or "User"}</div>
                <div class="forge-profile-hero-sub">{subtitle}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ================================================================
# PANEL WRAPPER (context manager)
# ================================================================

class panel(_KeyedContainer):
    """Usage: with panel(): ... renders a bordered surface container."""

    prefix = "forge-panel"

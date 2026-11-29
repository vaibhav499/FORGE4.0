import streamlit as st


# ================================================================
# FORGE DESIGN SYSTEM
# ----------------------------------------------------------------
# Central source of truth for color, type, spacing and component
# styling across the whole application. Pages should reuse the
# classes defined here (and the helpers in components.py) instead
# of writing their own inline CSS.
#
# PHASE 6 / TASK 4 NOTE:
# The legacy `.main-title` / `.sub-title` / `.glass` / `.kpi` /
# `.label` classes from the original Streamlit template have been
# removed here — every page was migrated to page_header()/kpi_row()/
# the panel pattern across Phases 1-5, and a repo-wide search
# confirmed none of them are referenced anywhere anymore.
# ================================================================

def load_css():
    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

    /* ============================================================
       DESIGN TOKENS
       ============================================================ */
    :root{
        /* Surfaces */
        --forge-bg:            #0A0E16;
        --forge-bg-elevated:   #0D121C;
        --forge-surface:       #131826;
        --forge-surface-2:     #171D2C;
        --forge-surface-hover: #1B2233;

        /* Borders */
        --forge-border:        rgba(255,255,255,0.08);
        --forge-border-strong: rgba(255,255,255,0.16);

        /* Brand */
        --forge-yellow:       #FFC300;
        --forge-yellow-hover: #E6B000;
        --forge-yellow-dim:   rgba(255,195,0,0.12);
        --forge-yellow-border:rgba(255,195,0,0.35);

        /* Text */
        --forge-text:           #F4F5F7;
        --forge-text-secondary: #9AA3B2;
        --forge-text-tertiary:  #6B7280;

        /* Status */
        --forge-success: #22C55E;
        --forge-danger:  #EF4444;
        --forge-danger-dim: rgba(239,68,68,0.10);
        --forge-warning: #F59E0B;

        /* Text/icon color used on top of the yellow accent (primary
           button labels, the icon inside the yellow brand mark) */
        --forge-on-accent: #14161A;

        /* Radius */
        --forge-radius-sm: 8px;
        --forge-radius-md: 12px;
        --forge-radius-lg: 16px;

        /* Spacing */
        --forge-space-1: 4px;
        --forge-space-2: 8px;
        --forge-space-3: 12px;
        --forge-space-4: 16px;
        --forge-space-5: 24px;
        --forge-space-6: 32px;
        --forge-space-7: 48px;

        /* Shadow (minimal, controlled) */
        --forge-shadow-sm: 0 1px 2px rgba(0,0,0,0.35);
        --forge-shadow-md: 0 4px 16px rgba(0,0,0,0.35);
    }

    /* ============================================================
       BASE
       ============================================================ */
    html, body, [class*="css"]{
        font-family:'Poppins',sans-serif;
    }

    .stApp{
        background: var(--forge-bg);
        color: var(--forge-text);
    }

    /* Streamlit chrome cleanup — keep the header itself intact so the
       sidebar collapse/expand control still works on small screens;
       only hide the hamburger menu, toolbar actions and footer. */
    #MainMenu{ visibility:hidden; }
    footer{ visibility:hidden; }
    [data-testid="stToolbarActions"]{ display:none; }
    /* The header's test id differs between Streamlit versions
       (stHeader in current releases, stAppHeader in some earlier
       ones); both are listed. It was white on the dark theme because
       this rule previously only named stAppHeader. The header itself
       is kept (transparent, not hidden) because it also holds the
       sidebar collapse/expand control. Only the Deploy button is
       removed — it is a developer-mode control, not an app control. */
    header[data-testid="stHeader"],
    header[data-testid="stAppHeader"]{
        background: transparent !important;
        box-shadow: none !important;
    }

    [data-testid="stAppDeployButton"]{ display:none !important; }

    /* Streamlit auto-generates a page list from the pages/ folder.
       FORGE has its own complete navigation (render_sidebar) built on
       st.session_state.page, so the native list is a duplicate. This
       hides only the rendered list — every page file, the router in
       app.py and the session-state navigation are untouched. */
    [data-testid="stSidebarNav"],
    [data-testid="stSidebarNavSeparator"]{
        display:none !important;
    }

    .block-container{
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    ::selection{ background: var(--forge-yellow-dim); }

    /* Scrollbar (subtle, not flashy) */
    ::-webkit-scrollbar{ width:8px; height:8px; }
    ::-webkit-scrollbar-track{ background:transparent; }
    ::-webkit-scrollbar-thumb{ background: var(--forge-surface-2); border-radius: 8px; }
    ::-webkit-scrollbar-thumb:hover{ background: var(--forge-surface-hover); }

    /* ============================================================
       REDUCED MOTION
       ----------------------------------------------------------------
       Every micro-interaction added in this pass (button press/hover,
       card hover elevation, input focus transitions, etc.) is a CSS
       transition/transform, never a JS animation — so a single,
       broad override here is enough to effectively turn them off
       for anyone whose OS/browser requests reduced motion, without
       needing to touch each individual rule.
       ============================================================ */
    @media (prefers-reduced-motion: reduce){
        *, *::before, *::after{
            transition-duration: 0.001ms !important;
            animation-duration: 0.001ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
        }

        .stButton>button:active,
        .stButton>button[kind="primary"]:hover,
        .stButton>button[kind="primary"]:active,
        .forge-kpi-card:hover,
        [class*="st-key-forge-card-"]:hover{
            transform: none !important;
        }
    }

    /* ============================================================
       SHARED SURFACE BASE
       ----------------------------------------------------------------
       Every "card" surface in the app is one of two tiers:
       compact (dense list items) or panel (larger section
       containers). Declaring the shared background/border/radius
       once here — instead of independently in each card class —
       removes duplication; each class below still owns its own
       padding/margin/etc., since those intentionally vary by
       component density.
       ============================================================ */
    .forge-kpi-card,
    [class*="st-key-forge-card-"]{
        background: var(--forge-surface);
        border: 1px solid var(--forge-border);
        border-radius: var(--forge-radius-md);
        box-shadow: var(--forge-shadow-sm);
    }

    /* The login/signup card is the middle column of the keyed
       "forge-auth-center" container (see auth.py) — styled directly,
       since a <div> opened in one st.markdown() call cannot wrap
       widgets rendered by later calls. */
    [class*="st-key-forge-panel-"],
    [class*="st-key-forge-auth-center"] [data-testid="stColumn"]:nth-child(2),
    .forge-chat-intro,
    .forge-profile-hero,
    .forge-timer-display{
        background: var(--forge-surface);
        border: 1px solid var(--forge-border);
        border-radius: var(--forge-radius-lg);
    }

    /* ============================================================
       BUTTONS
       ============================================================ */
    .stButton>button{
        width:100%;
        min-height:42px;
        height:auto;
        white-space: normal;
        border: 1px solid var(--forge-border);
        border-radius: var(--forge-radius-md);
        background: var(--forge-surface-2);
        color: var(--forge-text);
        font-size: 14px;
        font-weight: 600;
        transition: background-color .15s ease, border-color .15s ease,
                    color .15s ease, transform .12s ease, box-shadow .15s ease;
        box-shadow: none;
    }

    .stButton>button:hover{
        background: var(--forge-surface-hover);
        border-color: var(--forge-border-strong);
        color: var(--forge-text);
    }

    /* Restrained press feedback — a small scale-down, not a bounce */
    .stButton>button:active{
        transform: scale(0.98);
    }

    .stButton>button:focus:not(:active){
        outline: 2px solid var(--forge-yellow-border);
        outline-offset: 1px;
    }

    /* Primary (kind=primary) — used for the main CTA on a page and
       for the active item in the sidebar navigation. */
    .stButton>button[kind="primary"]{
        background: var(--forge-yellow);
        border: 1px solid var(--forge-yellow);
        color: var(--forge-on-accent);
    }

    .stButton>button[kind="primary"]:hover{
        background: var(--forge-yellow-hover);
        border-color: var(--forge-yellow-hover);
        color: var(--forge-on-accent);
        transform: translateY(-1px);
        box-shadow: var(--forge-shadow-sm);
    }

    .stButton>button[kind="primary"]:active{
        transform: scale(0.98);
        box-shadow: none;
    }

    /* ============================================================
       BUTTON VARIANTS — destructive & ghost
       ----------------------------------------------------------------
       Streamlit buttons only expose "primary"/"secondary"/"tertiary"
       kinds, so a distinct destructive/ghost treatment needs a
       different hook. st.container(key=...) emits a stable
       "st-key-<key>" class on its wrapper div (Streamlit ≥1.3x), so
       components.py's danger_button()/ghost_button() wrap their
       st.button() call in such a container and this CSS targets it
       via an attribute "contains" selector — robust across the
       per-instance unique suffix each button needs for its key.
       ============================================================ */
    [class*="st-key-forge-danger-"] button{
        background: transparent !important;
        border: 1px solid var(--forge-border) !important;
        color: var(--forge-text-tertiary) !important;
    }

    [class*="st-key-forge-danger-"] button:hover{
        background: var(--forge-danger-dim) !important;
        border-color: var(--forge-danger) !important;
        color: var(--forge-danger) !important;
    }

    [class*="st-key-forge-ghost-"] button{
        background: transparent !important;
        border: 1px solid transparent !important;
        color: var(--forge-yellow) !important;
        min-height: 34px !important;
        height: 34px !important;
        font-size: 13px !important;
    }

    [class*="st-key-forge-ghost-"] button:hover{
        background: var(--forge-yellow-dim) !important;
        border-color: transparent !important;
    }

    /* Sidebar logout — deliberately quieter than the nav/profile
       buttons above it (muted at rest, brightens only on hover),
       signaling "available but not a primary action" rather than
       competing visually with navigation. */
    [class*="st-key-forge-quiet-logout"] button{
        background: transparent !important;
        border: 1px solid var(--forge-border) !important;
        border-left: 3px solid transparent !important;
        color: var(--forge-text-tertiary) !important;
        height: 36px !important;
    }

    [class*="st-key-forge-quiet-logout"] button:hover{
        background: var(--forge-surface) !important;
        color: var(--forge-text) !important;
        border-color: var(--forge-border-strong) !important;
        border-left-color: var(--forge-border-strong) !important;
    }

    /* ============================================================
       INPUTS
       ============================================================ */
    .stTextInput>div>div>input,
    .stNumberInput input,
    .stTextArea textarea{
        border-radius: var(--forge-radius-md) !important;
        background: var(--forge-surface) !important;
        color: var(--forge-text) !important;
        border: 1px solid var(--forge-border) !important;
        font-size: 14px !important;
        transition: border-color .15s ease, box-shadow .15s ease !important;
    }

    /* Streamlit's default placeholder is a dark grey tuned for its
       light theme (about rgba(49,51,63,.6)), which is nearly invisible
       on these dark fields. Secondary text colour keeps it clearly
       lighter than typed text but readable. */
    input::placeholder,
    textarea::placeholder{
        color: var(--forge-text-secondary) !important;
        -webkit-text-fill-color: var(--forge-text-secondary) !important;
        opacity: 0.85 !important;
    }

    .stTextInput>div>div>input:focus,
    .stNumberInput input:focus,
    .stTextArea textarea:focus{
        border-color: var(--forge-yellow-border) !important;
        box-shadow: 0 0 0 1px var(--forge-yellow-border) !important;
    }

    /* st.selectbox / st.multiselect, closed state. In current
       Streamlit the visible box is the role="group" element inside
       [data-testid="stSelectbox"] (there is no data-baseweb="select"
       node any more, which is why the earlier selector never matched
       and the box kept Streamlit's default near-white fill). */
    [data-testid="stSelectbox"] [role="group"],
    [data-testid="stMultiSelect"] [role="group"]{
        background: var(--forge-surface) !important;
        border: 1px solid var(--forge-border) !important;
        border-radius: var(--forge-radius-md) !important;
        transition: border-color .15s ease, box-shadow .15s ease !important;
    }

    [data-testid="stSelectbox"] [role="group"]:hover,
    [data-testid="stMultiSelect"] [role="group"]:hover{
        border-color: var(--forge-border-strong) !important;
    }

    /* Focus: replaces Streamlit's default red focus border with the
       same yellow focus ring the text inputs use. */
    [data-testid="stSelectbox"] [role="group"]:focus-within,
    [data-testid="stMultiSelect"] [role="group"]:focus-within{
        border-color: var(--forge-yellow-border) !important;
        box-shadow: 0 0 0 1px var(--forge-yellow-border) !important;
    }

    [data-testid="stSelectbox"] input,
    [data-testid="stMultiSelect"] input{
        color: var(--forge-text) !important;
        -webkit-text-fill-color: var(--forge-text) !important;
    }

    /* Dropdown indicator / clear icons */
    [data-testid="stSelectbox"] [role="group"] svg,
    [data-testid="stMultiSelect"] [role="group"] svg{
        color: var(--forge-text-secondary) !important;
        fill: var(--forge-text-secondary) !important;
    }

    label, .stTextInput label, .stNumberInput label, .stSelectbox label{
        color: var(--forge-text-secondary) !important;
        font-size: 13px !important;
        font-weight: 500 !important;
    }

    /* st.date_input (not currently used by any page, styled here so
       the design system is ready if a future page needs it) */
    [data-testid="stDateInputField"]{
        background: var(--forge-surface) !important;
        color: var(--forge-text) !important;
        border: 1px solid var(--forge-border) !important;
        border-radius: var(--forge-radius-md) !important;
    }

    /* st.tabs */
    [data-testid="stTabs"] [data-baseweb="tab-list"]{
        border-bottom: 1px solid var(--forge-border) !important;
        gap: 4px;
    }

    [data-testid="stTabs"] button[role="tab"]{
        color: var(--forge-text-secondary) !important;
        font-size: 13.5px !important;
        font-weight: 500 !important;
        transition: color .15s ease !important;
    }

    [data-testid="stTabs"] button[role="tab"]:hover{
        color: var(--forge-text) !important;
    }

    [data-testid="stTabs"] button[role="tab"][aria-selected="true"]{
        color: var(--forge-yellow) !important;
    }

    [data-testid="stTabs"] [data-baseweb="tab-highlight"]{
        background-color: var(--forge-yellow) !important;
    }

    /* st.expander */
    [data-testid="stExpander"]{
        background: var(--forge-surface) !important;
        border: 1px solid var(--forge-border) !important;
        border-radius: var(--forge-radius-md) !important;
    }

    [data-testid="stExpander"] summary{
        color: var(--forge-text) !important;
        font-size: 14px !important;
        font-weight: 600 !important;
    }

    /* ============================================================
       SIDEBAR / APPLICATION SHELL
       ============================================================ */
    section[data-testid="stSidebar"]{
        background: var(--forge-bg-elevated);
        border-right: 1px solid var(--forge-border);
        min-width: 248px !important;
        max-width: 268px !important;
    }

    [data-testid="stSidebarContent"]{
        padding-top: 0;
    }

    [data-testid="stSidebarUserContent"]{
        display:flex;
        flex-direction:column;
        min-height: calc(100vh - 2rem);
        padding-top: 1.25rem;
    }

    .forge-sidebar-spacer{
        flex: 1 1 auto;
    }

    .forge-sidebar-logo{
        display:flex;
        align-items:center;
        gap:10px;
        padding: 0 4px 16px 4px;
        margin-bottom: 6px;
        border-bottom: 1px solid var(--forge-border);
    }

    .forge-mark{
        width: 30px;
        height: 30px;
        border-radius: 8px;
        background: var(--forge-yellow);
        display:flex;
        align-items:center;
        justify-content:center;
        flex-shrink:0;
    }

    .forge-sidebar-logo-text{
        font-size: 16px;
        font-weight: 700;
        color: var(--forge-text);
        letter-spacing: -0.01em;
        line-height: 1.1;
    }

    .forge-sidebar-logo-tag{
        font-size: 10px;
        color: var(--forge-text-tertiary);
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
    }

    .forge-nav-section-label{
        font-size: 11px;
        font-weight: 600;
        color: var(--forge-text-tertiary);
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin: 18px 4px 6px 4px;
        /* Streamlit markdown containers carry a negative bottom
           margin, so this label's own margin-bottom does not reliably
           keep it clear of the button below once the sidebar's flex
           gap is tightened; padding is part of the element's height
           and does. */
        padding-bottom: 12px;
    }

    /* Same visual treatment as the sidebar's section label, under
       its own name for use in main-page content (e.g. History's
       Today/Yesterday/date group headers) so the markup doesn't
       borrow a sidebar-specific class name for an unrelated purpose. */
    .forge-date-group-label{
        font-size: 11px;
        font-weight: 600;
        color: var(--forge-text-tertiary);
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin: 18px 4px 6px 4px;
    }

    /* Small secondary-color caption text, for one-off supporting
       lines (e.g. a short summary under a chart) that don't need
       their own bespoke class. */
    .forge-caption{
        color: var(--forge-text-secondary);
        font-size: 12.5px;
        margin-top: 12px;
    }

    section[data-testid="stSidebar"] .stButton{
        margin-bottom: 2px;
    }

    section[data-testid="stSidebar"] .stButton>button{
        justify-content:flex-start;
        text-align:left;
        min-height: 38px;
        height: 38px;
        white-space: nowrap;
        font-size: 13.5px;
        font-weight: 500;
        background: transparent;
        border: 1px solid transparent;
        border-left: 3px solid transparent;
        color: var(--forge-text-secondary);
        padding-left: 8px;
    }

    /* Each button's label/icon sit in an inner flex wrapper that is
       centred by default, so justify-content on the button alone
       never left-aligned them; the 1rem flex gap between sidebar
       elements was what made the nav items look widely spaced. */
    section[data-testid="stSidebar"] .stButton>button > div{
        justify-content: flex-start;
        width: 100%;
        gap: 10px;
    }

    section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] [data-testid="stVerticalBlock"]{
        gap: 0.2rem;
    }

    section[data-testid="stSidebar"] .stButton>button p{
        font-size: 13.5px;
        font-weight: 500;
    }

    section[data-testid="stSidebar"] .stButton>button:hover{
        background: var(--forge-surface);
        color: var(--forge-text);
        border-color: var(--forge-border);
        border-left-color: var(--forge-border);
    }

    /* Active page — a restrained accent bar on the left edge, plus a
       dim yellow tint, reads as "clearly active" without being a
       bright block of color. */
    section[data-testid="stSidebar"] .stButton>button[kind="primary"]{
        background: var(--forge-yellow-dim);
        border: 1px solid var(--forge-yellow-border);
        border-left: 3px solid var(--forge-yellow);
        color: var(--forge-yellow);
        font-weight: 600;
    }

    section[data-testid="stSidebar"] .stButton>button[kind="primary"]:hover{
        background: var(--forge-yellow-dim);
        color: var(--forge-yellow);
        border-left-color: var(--forge-yellow);
        transform: none;
        box-shadow: none;
    }

    .forge-sidebar-divider{
        height:1px;
        background: var(--forge-border);
        margin: 14px 4px 12px 4px;
    }

    .forge-sidebar-profile{
        display:flex;
        align-items:center;
        gap:10px;
        padding: 8px;
        margin-bottom: 6px;
        border-radius: var(--forge-radius-sm);
        background: var(--forge-surface);
    }

    .forge-avatar{
        width: 34px;
        height: 34px;
        border-radius: 50%;
        background: var(--forge-yellow-dim);
        border: 1px solid var(--forge-yellow-border);
        color: var(--forge-yellow);
        display:flex;
        align-items:center;
        justify-content:center;
        font-size: 13px;
        font-weight: 700;
        flex-shrink:0;
    }

    .forge-profile-name{
        font-size: 13.5px;
        font-weight: 600;
        color: var(--forge-text);
        line-height:1.2;
        white-space:nowrap;
        overflow:hidden;
        text-overflow:ellipsis;
        max-width: 150px;
    }

    .forge-profile-sub{
        font-size: 11.5px;
        color: var(--forge-text-tertiary);
    }

    /* ============================================================
       PAGE HEADER
       ============================================================ */
    .forge-page-header{
        margin-bottom: 28px;
    }

    .forge-page-title{
        font-size: 28px;
        font-weight: 700;
        color: var(--forge-text);
        letter-spacing: -0.02em;
        margin: 0 0 4px 0;
        line-height: 1.2;
    }

    .forge-page-subtitle{
        font-size: 14px;
        color: var(--forge-text-secondary);
        margin:0;
        font-weight: 400;
    }

    .forge-section-heading{
        display:flex;
        align-items:center;
        gap:8px;
        font-size: 16px;
        font-weight: 600;
        color: var(--forge-text);
        margin: 0 0 14px 0;
        letter-spacing: -0.01em;
    }

    .forge-section-heading.has-subtitle{
        margin-bottom: 4px;
    }

    .forge-section-subtitle{
        font-size: 12.5px;
        color: var(--forge-text-secondary);
        margin: 0 0 14px 26px;
        line-height: 1.5;
    }

    .forge-section-heading svg{
        color: var(--forge-yellow);
        flex-shrink:0;
    }

    /* ============================================================
       KPI ROW
       ============================================================ */
    .forge-kpi-card{
        padding: 16px 18px;
        display:flex;
        align-items:center;
        gap:12px;
        transition: border-color .15s ease, transform .15s ease, box-shadow .15s ease;
        height: 100%;
    }

    .forge-kpi-card:hover{
        border-color: var(--forge-border-strong);
        transform: translateY(-1px);
        box-shadow: var(--forge-shadow-md);
    }

    .forge-kpi-text{
        min-width: 0;
    }

    /* KPI row layout. One grid, sized by the width of its OWN
       container (not the viewport), so it adapts the same way whether
       or not the sidebar is open: N across on wide containers, then
       2 across, then 1 across. --kpi-cols is set inline by kpi_row()
       to the number of cards (max 4). This replaces st.columns, whose
       flex-basis (25% minus gap) left four ~130px cards on one row at
       600px and broke labels mid-word. */
    .forge-kpi-grid-wrap{
        container-type: inline-size;
    }

    .forge-kpi-grid{
        display: grid;
        grid-template-columns: repeat(var(--kpi-cols, 4), minmax(0, 1fr));
        gap: 16px;
    }

    @container (max-width: 600px){
        .forge-kpi-grid{
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }
    }

    @container (max-width: 300px){
        .forge-kpi-grid{
            grid-template-columns: minmax(0, 1fr);
        }
    }

    /* Browsers without container-query support fall back to the
       viewport width. */
    @supports not (container-type: inline-size){
        @media (max-width: 760px){
            .forge-kpi-grid{
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
        }
    }

    .forge-kpi-icon{
        width: 36px;
        height: 36px;
        border-radius: var(--forge-radius-sm);
        background: var(--forge-yellow-dim);
        display:flex;
        align-items:center;
        justify-content:center;
        color: var(--forge-yellow);
        flex-shrink:0;
    }

    .forge-kpi-icon svg{ width:18px; height:18px; }

    .forge-kpi-value{
        font-size: 22px;
        font-weight: 700;
        color: var(--forge-text);
        line-height:1.15;
        letter-spacing: -0.01em;
        overflow-wrap: break-word;
    }

    .forge-kpi-label{
        font-size: 11px;
        color: var(--forge-text-secondary);
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-top:2px;
    }

    .forge-kpi-delta{
        font-size: 11px;
        font-weight: 600;
        margin-top: 3px;
        color: var(--forge-text-tertiary);
    }

    .forge-kpi-delta.is-positive{ color: var(--forge-success); }
    .forge-kpi-delta.is-negative{ color: var(--forge-danger); }

    /* ============================================================
       PANELS
       ============================================================ */
    [class*="st-key-forge-panel-"]{
        padding: 20px;
        gap: 0.5rem;
    }

    .forge-panel-header{
        display:flex;
        align-items:center;
        justify-content:space-between;
        margin-bottom: 14px;
    }

    /* ============================================================
       ACTIVITY LIST
       ============================================================ */
    .forge-activity-row{
        display:flex;
        align-items:center;
        gap:12px;
        padding: 12px 4px;
        border-bottom: 1px solid var(--forge-border);
    }

    .forge-activity-row:last-child{
        border-bottom:none;
        padding-bottom:4px;
    }

    .forge-activity-icon{
        width:34px;
        height:34px;
        border-radius: var(--forge-radius-sm);
        background: var(--forge-surface-2);
        display:flex;
        align-items:center;
        justify-content:center;
        color: var(--forge-yellow);
        flex-shrink:0;
    }

    .forge-activity-icon svg{ width:16px; height:16px; }

    .forge-activity-text{
        min-width: 0;
    }

    .forge-activity-title{
        font-size: 14px;
        font-weight: 600;
        color: var(--forge-text);
        line-height:1.3;
        overflow-wrap: break-word;
    }

    .forge-activity-meta{
        font-size: 12px;
        color: var(--forge-text-secondary);
        margin-top:1px;
    }

    /* ============================================================
       EMPTY STATE
       ============================================================ */
    .forge-empty-state{
        text-align:center;
        padding: 32px 16px;
        color: var(--forge-text-secondary);
    }

    .forge-empty-state-icon{
        width: 52px;
        height: 52px;
        border-radius: 50%;
        background: var(--forge-surface-2);
        display:flex;
        align-items:center;
        justify-content:center;
        margin: 0 auto 12px auto;
    }

    .forge-empty-state-icon svg{
        color: var(--forge-text-tertiary);
        margin-bottom: 0;
    }

    .forge-empty-state-title{
        font-size: 14px;
        font-weight: 600;
        color: var(--forge-text);
        margin-bottom: 4px;
    }

    .forge-empty-state-sub{
        font-size: 12.5px;
        color: var(--forge-text-secondary);
    }

    /* ============================================================
       QUICK ACTIONS
       ============================================================ */
    .forge-quick-actions .stButton>button{
        height: 64px;
        flex-direction:column;
        gap:6px;
        font-size: 12.5px;
        font-weight: 600;
        background: var(--forge-surface);
        border: 1px solid var(--forge-border);
    }

    .forge-quick-actions .stButton>button:hover{
        border-color: var(--forge-yellow-border);
        background: var(--forge-surface-2);
    }

    /* ============================================================
       WEEKLY BAR CHART (dashboard progress panel)
       ============================================================ */
    .forge-bars{
        display:flex;
        align-items:flex-end;
        gap:8px;
        height:110px;
        padding-top: 6px;
    }

    .forge-bar-col{
        flex:1;
        display:flex;
        flex-direction:column;
        align-items:center;
        justify-content:flex-end;
        height:100%;
        gap:6px;
    }

    .forge-bar{
        width:100%;
        max-width:26px;
        border-radius: 4px 4px 0 0;
        background: var(--forge-surface-2);
        transition: background-color .15s ease;
    }

    .forge-bar.is-active{
        background: var(--forge-yellow);
    }

    .forge-bar-label{
        font-size: 10.5px;
        color: var(--forge-text-tertiary);
        font-weight: 600;
        text-transform: uppercase;
    }

    /* ============================================================
       BADGES / STATUS
       ============================================================ */
    .forge-badge{
        display:inline-flex;
        align-items:center;
        gap:4px;
        font-size: 11px;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 999px;
        background: var(--forge-yellow-dim);
        color: var(--forge-yellow);
        border: 1px solid var(--forge-yellow-border);
    }

    /* ============================================================
       AUTH (LOGIN / SIGNUP)
       ============================================================ */
    .forge-auth-wrap{
        display:flex;
        flex-direction:column;
        align-items:center;
        padding-top: 6vh;
    }

    .forge-auth-brand{
        display:flex;
        align-items:center;
        gap:10px;
        margin-bottom: 6px;
    }

    .forge-auth-brand .forge-mark{
        width: 38px;
        height: 38px;
        border-radius: 10px;
    }

    .forge-auth-brand-text{
        font-size: 22px;
        font-weight: 700;
        color: var(--forge-text);
        letter-spacing: -0.02em;
    }

    .forge-auth-tagline{
        font-size: 14px;
        color: var(--forge-text-secondary);
        margin-bottom: 28px;
        text-align:center;
    }

    [class*="st-key-forge-auth-center"] [data-testid="stColumn"]:nth-child(2){
        padding: 28px 26px 22px 26px;
        box-shadow: var(--forge-shadow-md);
    }

    .forge-auth-heading{
        font-size: 18px;
        font-weight: 700;
        color: var(--forge-text);
        margin-bottom: 2px;
    }

    .forge-auth-subheading{
        font-size: 13px;
        color: var(--forge-text-secondary);
        margin-bottom: 18px;
    }

    .forge-auth-divider{
        display:flex;
        align-items:center;
        gap:10px;
        margin: 14px 0;
        color: var(--forge-text-tertiary);
        font-size: 11.5px;
        text-transform:uppercase;
        letter-spacing: 0.06em;
    }

    .forge-auth-divider::before,
    .forge-auth-divider::after{
        content:"";
        flex:1;
        height:1px;
        background: var(--forge-border);
    }

    /* ============================================================
       RESPONSIVE
       ============================================================ */
    @media (max-width: 900px){
        .block-container{
            padding-left: 1rem;
            padding-right: 1rem;
            padding-top: 1.25rem;
        }
        .forge-page-title{ font-size: 22px; }
        .forge-auth-wrap{ padding-top: 3vh; }
        .forge-timer-value{ font-size: 42px; }
    }

    /* Narrow/phone-width: let multi-column layouts (KPI rows,
       stat rows, etc.) wrap onto a new line instead of squeezing
       every column into a sliver. Only a min-width floor is set —
       not a forced equal flex-basis — so asymmetric column ratios
       (e.g. a wide title column next to a small icon-button column,
       as in entry_card_header) keep their intended proportions
       rather than being forced to an even split. */
    @media (max-width: 640px){
        [data-testid="stHorizontalBlock"]{
            flex-wrap: wrap;
        }

        [data-testid="stHorizontalBlock"] > div{
            min-width: 120px;
        }

        /* Exception: the login/signup screens use a 3-column
           [1, 1.3, 1] split purely to center the auth card, with the
           two side columns deliberately empty (they exist only to
           narrow the middle column on desktop). Left as-is, this
           media query's generic rules would either inflate those
           empty columns to the 120px floor (breaking the centering)
           or, if just left alone, still squeeze the real content
           column to ~39% of a narrow screen — far too tight for a
           usable login form. Explicitly hide the two empty side
           columns and let the real one take the full row width on
           narrow screens; :nth-child is used here as a stable,
           call-order-based selector (col1/col2/col3 always render
           in that DOM order), not a hashed class name. */
        [class*="st-key-forge-auth-center"] [data-testid="stHorizontalBlock"]{
            flex-wrap: nowrap;
        }

        [class*="st-key-forge-auth-center"] [data-testid="stHorizontalBlock"] > div:nth-child(1),
        [class*="st-key-forge-auth-center"] [data-testid="stHorizontalBlock"] > div:nth-child(3){
            display: none;
        }

        [class*="st-key-forge-auth-center"] [data-testid="stHorizontalBlock"] > div:nth-child(2){
            flex: 1 1 100% !important;
            width: 100% !important;
            min-width: 0;
        }
    }

    /* ============================================================
       ENTRY CARD — compact list-item card used for logged history
       (workout sessions, diet entries, etc.) Introduced in Phase 2.
       ============================================================ */
    [class*="st-key-forge-card-"]{
        padding: 16px;
        gap: 0.5rem;
        transition: border-color .15s ease, transform .15s ease, box-shadow .15s ease;
    }

    [class*="st-key-forge-card-"]:hover{
        border-color: var(--forge-border-strong);
        transform: translateY(-1px);
        box-shadow: var(--forge-shadow-md);
    }

    .forge-entry-header{
        display:flex;
        align-items:center;
        gap:10px;
    }

    .forge-entry-icon{
        width:32px;
        height:32px;
        border-radius: var(--forge-radius-sm);
        background: var(--forge-surface-2);
        display:flex;
        align-items:center;
        justify-content:center;
        color: var(--forge-yellow);
        flex-shrink:0;
    }

    .forge-entry-icon svg{ width:15px; height:15px; }

    .forge-entry-text{
        min-width: 0;
    }

    .forge-entry-title{
        font-size: 14.5px;
        font-weight: 600;
        color: var(--forge-text);
        line-height:1.3;
        overflow-wrap: break-word;
    }

    .forge-entry-subtitle{
        font-size: 12px;
        color: var(--forge-text-secondary);
        margin-top:1px;
    }

    /* A card whose header is a bare markdown title (the workout
       exercise-detail cards) needs extra clearance below it: Streamlit
       gives markdown containers a -16px bottom margin, which pulls the
       divider-topped body container up through the title text.
       Scoped to a title that is a direct child of the markdown
       container, so cards with a column-based header (history, diet,
       weight) are unaffected. */
    [data-testid="stMarkdownContainer"] > .forge-entry-title{
        padding-bottom: 16px;
    }

    [class*="st-key-forge-cardbody-"]{
        margin-top: 2px;
        padding-top: 10px;
        gap: 0.15rem;
        border-top: 1px solid var(--forge-border);
    }

    .forge-entry-line{
        font-size: 13px;
        color: var(--forge-text-secondary);
        line-height: 1.8;
    }

    .forge-entry-line strong{
        color: var(--forge-text);
        font-weight: 600;
    }

    .forge-entry-notes{
        font-size: 12px;
        color: var(--forge-text-tertiary);
        font-style: italic;
        margin-top: 6px;
    }

    /* ============================================================
       NATIVE WIDGET REFINEMENT
       (applies app-wide — this is an intentional, low-risk visual
       upgrade in the same spirit as the Phase 1 legacy-class
       restyle: pages that haven't been individually redesigned yet
       still benefit automatically.)
       ============================================================ */

    /* st.metric */
    [data-testid="stMetric"]{
        background: var(--forge-surface);
        border: 1px solid var(--forge-border);
        border-radius: var(--forge-radius-md);
        padding: 12px 16px;
    }

    [data-testid="stMetricLabel"]{
        font-size: 12px !important;
        color: var(--forge-text-secondary) !important;
        font-weight: 500 !important;
    }

    [data-testid="stMetricValue"]{
        font-size: 20px !important;
        color: var(--forge-text) !important;
        font-weight: 700 !important;
    }

    /* st.progress */
    [data-testid="stProgressBarTrack"]{
        background: var(--forge-surface-2) !important;
        border-radius: 999px !important;
    }

    [data-testid="stProgressBarTrack"] > div{
        background: var(--forge-yellow) !important;
        border-radius: 999px !important;
    }

    /* st.slider */
    [data-testid="stSlider"] [role="slider"]{
        background: var(--forge-yellow) !important;
        border-color: var(--forge-yellow) !important;
    }

    [data-testid="stSliderTickBar"]{
        background: var(--forge-surface-2) !important;
    }

    /* st.multiselect tags */
    [data-testid="stMultiSelectTagsContainer"] span[data-baseweb="tag"]{
        background: var(--forge-yellow-dim) !important;
        border: 1px solid var(--forge-yellow-border) !important;
        color: var(--forge-yellow) !important;
    }

    /* st.success / st.warning / st.error / st.info */
    [data-testid="stAlert"]{
        background: var(--forge-surface) !important;
        border: 1px solid var(--forge-border) !important;
        border-radius: var(--forge-radius-md) !important;
    }

    [data-testid="stAlertContainer"]{
        background: var(--forge-surface) !important;
        border: 1px solid var(--forge-border) !important;
        border-radius: var(--forge-radius-md) !important;
    }

    /* st.toast — Streamlit's default is a light card, which would
       clash badly against the dark theme, so this restyles it to
       match the same surface/border language as st.success/etc. */
    [data-testid="stToast"]{
        background: var(--forge-surface-2) !important;
        border: 1px solid var(--forge-border-strong) !important;
        border-radius: var(--forge-radius-md) !important;
        box-shadow: var(--forge-shadow-md) !important;
    }

    [data-testid="stToastContainer"]{
        background: transparent !important;
    }

    [data-testid="stToast"] [data-testid="stToastText"],
    [data-testid="stToast"] p{
        color: var(--forge-text) !important;
        font-size: 13.5px !important;
    }

    [data-testid="stToast"] [data-testid="stToastDynamicIcon"]{
        color: var(--forge-yellow) !important;
    }

    /* st.spinner — quiet, muted label text instead of the default
       styling, consistent with the rest of the secondary-text scale */
    [data-testid="stSpinner"] p{
        color: var(--forge-text-secondary) !important;
        font-size: 13px !important;
    }

    /* st.toggle (rendered as a checkbox with role="switch") */
    [data-testid="stCheckbox"] [role="switch"]{
        background: var(--forge-surface-2) !important;
        border-color: var(--forge-border-strong) !important;
    }

    [data-testid="stCheckbox"] [role="switch"][aria-checked="true"]{
        background: var(--forge-yellow) !important;
        border-color: var(--forge-yellow) !important;
    }

    /* Native form-control accents (safe no-op on fully custom-drawn
       controls; recolors the browser's own control where one is
       still used under the hood) */
    input[type="checkbox"],
    input[type="radio"]{
        accent-color: var(--forge-yellow);
    }

    /* st.radio */
    [data-testid="stRadio"] label{
        color: var(--forge-text-secondary) !important;
    }

    [data-testid="stRadio"] [role="radio"][aria-checked="true"] + div,
    [data-testid="stRadio"] [aria-checked="true"]{
        color: var(--forge-yellow) !important;
    }

    /* st.selectbox — the dropdown/popover panel that opens on click */
    [data-testid="stSelectboxVirtualDropdown"]{
        background: var(--forge-surface-2) !important;
        border: 1px solid var(--forge-border) !important;
        border-radius: var(--forge-radius-md) !important;
    }

    /* Options are div[role="option"] in current Streamlit (the old
       rule targeted <li>, so options kept dark default text on the
       dark panel and were nearly unreadable). */
    [data-testid="stSelectboxVirtualDropdown"] [role="option"],
    [data-testid="stSelectboxVirtualDropdown"] li{
        background: transparent !important;
        color: var(--forge-text) !important;
    }

    [data-testid="stSelectboxVirtualDropdown"] [role="option"]:hover,
    [data-testid="stSelectboxVirtualDropdown"] [role="option"][aria-selected="true"],
    [data-testid="stSelectboxVirtualDropdown"] li:hover{
        background: var(--forge-surface-hover) !important;
    }

    /* st.number_input container + stepper buttons */
    [data-testid="stNumberInputContainer"]{
        background: var(--forge-surface) !important;
        border: 1px solid var(--forge-border) !important;
        border-radius: var(--forge-radius-md) !important;
    }

    [data-testid="stNumberInputStepUp"],
    [data-testid="stNumberInputStepDown"]{
        background: var(--forge-surface-2) !important;
        color: var(--forge-text-secondary) !important;
    }

    [data-testid="stNumberInputStepUp"]:hover,
    [data-testid="stNumberInputStepDown"]:hover{
        background: var(--forge-surface-hover) !important;
        color: var(--forge-yellow) !important;
    }

    /* Disabled inputs — deliberate muted look instead of the
       browser/Streamlit default washed-out grey */
    .stTextInput input:disabled,
    .stNumberInput input:disabled{
        background: var(--forge-surface-2) !important;
        color: var(--forge-text-tertiary) !important;
        border-color: var(--forge-border) !important;
        opacity: 1 !important;
    }

    /* ============================================================
       TIMER DISPLAY — large, centered digital readout used by the
       Rest Timer / Stopwatch / Clock. This is the one place the
       design system intentionally allows a large type size.
       ============================================================ */
    .forge-timer-display{
        text-align:center;
        padding: 28px 20px;
        margin: 4px 0 18px 0;
    }

    .forge-timer-label{
        font-size: 12px;
        font-weight: 600;
        color: var(--forge-text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 6px;
    }

    .forge-timer-value{
        font-size: 58px;
        font-weight: 700;
        letter-spacing: 2px;
        color: var(--forge-text);
        font-variant-numeric: tabular-nums;
        line-height: 1.1;
    }

    .forge-timer-value.is-running{
        color: var(--forge-yellow);
    }

    .forge-timer-sub{
        margin-top: 8px;
        font-size: 12.5px;
        color: var(--forge-text-tertiary);
    }

    /* ============================================================
       STATUS BADGES (running / paused / idle, etc.)
       ============================================================ */
    .forge-badge-neutral{
        display:inline-flex;
        align-items:center;
        gap:4px;
        font-size: 11px;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 999px;
        background: var(--forge-surface-2);
        color: var(--forge-text-secondary);
        border: 1px solid var(--forge-border);
    }

    /* ============================================================
       CHAT (AI Coach)
       ============================================================ */
    [data-testid="stChatMessage"]{
        background: var(--forge-surface);
        border: 1px solid var(--forge-border);
        border-radius: var(--forge-radius-md);
        padding: 10px 14px;
        margin-bottom: 8px;
    }

    [data-testid="stChatMessageContent"]{
        font-size: 14px;
        line-height: 1.55;
    }

    [data-testid="stChatMessageAvatarAssistant"]{
        background: var(--forge-yellow-dim) !important;
        color: var(--forge-yellow) !important;
    }

    [data-testid="stChatMessageAvatarUser"]{
        background: var(--forge-surface-2) !important;
        color: var(--forge-text) !important;
    }

    [data-testid="stChatInput"],
    [data-testid="stBottomBlockContainer"]{
        background: var(--forge-bg) !important;
    }

    [data-testid="stChatInputTextArea"]{
        background: var(--forge-surface) !important;
        color: var(--forge-text) !important;
        border-radius: var(--forge-radius-md) !important;
    }

    .forge-chat-intro{
        padding: 22px 20px;
        margin-bottom: 16px;
    }

    .forge-chat-intro-header{
        display:flex;
        align-items:center;
        gap:10px;
        margin-bottom: 6px;
    }

    .forge-chat-intro-title{
        font-size: 15px;
        font-weight: 700;
        color: var(--forge-text);
    }

    .forge-chat-intro-sub{
        font-size: 13px;
        color: var(--forge-text-secondary);
        line-height: 1.5;
        margin: 0;
    }

    .forge-chat-error{
        border-left: 2px solid var(--forge-danger) !important;
    }

    /* ============================================================
       PROFILE HERO
       ============================================================ */
    .forge-profile-hero{
        display:flex;
        align-items:center;
        gap:16px;
        padding: 20px;
        margin-bottom: 22px;
    }

    .forge-avatar-lg{
        width: 60px;
        height: 60px;
        font-size: 22px;
        flex-shrink:0;
    }

    .forge-profile-hero-text{
        min-width: 0;
    }

    .forge-profile-hero-name{
        font-size: 19px;
        font-weight: 700;
        color: var(--forge-text);
        letter-spacing: -0.01em;
        overflow-wrap: break-word;
    }

    .forge-profile-hero-sub{
        font-size: 12.5px;
        color: var(--forge-text-secondary);
        margin-top: 2px;
    }

    /* ============================================================
       FOOTER (Profile page brand sign-off)
       ============================================================ */
    .forge-footer{
        text-align:center;
        color: var(--forge-text-tertiary);
        font-size: 12px;
        padding-top: 18px;
        margin-top: 18px;
        border-top: 1px solid var(--forge-border);
        line-height: 1.8;
    }

    </style>
    """, unsafe_allow_html=True)

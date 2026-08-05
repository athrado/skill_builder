import streamlit as st
import pandas as pd
from itertools import product
import uuid
import json
import graphviz

# --------------------------------------------------
# Page config
# --------------------------------------------------
#st.set_page_config(page_title="Skill Builder", layout="wide")


st.set_page_config(
    page_title="Skill Builder",
    layout="wide",
    page_icon="✨",
    initial_sidebar_state="expanded"
)
st.markdown("""
<style>

/* Hide Streamlit top bar */
header {
    visibility: hidden;
}

/* Remove top padding */
.block-container {
    padding-top: 1rem;
}

/* Optional: hide footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)



# # --- Hot pink styling for checkboxes, toggles, and radios ---
# accent_color = "#ED078D"
# st.markdown(f"""
# <style>
# /* Checkbox - checked box */
# div[data-baseweb="checkbox"] > label > input:checked + span:first-child {{
#     background-color: {accent_color};
#     border-color: {accent_color};
# }}

# /* Toggle switch */
# div[data-baseweb="switch"] > label > input:checked + span:first-child {{
#     background-color: {accent_color};
#     border-color: {accent_color};
# }}
# div[data-baseweb="switch"] > label > input:checked + span:first-child::before {{
#     background-color: white;  /* toggle knob remains visible */
# }}

# /* Radio button - selected circle */
# div[data-baseweb="radio"] > label > input:checked + span:first-child {{
#     background-color: {accent_color};
#     border-color: {accent_color};
# }}

# /* Optional: change the label text color for all widgets */
# .st-ck {{
#     color: {accent_color};
#     font-weight: 600;
# }}
# </style>
# """, unsafe_allow_html=True)


# --------------------------------------------------
# Theme toggle
# --------------------------------------------------
# --- Dark mode state ---
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True

dark_mode = st.session_state.dark_mode

dark_mode = st.toggle("🌙 Dark mode", key="dark_mode")

accent_color = "#ED078D"

bg = "#0F172A" if dark_mode else "#FFFFFF"
card = "#1E293B" if dark_mode else "#F3F4F6"
text = "#F1F5F9" if dark_mode else "#323E48"

border_color = "#334155" if dark_mode else "#E5E7EB"
background = "#020617" if dark_mode else "#F9FAFB"


st.markdown(f"""
<style>
.step-container {{
    margin-left: 25px;
    padding: 15px;
    border-left: 3px solid {border_color};
    background: {background};
    border-radius: 10px;
}}
</style>
""", unsafe_allow_html=True)


st.markdown(f"""
<style>
.stApp {{
    background-color: {bg};
}}

h1,h2,h3,p {{
    color: {text} !important;
}}

/* Inputs */
.stTextInput input, .stTextArea textarea {{
    background-color: {card};
    color: {text};
    border-radius: 8px;
    border: 1px solid #ccc;
}}

/* Selectbox */
div[data-baseweb="select"] > div {{
    background-color: {card} !important;
    color: {text} !important;
}}

/* Cards */
.block-container {{
    padding-top: 1rem;
}}
</style>
""", unsafe_allow_html=True)



if dark_mode:
    st.markdown(f"""
    <style>
    .stApp {{
        background-color: #0F172A !important;
        color: #F1F5F9 !important;
    }}

    section[data-testid="stSidebar"] {{
        background-color: #020617 !important;
    }}

    /* Text */
    h1,h2,h3,h4,h5,h6,p {{
        color: #F1F5F9 !important;
    }}

    /* Inputs */
    .stTextInput input, .stTextArea textarea {{
        background-color: #1E293B !important;
        color: #F1F5F9 !important;
        border: 1px solid #475569 !important;
    }}

    /* Dropdown */
    div[data-baseweb="select"] > div {{
        background-color: #1E293B !important;
        color: #F1F5F9 !important;
    }}

    ul[role="listbox"] {{
        background-color: #1E293B !important;
    }}

    /* Buttons */
    button {{
        background-color: {accent_color} !important;
        color: white !important;
        border-radius: 8px;
    }}

    </style>
    """, unsafe_allow_html=True)


st.markdown(
    f"""
    <div style="
        display:flex; 
        justify-content:space-between; 
        align-items:center; 
        padding:20px 30px; 
        margin-bottom:20px; 
        border-radius:20px; 
        background-color:{'#1E293B' if dark_mode else '#F3F4F6'}; 
        box-shadow:0 4px 10px rgba(0,0,0,0.08);
    ">
        <div>
            <h1 style='margin:0; font-size:50px; color:{'#F1F5F9' if dark_mode else '#2F286E'};'>✨ Skill Builder</h1>
            <p style='margin:6px 0 0 0; font-size:22px; color:{'#F1F5F9' if dark_mode else '#2F286E'};'>Design structured, multi-step skills</p>
        </div>
        <div style="display:flex; flex-direction:column; align-items:center;">
            <span style="font-size:24px; font-weight:700; opacity:0.85; margin-bottom:12px;">
                powered by
            </span>
            <img src="https://i.postimg.cc/W4FbXxQM/teneo-ai.png" style="width:180px; border-radius:16px;">
        </div>
    </div>
    """, unsafe_allow_html=True
)


if "step_vars" not in st.session_state:
    st.session_state.step_vars = [""]

if "branch_rows" not in st.session_state:
    st.session_state.branch_rows = [{}]

# --------------------------------------------------
# Sidebar CSV upload/download
# --------------------------------------------------
st.sidebar.header("💾 Skills Data")

uploaded = st.sidebar.file_uploader("Load Skills CSV", type="csv")
if uploaded:
    df_existing = pd.read_csv(uploaded)
    st.session_state.existing_df = df_existing

    # Update dropdown options from CSV
    if "Brand" in df_existing.columns:
        st.session_state["selected_brands_options"] = sorted(df_existing["Brand"].dropna().unique())
    else:
        st.session_state["selected_brands_options"] = []
    
    if "Country" in df_existing.columns:
        st.session_state["selected_countries_options"] = sorted(
            df_existing["Country"].dropna().astype(str).unique().tolist()
        )
    else:
        st.session_state["selected_countries_options"] = []

    if "Product" in df_existing.columns:
        st.session_state["selected_products_options"] = sorted(df_existing["Product"].dropna().unique())
    else:
        st.session_state["selected_products_options"] = []

    if "Category" in df_existing.columns:
        st.session_state["categories_options"] = sorted(df_existing["Category"].dropna().unique())
    else:
        st.session_state["categories_options"] = []

    if "Subcategory" in df_existing.columns:
        st.session_state["subcategories_options"] = sorted(df_existing["Subcategory"].dropna().unique())
    else:
        st.session_state["subcategories_options"] = []

    st.success("Dropdown options updated from CSV")

if st.sidebar.button("Download Skills CSV"):
    if st.session_state.get("instruction_sets"):

        # Flatten skills to rows
        def flatten(skills):
            rows = []
            for s in skills:
                for b, c, p in product(s["Brand"], s["Country"], s["Product"]):
                    for i, step in enumerate(s["Steps"], 1):
                        row = {
                            "Brand": b,
                            "Country": c,
                            "Product": p,
                            "Category": s.get("Category", ""),
                            "Subcategory": s.get("Subcategory", ""),
                            "NeedsAuth": s.get("NeedsAuth", ""),
                            "Context": s.get("Context", ""),
                            "StepNo": i
                        }
                        row.update(step)
                        rows.append(row)
            return pd.DataFrame(rows)

        df_new = flatten(st.session_state.instruction_sets)

        # Merge with existing CSV if present
        df_final = pd.concat(
            [st.session_state.existing_df, df_new], 
            ignore_index=True
        ) if st.session_state.existing_df is not None else df_new

        st.sidebar.download_button(
            "⬇️ Download CSV",
            df_final.to_csv(index=False),
            file_name="skills.csv"
        )
# --------------------------------------------------
# Constants
# --------------------------------------------------
BRANDS = ["LinkedIn", "Surface", "Microsoft", "Xbox"]
COUNTRIES = {"UK": "United Kingdom", "DE": "Germany", "FR": "France", "US": "United States", "IN": "India"}
PRODUCTS = ["Windows 10", "Windows 365", "Microsoft Teams", "Azure SQL Database"]

# --------------------------------------------------
# Session state init
# --------------------------------------------------
state_defaults = {
    "current_steps": [],
    "instruction_sets": [],
    "next_step_index": 1,
    "existing_df": None,
    "selected_countries": [],
    "active_branch_id": None,
    "branch_map": {},
    "branch_rows": [{} for _ in range(2)],
    "edit_mode": False,
    "last_active_branch_id": None,
    "last_step_type": "Step Description"
}
for key, val in state_defaults.items():
    if key not in st.session_state:
        st.session_state[key] = val

# --------------------------------------------------
# Skill metadata
# --------------------------------------------------
top1, top2, top3  = st.columns([4, 3, 5])
with top1:
    skill_name = st.text_input("Skill Name", value="")
with top2:
    st.markdown("<div style='height: 35px;'></div>", unsafe_allow_html=True)
    needs_auth = st.checkbox("User must be authenticated", value=True,
                             help="Whether or not user needs to be authenticated for this skill to be activated",
                             key="needs_auth",
                             label_visibility="visible")

with top3:
    st.empty()


context = st.text_area("Skill Description", value="")

# -----------------------------
# Categories section (Streamlit-safe)
# -----------------------------
st.header("Categories")
c1, c2, c3 = st.columns(3)

# --- Brand ---
with c1:
    brands_opts = st.session_state.get("selected_brands_options", BRANDS)
    # Let the widget manage session_state, no direct assignment
    selected_brands = st.multiselect(
        "Brand",
        options=brands_opts,
        key="selected_brands"
    )

# --- Country ---
with c2:
    countries_opts = st.session_state.get("selected_countries_options", [])
    
    selected_countries = st.multiselect(
        "Country",
        countries_opts,
        key="selected_countries"
    )

# --- Product ---
with c3:
    products_opts = st.session_state.get("selected_products_options", PRODUCTS)
    selected_products = st.multiselect(
        "Product",
        options=products_opts,
        key="selected_products"
    )

# --- Category/Subcategory ---
col1, col2 = st.columns(2)
with col1:
    categories_opts = st.session_state.get(
        "categories_options",
        ["Invoicing", "Performance", "Troubleshooting", "Security"]
    )
    selected_category = st.selectbox(
        "Category",
        options=categories_opts,
        key="selected_category"
    )

with col2:
    subcategories_opts = st.session_state.get("subcategories_options", [])
    selected_subcategory = st.text_input(
        "Subcategory",
        value="",
        key="selected_subcategory"
    )

# --------------------------------------------------
# Helper functions for branch/merge
# --------------------------------------------------
def rebuild_branch_map():
    st.session_state.branch_map = {}

    def register(step):
        if step.get("type") == "branch":
            for b in step.get("branches", []):
                st.session_state.branch_map[b["id"]] = b
                for sub in b.get("steps", []):
                    register(sub)

    for step in st.session_state.current_steps:
        register(step)

def register(s):
    if s.get("type") == "branch":
        for b in s.get("branches", []):
            st.session_state.branch_map[b["id"]] = b
            for sub in b.get("steps", []):
                register(sub)

for step in st.session_state.current_steps:
    register(step)

def collect_branch_options():
    options = [("Top Level", None)]

    def walk(steps, path=[]):
        for s in steps:
            if s.get("type") == "branch":
                for b in s["branches"]:
                    name = b.get("name", b["label"])

                    current_path = path + [name]
                    display = " → ".join(current_path)

                    options.append((display, b["id"]))

                    walk(b["steps"], current_path)

    walk(st.session_state.current_steps, [])
    return options

def attach_step_by_id(target_id, new_step):
    if target_id is None:
        st.session_state.current_steps.append(new_step)
        return
    branch = st.session_state.branch_map.get(target_id)
    if branch:
        branch["steps"].append(new_step)

def delete_step_by_id(steps, target_id):
    for i, s in enumerate(steps):
        if s.get("id") == target_id:
            steps.pop(i)
            return True
        if s.get("type") == "branch":
            for b in s["branches"]:
                if delete_step_by_id(b["steps"], target_id):
                    return True
    return False

def render_saved_step(step, prefix="", is_last=True):
    """
    Render a step recursively with a tree-like structure:
    ├─ 
    │  ├─ 
    │  └─ 
    └─ 
    """
    accent_color = "#ED078D"
    connector = "└─" if is_last else "├─"
    next_prefix = prefix + ("   " if is_last else "│  ")

    # --- Integration ---
    if step.get("type") == "integration":
        toggle_key = f"show_json_{step.get('id', id(step))}"
        if toggle_key not in st.session_state:
            st.session_state[toggle_key] = False

        integration_name = step.get("IntegrationName", "Unknown Integration")
        integration_method = step.get("IntegrationMethod", "")
        json_data = step.get("IntegrationJSON", "")

        st.markdown(f"<div style='margin-left:20px;'><span style='color:{accent_color}'>{connector}</span> 🔗 <b>{integration_name} → {integration_method}</b> <button style='margin-left:8px;' onclick=''>🔍</button></div>", unsafe_allow_html=True)

        if st.session_state[toggle_key]:
            try:
                parsed = json.loads(json_data)
                formatted_json = json.dumps(parsed, indent=2)
            except Exception:
                formatted_json = json_data
            st.code(formatted_json, language="json")

        return

    # --- Flow ---
    if step.get("type") == "flow":
        st.markdown(f"<div style='margin-left:20px;'>{connector} 🎯 {step.get('StepDesc','')}</div>", unsafe_allow_html=True)
        return

    # --- Merge ---
    if step.get("type") == "merge":
        st.markdown(f"<div style='margin-left:20px;'>{connector} ➰ Merge → {step.get('merge_to')}</div>", unsafe_allow_html=True)
        return

    # --- Branch ---
    if step.get("type") == "branch":
        st.markdown(f"<div style='margin-left:20px;'>{connector} 🌿 Branch</div>", unsafe_allow_html=True)
        branches = step.get("branches", [])
        for i, b in enumerate(branches):
            last_branch = (i == len(branches) - 1)
            branch_name = b.get("name", b.get("label", f"Branch {i+1}"))
            st.markdown(f"<div style='margin-left:20px;'>{next_prefix}{'└─' if last_branch else '├─'} 🔀 {branch_name}</div>", unsafe_allow_html=True)
            for j, sub in enumerate(b.get("steps", [])):
                is_last_step = (j == len(b.get("steps", [])) - 1)
                render_saved_step(sub, prefix=next_prefix, is_last=is_last_step)
        return

    # --- Normal Step ---
    st.markdown(f"<div style='margin-left:20px;'>{connector} 📝 {step.get('StepDesc','')}</div>", unsafe_allow_html=True)


def render_step(step, level=0):
    indent_px = level * 30

    #if "IntegrationName" in step:
    #    st.markdown(f"**🔗 {step['IntegrationName']} → {step['IntegrationMethod']}**")
    #    st.code(step.get("IntegrationJSON", ""), language="json")

    if step.get("type") == "integration":
        st.markdown(
            f"<div style='margin-left:{indent_px}px'>🔗 {step.get('IntegrationName')} → {step.get('IntegrationMethod')}</div>",
            unsafe_allow_html=True
        )
        return

    # --- FLOW ---
    if step.get("type") == "flow":
        st.markdown(
            f"<div style='margin-left:{indent_px}px'>🎯 {step.get('StepDesc','')}</div>",
            unsafe_allow_html=True
        )
        return

    # --- NORMAL ---
    if step.get("type") not in ["branch", "merge"]:
        st.markdown(
            f"<div style='margin-left:{indent_px}px'>📝 {step.get('StepDesc','')}</div>",
            unsafe_allow_html=True
        )
        return

    # --- BRANCH ---
    if step.get("type") == "branch":
        st.markdown(
            f"<div style='margin-left:{indent_px}px; padding:6px; border-left:2px solid {accent_color};'>🌿 <b>Branch</b></div>",
            unsafe_allow_html=True
        )

        for b in step["branches"]:
            branch_name = b.get("name", b.get("label"))

            st.markdown(
                f"<div style='margin-left:{indent_px + 20}px'>🔀 <b>{branch_name}</b></div>",
                unsafe_allow_html=True
            )

            if not b["steps"]:
                st.markdown(
                    f"<div style='margin-left:{indent_px + 40}px; opacity:0.6;'>↳ (empty)</div>",
                    unsafe_allow_html=True
                )
            else:
                for sub in b["steps"]:
                    render_step(sub, level + 2)

        return

    # --- MERGE ---
    # --- MERGE ---
    if step.get("type") == "merge":
        from_branch = step.get("merge_from", "Unknown Branch")  # optional, if you store it
        to_branch = step.get("merge_to", "Unknown Branch")
        st.markdown(
            f"<div style='margin-left:{indent_px}px'>➰ Merge into <b>{to_branch}</b></div>",
            unsafe_allow_html=True
        )
        return
# --------------------------------------------------
# Step Builder
# --------------------------------------------------

# --------------------------------------------------
# Step Builder
# --------------------------------------------------
st.header("Steps")
rebuild_branch_map()

# --- Step Type + Branch side by side ---
col_type, col_branch = st.columns([2, 3])

with col_type:
    step_type = st.selectbox(
        "Step Type",
        ["Step Description", "Integration", "Skill/Flow", "Branch/Merge"],
        index=["Step Description", "Integration", "Skill/Flow", "Branch/Merge"].index(st.session_state.last_step_type)
    )
    st.session_state.last_step_type = step_type

with col_branch:
    branch_options = collect_branch_options()
    label_map = dict(branch_options)
    selected_label = st.selectbox("Attach to branch", list(label_map.keys()))
    selected_id = label_map[selected_label]
    st.session_state.active_branch_id = selected_id

indent, content = st.columns([0.5, 9.5])  # controls indentation

with content:
    step_data = {"id": str(uuid.uuid4())}
    is_valid_step = True

    # --------------------------------------------------
    # Universal step key (works for all step types)
    # --------------------------------------------------
    step_input_key = f"step_input_{st.session_state.next_step_index}"
    step_desc_value = st.session_state.get(step_input_key, "")
    st.session_state.last_step_input_key = step_input_key

    # --------------------------------------------------
    # Step content
    # --------------------------------------------------

    # Step content for Step Description
    if step_type == "Step Description":
        desc = st.text_area("Step Description", value=step_desc_value, key=step_input_key)

        # --- Variables toggle ---
        # --- Variables toggle ---
        use_vars = st.radio(
            "Add Response Variables",
            ["No", "Yes"],
            horizontal=True,
            key="step_var_toggle"
        )

        variables = []

        if use_vars == "Yes":
            if "step_vars" not in st.session_state:
                st.session_state.step_vars = [""]

            st.markdown("**Variables**")

            remove_index = None

            for i, val in enumerate(st.session_state.step_vars):
                c1, c2 = st.columns([5,1])

                with c1:
                    st.session_state.step_vars[i] = st.text_input(
                        "",
                        value=val,
                        key=f"chip_var_{i}",
                        placeholder="variable"
                    )

                with c2:
                    if st.button("✕", key=f"chip_remove_{i}"):  # ✅ NO UUID
                        remove_index = i

            # ➕ Add variable
            if st.button("➕ Add Variable"):
                st.session_state.step_vars.append("")
                st.rerun()

            # ❌ Remove variable
            if remove_index is not None:
                st.session_state.step_vars.pop(remove_index)
                st.rerun()

            variables = st.session_state.step_vars

        # --- Step payload ---
        step_data.update({
            "type": "step",
            "StepDesc": desc,
            "Variables": variables
        })

    elif step_type == "Integration":
        integration_catalog = {
            "Jira": {"methods": ["Raise new ticket", "Add comment", "Update priority"], "json_template": '{"summary": "", "description": "", "priority": ""}'},
            "Send Email": {"methods": ["Send email", "Send follow-up", "Send escalation email"], "json_template": '{"to": "", "subject": "", "body": ""}'},
            "CRM Lookup": {"methods": ["Find customer", "Get account details", "Check subscription"], "json_template": '{"customer_id": "", "email": ""}'},
            "CRM Update": {"methods": ["Update contact", "Add note", "Change status"], "json_template": '{"customer_id": "", "note": ""}'},
            "Knowledge Base": {"methods": ["Search article", "Get article details"], "json_template": '{"query": ""}'}
        }
        name = st.selectbox("Integration Name", list(integration_catalog.keys()))
        method = st.selectbox("Integration Method", integration_catalog[name]["methods"])
        code_json = st.text_area("Integration JSON", height=120, value=integration_catalog[name]["json_template"])
        step_data.update({
            "type": "integration",
            "StepDesc": f"{name} - {method}",
            "IntegrationName": name,
            "IntegrationMethod": method,
            "IntegrationJSON": code_json
        })

    elif step_type == "Skill/Flow":
        flow = st.selectbox("Flow", ["Transfer to agent", "Hang up", "Survey"])
        step_data.update({"type": "flow", "StepDesc": flow})

    elif step_type == "Branch/Merge":
        col_mode1, col_mode2 = st.columns([1, 1])
        with col_mode1:
            mode = st.radio("Mode", ["Branch", "Merge"], key="branch_merge_mode", horizontal=True)

        if mode == "Branch":
            st.markdown("### 🌿 Branches")
            if st.button("➕ Add Branch"):
                st.session_state.branch_rows.append({"conditions": [{}]})

            operator_map = {
                "equals": "==", "not equals": "!=", "contains": "contains", "does not contain": "not_contains",
                "greater than": ">", "smaller than": "<", "greater or equal": ">=", "smaller or equal": "<="
            }

            branches = []
            rows_to_remove = []

            for i, branch in enumerate(st.session_state.branch_rows):
                st.markdown(f"---\n#### 🔀 Branch {i+1}")
                col_name, col_remove = st.columns([4, 1])
                with col_name:
                    name = st.text_input("Branch name", key=f"b_name_{i}")
                with col_remove:
                    if st.button("❌", key=f"remove_branch_{i}"):
                        rows_to_remove.append(i)

                if "conditions" not in branch:
                    branch["conditions"] = [{}]
                #nds = branch["conditions"]
                conds = branch.setdefault("conditions", [])

                for j, cond in enumerate(conds):

                    c1, c2, c3, c4 = st.columns([2,2,2,1])

                    with c1:
                        var = st.text_input(
                            "Variable",
                            value=cond.get("var", ""),
                            key=f"var_{i}_{j}"
                        )

                    with c2:
                        op_label = st.selectbox(
                            "Operator",
                            list(operator_map.keys()),
                            index=list(operator_map.keys()).index(cond.get("op", "equals")) if cond.get("op") in operator_map else 0,
                            key=f"op_{i}_{j}"
                        )

                    with c3:
                        val = st.text_input(
                            "Value",
                            value=cond.get("val", ""),
                            key=f"val_{i}_{j}"
                        )

                    # ✅ WRITE BACK (THIS WAS MISSING)
                    conds[j] = {
                        "var": var,
                        "op": op_label,
                        "val": val
                    }

                    with c4:
                        if st.button("➖", key=f"remove_cond_{i}_{j}"):  # ✅ NO UUID
                            conds.pop(j)
                            st.rerun()

                if st.button("➕ Add Condition", key=f"add_cond_{i}"):
                    conds.append({"var": "", "op": "equals", "val": ""})
                    st.rerun()


                condition_strings = [
                f"{c['var']} {operator_map.get(c['op'], '')} {c['val']}"
                for c in conds
                if c.get("var") and c.get("val")
                 ]
                
                if condition_strings:
                    branches.append({
                        "id": str(uuid.uuid4()),
                        "label": str(i+1),
                        "name": name if name else f"Branch {i+1}",
                        "condition": " AND ".join(condition_strings),
                        "conditions": condition_strings,
                        "steps": []
                    })

            for i in reversed(rows_to_remove):
                st.session_state.branch_rows.pop(i)
                st.rerun()

            if branches:
                step_data.update({"type": "branch", "branches": branches})

        else:  # Merge mode
            branch_options = collect_branch_options()
            label_map = dict(branch_options)
            merge_display = st.selectbox("Select branch", list(label_map.keys()))
            merge_id = label_map[merge_display]

            step_data.update({
                "type": "merge",
                "merge_to": merge_display,      # human-readable branch name
                "merge_to_id": merge_id         # internal ID
            })

# --------------------------------------------------
# Save Step
# --------------------------------------------------
if st.button("✅ Save Step", key=f"save_step_{st.session_state.next_step_index}"):
    is_valid_step = True
    if step_type == "Step Description" and not desc.strip():
        is_valid_step = False
        st.warning("Step description cannot be empty")  # <-- only shows now

    if is_valid_step:
        # Attach the step to the currently selected branch or top level
        attach_step_by_id(st.session_state.active_branch_id, step_data)

        # --- Reset dynamic widgets ---
        st.session_state.step_vars = [""]
        st.session_state.branch_rows = [{} for _ in range(2)]
        st.session_state.active_branch_id = None
        st.session_state.last_step_type = "Step Description"

        # --- Clear all dynamically generated keys ---
        for key in list(st.session_state.keys()):
            if key.startswith(("chip_var_", "b_name_", "var_", "op_", "val_", "step_input_")):
                del st.session_state[key]

        # 🔑 Increment index so next step gets a fresh key
        st.session_state.next_step_index += 1

        st.success("Step saved!")
        st.rerun()  # Force Streamlit to render a clean input


# --------------------------------------------------
# Live Flow Preview
# --------------------------------------------------
st.header("Live Flow Preview")
for s in st.session_state.current_steps:
    render_step(s)


# --------------------------------------------------
# Save Skill
# --------------------------------------------------

st.markdown("<hr style='margin-top:40px; margin-bottom:20px;'>", unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    if st.session_state.current_steps and st.button("💾 Save Skill", key="save_skill_sidebar"):
        st.session_state.instruction_sets.append({
            "SkillName": skill_name,
            "Brand": st.session_state.selected_brands or [""],
            "Country": st.session_state.selected_countries or [""],
            "Product": st.session_state.selected_products or [""],
            "Category": selected_category,        # ← updated
            "Subcategory": selected_subcategory,  # ← updated
            "NeedsAuth": needs_auth,
            "Context": context,
            "Steps": st.session_state.current_steps.copy()
        })

        # --- RESET EVERYTHING ---
        st.session_state.current_steps = []
        st.session_state.next_step_index = 1

        st.session_state.step_vars = [""]
        st.session_state.branch_rows = [{} for _ in range(2)]

        st.session_state.last_step_type = "Step Description"
        st.session_state.active_branch_id = None

        # 🔑 Clear dynamic widget keys
        for key in list(st.session_state.keys()):
            if key.startswith(("chip_var_", "b_name_", "var_", "op_", "val_")):
                del st.session_state[key]

        # ✅ CLEAR STEP DESCRIPTION INPUT (PUT IT HERE)
        # Safely clear the last step description input
        if "last_step_desc_key" in st.session_state:
            key_to_delete = st.session_state.last_step_desc_key
            if key_to_delete in st.session_state:
                del st.session_state[key_to_delete]
            del st.session_state["last_step_desc_key"]

        st.success("Skill saved")
        st.rerun()

with c2:
    if st.button("Start new skill"):
        st.session_state.current_steps.clear()
        st.session_state.next_step_index = 1

# --------------------------------------------------
# Saved Skills Summary
# --------------------------------------------------
# st.header("Saved Skills")
# if not st.session_state.instruction_sets:
#     st.info("No skills saved yet")
# else:
#     for idx, skill in enumerate(st.session_state.instruction_sets):
#         skill_title = skill.get("SkillName") or f"Skill {idx+1}"
#         with st.expander(f"✨ {skill_title} ({len(skill['Steps'])} steps)"):
#             col1, col2, col3 = st.columns([1, 1, 1])
#             col1.markdown(f"**Brand**\n{', '.join(skill['Brand']) or '—'}\n**Category**\n{skill['Category'] or '—'}")
#             col2.markdown(f"**Country**\n{', '.join(skill['Country']) or '—'}\n**Subcategory**\n{skill['Subcategory'] or '—'}")
#             col3.markdown(f"**Product**\n{', '.join(skill['Product']) or '—'}\n**Auth Required**\n{'Yes' if skill['NeedsAuth'] else 'No'}")
#             for s in skill["Steps"]:
#                 render_step(s)
#             if st.button("❌ Delete Skill", key=f"delete_skill_{idx}"):

def tree_line(text):
    st.markdown(
        f"<pre style='margin:0; font-family: monospace'>{text}</pre>",
        unsafe_allow_html=True
    )

def render_tree(steps, prefix=""):
    for i, step in enumerate(steps):
        is_last = i == len(steps) - 1
        connector = "└─" if is_last else "├─"
        next_prefix = prefix + ("   " if is_last else "│  ")

        # --- STEP (with variables expander) ---
        if step["type"] == "step":

            # Merge-back visual
            if step.get("StepDesc","").startswith("➰ (Merge back"):
                st.text(f"{prefix}{connector} ➰ {step['StepDesc']}")
                continue

            step_label = f"{prefix}{connector} 📝 {step['StepDesc']}"
            variables = step.get("Variables", [])

            if variables:
                col_text, col_button = st.columns([5,5])

                with col_text:
                    st.markdown(
                        f"<span style='white-space: pre;'>{step_label}</span>",
                        unsafe_allow_html=True
                    )

                with col_button:
                    with st.expander("🔍 Variables", expanded=False):
                        st.markdown("\n".join([f"- {v}" for v in variables]))

            else:
                st.text(step_label)

        # --- FLOW ---
        elif step["type"] == "flow":
            st.text(f"{prefix}{connector} 🎯 {step['StepDesc']}")

        # --- MERGE ---
        elif step["type"] == "merge":
            st.text(
                f"{prefix}{connector} ➰ Merge into {step.get('merge_to','Unknown')}"
            )

        # --- BRANCH ---
        elif step["type"] == "branch":
            st.text(f"{prefix}{connector} 🌿 Branch")

            for j, branch in enumerate(step.get("branches", [])):
                is_last_branch = j == len(step["branches"]) - 1
                branch_connector = "└─" if is_last_branch else "├─"

                st.text(
                    f"{next_prefix}{branch_connector} 🔀 {branch.get('name','Branch')}"
                )

                render_tree(
                    branch.get("steps", []),
                    prefix=next_prefix + ("   " if is_last_branch else "│  ")
                )

        # --- INTEGRATION (with JSON expander) ---
        elif step["type"] == "integration":
            tree_label = f"{prefix}{connector} 🔗 {step.get('IntegrationName','Unknown')} → {step.get('IntegrationMethod','')}"

            col_text, col_button = st.columns([5, 5])

            with col_text:
                st.markdown(
                    f"<span style='white-space: pre;'>{tree_label}</span>",
                    unsafe_allow_html=True
                )

            with col_button:
                json_data = step.get("IntegrationJSON", "")

                try:
                    parsed = json.loads(json_data)
                    formatted_json = json.dumps(parsed, indent=2)
                except Exception:
                    formatted_json = json_data

                with st.expander("🔍JSON ", expanded=False):
                    st.code(formatted_json, language="json")

# --- Saved Skills Summary ---
st.header("Saved Skills")
if not st.session_state.instruction_sets:
    st.info("No skills saved yet")
else:
    for idx, skill in enumerate(st.session_state.instruction_sets):
        skill_title = skill.get("SkillName") or f"Skill {idx+1}"
        with st.expander(f"✨ {skill_title}", expanded=False):
            # Metadata
          
            col1, col2, col3 = st.columns([1,1,1])

            col1.markdown(f"""
            **Brand:** {', '.join(skill['Brand']) if skill['Brand'] else '—'}<br>
            **Category:** {skill['Category'] or '—'}
            """, unsafe_allow_html=True)

            col2.markdown(f"""
            **Country:** {', '.join(skill['Country']) if skill['Country'] else '—'}<br>
            **Subcategory:** {skill['Subcategory'] or '—'}
            """, unsafe_allow_html=True)

            col3.markdown(f"""
            **Product:** {', '.join(skill['Product']) if skill['Product'] else '—'}<br>
            **Auth Required:** {'Yes' if skill['NeedsAuth'] else 'No'}
    """, unsafe_allow_html=True)
            st.markdown("### Steps")
            render_tree(skill["Steps"])
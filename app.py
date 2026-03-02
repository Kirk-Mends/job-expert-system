# import streamlit as st

# # ============================================================
# # ENGINE LOGIC (from your original project)
# # ============================================================

# # ---------- base_positions.py ----------
# BASE_POSITIONS = {
#     "Entry-Level Python Engineer": {
#         "required_skills": [
#             "Python coursework",
#             "Software Engineering coursework"
#         ],
#         "desired_skills": [
#             "Agile coursework"
#         ],
#         "qualifications": [
#             "Bachelor in a CS-related field"
#         ]
#     },

#     "Python Engineer": {
#         "required_skills": [
#             "3 years Python development",
#             "1 year data development",
#             "Experience in Agile projects"
#         ],
#         "desired_skills": [
#             "Used Git"
#         ],
#         "qualifications": [
#             "Bachelor in a CS-related field"
#         ]
#     },

#     "Project Manager (PMI Lean)": {
#         "required_skills": [
#             "3 years managing software projects",
#             "2 years experience in Agile projects"
#         ],
#         "desired_skills": [],
#         "qualifications": [
#             "PMI Lean Project Management Certification"
#         ]
#     },

#     "Senior Knowledge Engineer": {
#         "required_skills": [
#             "4 years using Python to develop",
#             "2 years developing Expert Systems",
#             "2 years data architecture and data development"
#         ],
#         "desired_skills": [],
#         "qualifications": [
#             "Masters or PhD in a CS-related field"
#         ]
#     },

#     "Director of Data & AI": {
#         "required_skills": [
#             "5 years managing software projects",
#             "4 years data architecture and data development",
#             "3 years in Agile projects"
#         ],
#         "desired_skills": [],
#         "qualifications": [
#             "Masters or PhD in a CS-related field"
#         ]
#     }
# }

# # ---------- degree_rules.py ----------
# DEGREE_LEVELS = [
#     "High School",
#     "Associate",
#     "Bachelor",
#     "Masters",
#     "PhD",
# ]

# DEGREE_LEVEL_RANK = {
#     "High School": 1,
#     "Associate": 2,
#     "Bachelor": 3,
#     "Masters": 4,
#     "PhD": 5,
# }

# FIELDS = [
#     "Does not apply",
#     "Computer Science",
#     "Software Engineering",
#     "Information Systems",
#     "Information Technology",
#     "Data Science",
#     "Cybersecurity",
#     "Computer Engineering",
#     "Artificial Intelligence",
#     "Machine Learning",
#     "Mathematics",
#     "Statistics",
#     "Electrical Engineering",
#     "Other",
# ]

# CS_EQUIV_FIELDS = {
#     "computer science",
#     "software engineering",
#     "information systems",
#     "information technology",
#     "data science",
#     "cybersecurity",
#     "computer engineering",
#     "artificial intelligence",
#     "machine learning",
# }

# def normalize(field):
#     return field.strip().lower()

# def has_cs_any(fields):
#     print("[DEBUG] has_cs_any() input fields:", fields)
#     result = any(normalize(f) in CS_EQUIV_FIELDS for f in fields)
#     print("[DEBUG] has_cs_any() result:", result)
#     return result

# def has_cs_masters_or_phd(fields):
#     normalized = [normalize(f) for f in fields]
#     print("[DEBUG] has_cs_masters_or_phd() normalized:", normalized)
#     result = any(f in CS_EQUIV_FIELDS for f in normalized)
#     print("[DEBUG] has_cs_masters_or_phd() result:", result)
#     return result

# # ---------- validation.py ----------
# def normalize_text(text: str):
#     return text.strip().lower().replace("\n", "").replace("\r", "")

# def validate_degree_level_text(text: str):
#     if text not in DEGREE_LEVELS:
#         return False, (
#             "Please choose a valid degree such as High School, Associate, Bachelor, Masters, PhD."
#         )
#     return True, ""

# def validate_field_text(text: str):
#     if text.strip() == "":
#         return False, ""

#     normalized = normalize_text(text)
#     valid_normalized = [normalize_text(f) for f in FIELDS]

#     if normalized not in valid_normalized:
#         return False, (
#             "Please type the full field name such as Computer Science. "
#             "Abbreviations like CS are not accepted."
#         )

#     return True, ""

# def validate_years_dict(years_dict):
#     for key, value in years_dict.items():
#         if value == "":
#             return False, "All experience fields must contain a whole number (0 or greater)."
#         if not value.isdigit():
#             return False, "Please enter only whole numbers for years of experience."
#     return True, ""

# # ---------- evaluation.py ----------
# def evaluate_applicant(a):
#     print("\n================ EVALUATION DEBUG ================")
#     print("Degree Level:", a.get("degree_level"))
#     print("Degree Fields:", a.get("degree_fields"))
#     print("Years Python:", a.get("years_python"))
#     print("Years Data:", a.get("years_data"))
#     print("Years Agile:", a.get("years_agile"))
#     print("Years Manage:", a.get("years_manage"))
#     print("Years Expert:", a.get("years_expert"))
#     print("Years Data Arch:", a.get("years_data_arch"))
#     print("Used Git:", a.get("used_git"))
#     print("Python Coursework:", a.get("python_course"))
#     print("SE Coursework:", a.get("se_course"))
#     print("PMI Lean:", a.get("pmi_lean"))
#     print("=================================================\n")

#     degree_level = a["degree_level"]
#     fields = a["degree_fields"]

#     level_rank = DEGREE_LEVEL_RANK.get(degree_level, 0)
#     cs_any = has_cs_any(fields)

#     normalized_fields = [f.lower() for f in fields]
#     math_or_stats = any(f in ["mathematics", "statistics"] for f in normalized_fields)

#     python_course = a.get("python_course", False)
#     se_course = a.get("se_course", False)

#     years_python = a["years_python"]
#     years_data = a["years_data"]
#     years_agile = a["years_agile"]
#     years_manage = a["years_manage"]
#     years_expert = a["years_expert"]
#     years_data_arch = a["years_data_arch"]
#     pmi_lean = a["pmi_lean"]

#     positions = []

#     # Entry-Level Python Engineer
#     positions.append({
#         "name": "Entry-Level Python Engineer",
#         "requirements": [
#             ("Minimum degree: Bachelor", level_rank >= DEGREE_LEVEL_RANK["Bachelor"]),
#             (
#                 "CS-related degree OR Math/Statistics OR Python + SE coursework",
#                 cs_any or math_or_stats or (python_course and se_course)
#             ),
#         ],
#     })

#     # Python Engineer
#     positions.append({
#         "name": "Python Engineer",
#         "requirements": [
#             ("Minimum degree: Bachelor", level_rank >= DEGREE_LEVEL_RANK["Bachelor"]),
#             ("Any CS-related degree field", cs_any),
#             ("At least 3 years Python development", years_python >= 3),
#             ("At least 1 year data development", years_data >= 1),
#             ("Experience in Agile projects", years_agile >= 1),
#         ],
#     })

#     # Project Manager (PMI Lean)
#     positions.append({
#         "name": "Project Manager (PMI Lean)",
#         "requirements": [
#             ("PMI Lean Project Management Certification", pmi_lean),
#             ("At least 3 years managing software projects", years_manage >= 3),
#             ("At least 2 years experience in Agile projects", years_agile >= 2),
#         ],
#     })

#     # Senior Knowledge Engineer
#     positions.append({
#         "name": "Senior Knowledge Engineer",
#         "requirements": [
#             ("Minimum degree: Masters or PhD", level_rank >= DEGREE_LEVEL_RANK["Masters"]),
#             ("Masters or PhD field is CS-related", has_cs_masters_or_phd(fields)),
#             ("At least 4 years using Python to develop", years_python >= 4),
#             ("At least 2 years developing Expert Systems", years_expert >= 2),
#             ("At least 2 years data architecture and data development", years_data_arch >= 2),
#         ],
#     })

#     # Director of Data & AI
#     positions.append({
#         "name": "Director of Data & AI",
#         "requirements": [
#             ("Minimum degree: Masters or PhD", level_rank >= DEGREE_LEVEL_RANK["Masters"]),
#             ("Any CS-related degree field", cs_any),
#             ("At least 5 years managing software projects", years_manage >= 5),
#             ("At least 4 years data architecture and data development", years_data_arch >= 4),
#             ("At least 3 years in Agile projects", years_agile >= 3),
#         ],
#     })

#     qualified = []
#     not_qualified = []

#     for pos in positions:
#         missing = [desc for desc, ok in pos["requirements"] if not ok]
#         if not missing:
#             qualified.append(pos["name"])
#         else:
#             not_qualified.append((pos["name"], missing))

#     return qualified, not_qualified

# # ---------- results explanation (from ResultsPage) ----------
# def get_qualification_reason(role_name, applicant_data):
#     degree_fields = [f.lower() for f in applicant_data.get("degree_fields", [])]
#     python_course = applicant_data.get("python_course", False)
#     se_course = applicant_data.get("se_course", False)

#     if role_name == "Entry-Level Python Engineer":
#         if any(f in [
#             "computer science", "software engineering", "information systems",
#             "data science", "cybersecurity"
#         ] for f in degree_fields):
#             return "You qualified because you have a CS-related degree field."

#         if any(f in ["mathematics", "statistics"] for f in degree_fields):
#             return (
#                 "You qualified because Mathematics and Statistics are accepted as "
#                 "technical fields for entry-level software roles."
#             )

#         if python_course and se_course:
#             return (
#                 "You qualified because you completed both Python and Software Engineering coursework, "
#                 "which satisfies the entry-level technical foundation requirement even without a CS-related degree."
#             )

#         return "You met the minimum requirements for this role."

#     return "You met all required qualifications for this role."


# # ============================================================
# # STREAMLIT APP (UI LAYER)
# # ============================================================

# st.set_page_config(
#     page_title="Job Application Expert System",
#     page_icon="🎓",
#     layout="wide",
# )

# if "step" not in st.session_state:
#     st.session_state.step = 0
# if "education_data" not in st.session_state:
#     st.session_state.education_data = {}
# if "experience_data" not in st.session_state:
#     st.session_state.experience_data = {}
# if "results" not in st.session_state:
#     st.session_state.results = None

# # ---------- Sidebar summary (like SummaryPanel) ----------
# with st.sidebar:
#     st.markdown("### Summary")

#     edu = st.session_state.education_data
#     exp = st.session_state.experience_data

#     degree_level = edu.get("degree_level", "—")
#     fields = ", ".join(edu.get("degree_fields", [])) or "—"
#     coursework = []
#     if edu.get("python_course"):
#         coursework.append("Python")
#     if edu.get("se_course"):
#         coursework.append("Software Eng.")
#     if edu.get("agile_course"):
#         coursework.append("Agile")
#     coursework_text = ", ".join(coursework) if coursework else "—"
#     pmi_text = "Yes" if edu.get("pmi_lean") else "No" if "pmi_lean" in edu else "—"

#     st.write(f"**Degree:** {degree_level}")
#     st.write(f"**Fields:** {fields}")
#     st.write(f"**Coursework:** {coursework_text}")
#     st.write(f"**PMI Lean:** {pmi_text}")

#     if exp:
#         exp_str = ", ".join(f"{k}: {v} yrs" for k, v in exp.items())
#     else:
#         exp_str = "—"
#     st.write(f"**Experience:** {exp_str}")

# # ---------- Step 0: Welcome ----------
# if st.session_state.step == 0:
#     st.title("Job Application Expert System")

#     st.write(
#         "This expert system evaluates your qualifications for several technical and management roles."
#     )

#     st.markdown(
#         """
#         **Roles assessed:**
#         - Entry-Level Python Engineer  
#         - Python Engineer  
#         - Project Manager (PMI Lean)  
#         - Senior Knowledge Engineer  
#         - Director of Data & AI
#         """
#     )

#     col1, col2, col3 = st.columns(3)
#     with col1:
#         st.subheader("Education")
#         st.write("Enter your highest degree and field of study.")
#     with col2:
#         st.subheader("Experience")
#         st.write("Provide your years of experience in key areas.")
#     with col3:
#         st.subheader("Skills")
#         st.write("Tell us about your technical skills and certifications.")

#     if st.button("Start"):
#         st.session_state.step = 1
#         st.rerun()

# # ---------- Step 1: Education (EducationPage) ----------
# elif st.session_state.step == 1:
#     st.header("Education")

#     col_main, col_spacer = st.columns([3, 1])

#     with col_main:
#         degree_level = st.selectbox(
#             "What is your highest level of education completed?",
#             DEGREE_LEVELS,
#             index=DEGREE_LEVELS.index(
#                 st.session_state.education_data.get("degree_level", DEGREE_LEVELS[0])
#             ) if st.session_state.education_data.get("degree_level") in DEGREE_LEVELS else 0,
#         )

#         ok_degree, msg_degree = validate_degree_level_text(degree_level)
#         if not ok_degree:
#             st.error(msg_degree)

#         st.markdown("**What field(s) of study did you complete?**")
#         default_fields = st.session_state.education_data.get("degree_fields", [])
#         degree_fields = st.multiselect(
#             "Select one or more fields",
#             FIELDS,
#             default=default_fields,
#             help="Choose the fields that best match your degrees.",
#         )

#         field_error = ""
#         if not degree_fields:
#             field_error = "Please select at least one field of study."
#             st.error(field_error)

#         st.markdown("**Relevant coursework**")
#         python_course = st.checkbox(
#             "Python coursework",
#             value=st.session_state.education_data.get("python_course", False),
#         )
#         se_course = st.checkbox(
#             "Software Engineering coursework",
#             value=st.session_state.education_data.get("se_course", False),
#         )
#         agile_course = st.checkbox(
#             "Agile course (Optional)",
#             value=st.session_state.education_data.get("agile_course", False),
#         )

#         st.markdown("**Certification**")
#         pmi_lean = st.checkbox(
#             "I have PMI Lean Project Management Certification",
#             value=st.session_state.education_data.get("pmi_lean", False),
#         )

#         col_back, col_next = st.columns([1, 1])
#         with col_back:
#             if st.button("Back"):
#                 st.session_state.step = 0
#                 st.rerun()
#         with col_next:
#             disabled = not (ok_degree and degree_fields)
#             if st.button("Next", disabled=disabled):
#                 st.session_state.education_data = {
#                     "degree_level": degree_level,
#                     "degree_fields": degree_fields,
#                     "python_course": python_course,
#                     "se_course": se_course,
#                     "agile_course": agile_course,
#                     "pmi_lean": pmi_lean,
#                 }
#                 st.session_state.step = 2
#                 st.rerun()

# # ---------- Step 2: Experience (ExperiencePage) ----------
# elif st.session_state.step == 2:
#     st.header("Experience and Skills")
#     st.write("Please enter your years of experience in the areas below.")

#     ed = st.session_state.education_data
#     if not ed:
#         st.warning("Please complete the Education step first.")
#         if st.button("Go to Education"):
#             st.session_state.step = 1
#             st.rerun()

#     def years_input(label, key, default=0):
#         return st.number_input(
#             label,
#             min_value=0,
#             max_value=50,
#             step=1,
#             value=int(st.session_state.experience_data.get(key, default)),
#             key=key,
#         )

#     years_python = years_input("Years using Python to develop", "years_python")
#     years_data = years_input("Years data development", "years_data")
#     years_agile = years_input("Years in Agile projects", "years_agile")
#     years_manage = years_input("Years managing software projects", "years_manage")
#     years_expert = years_input("Years developing Expert Systems", "years_expert")
#     years_data_arch = years_input("Years data architecture and data development", "years_data_arch")

#     st.markdown("**Skills**")
#     used_git = st.checkbox(
#         "Used Git",
#         value=st.session_state.experience_data.get("used_git", False),
#     )
#     other_skill = st.checkbox(
#         "Other relevant tools or platforms",
#         value=st.session_state.experience_data.get("other_skill", False),
#     )

#     # Simple validation: all years are non-negative ints (Streamlit enforces this)
#     all_ok = True  # with number_input + min_value=0, this is always true

#     col_back, col_submit = st.columns([1, 1])
#     with col_back:
#         if st.button("Back"):
#             st.session_state.step = 1
#             st.rerun()
#     with col_submit:
#         if st.button("Submit", disabled=not all_ok):
#             st.session_state.experience_data = {
#                 "years_python": years_python,
#                 "years_data": years_data,
#                 "years_agile": years_agile,
#                 "years_manage": years_manage,
#                 "years_expert": years_expert,
#                 "years_data_arch": years_data_arch,
#                 "used_git": used_git,
#                 "other_skill": other_skill,
#             }

#             applicant = {
#                 **st.session_state.education_data,
#                 **st.session_state.experience_data,
#             }

#             qualified, not_qualified = evaluate_applicant(applicant)
#             st.session_state.results = (qualified, not_qualified, applicant)
#             st.session_state.step = 3
#             st.rerun()

# # ---------- Step 3: Results (ResultsPage) ----------
# elif st.session_state.step == 3:
#     st.header("Evaluation Results")

#     if not st.session_state.results:
#         st.warning("No evaluation found. Please complete the previous steps.")
#     else:
#         qualified, not_qualified, applicant_data = st.session_state.results

#         degree_level = applicant_data.get("degree_level", "N/A")
#         fields = ", ".join(applicant_data.get("degree_fields", []))

#         st.markdown(
#             f"**Applicant Education:** {degree_level} in {fields or 'N/A'}  \n"
#             f"**Summary:** You qualify for {len(qualified)} position(s) and "
#             f"do not qualify for {len(not_qualified)} position(s)."
#         )

#         # Qualified roles
#         if qualified:
#             st.subheader("Qualified Positions")
#             for role in qualified:
#                 explanation = get_qualification_reason(role, applicant_data)
#                 st.markdown(f"**{role}**")
#                 st.write("You meet all required qualifications for this role.")
#                 st.markdown(f"*{explanation}*")

#                 role_info = BASE_POSITIONS.get(role, {})
#                 required = role_info.get("required_skills", [])
#                 desired = role_info.get("desired_skills", [])
#                 qualifications = role_info.get("qualifications", [])

#                 with st.expander("Role overview"):
#                     if required:
#                         st.markdown("**Required Skills:**")
#                         for r in required:
#                             st.write(f"- {r}")
#                     if desired:
#                         st.markdown("**Desired Skills (not required):**")
#                         for d in desired:
#                             st.write(f"- {d}")
#                     if qualifications:
#                         st.markdown("**Required Qualifications:**")
#                         for q in qualifications:
#                             st.write(f"- {q}")
#         else:
#             st.subheader("Qualified Positions")
#             st.write("You do not currently qualify for any of the defined positions.")

#         # Not qualified roles
#         if not_qualified:
#             st.subheader("Positions You Do Not Currently Qualify For")
#             for role, missing in not_qualified:
#                 st.markdown(f"**{role}**")
#                 st.markdown("**Missing Required Qualifications:**")
#                 for m in missing:
#                     st.write(f"- {m}")

#                 role_info = BASE_POSITIONS.get(role, {})
#                 required = role_info.get("required_skills", [])
#                 desired = role_info.get("desired_skills", [])
#                 qualifications = role_info.get("qualifications", [])

#                 with st.expander("Role overview"):
#                     if required:
#                         st.markdown("**Required Skills:**")
#                         for r in required:
#                             st.write(f"- {r}")
#                     if desired:
#                         st.markdown("**Desired Skills (not required):**")
#                         for d in desired:
#                             st.write(f"- {d}")
#                     if qualifications:
#                         st.markdown("**Required Qualifications:**")
#                         for q in qualifications:
#                             st.write(f"- {q}")

#     if st.button("Restart"):
#         st.session_state.step = 0
#         st.session_state.education_data = {}
#         st.session_state.experience_data = {}
#         st.session_state.results = None
#         st.rerun()











import streamlit as st

# Base job definitions
BASE_POSITIONS = {
    "Entry-Level Python Engineer": {
        "required_skills": [
            "Python coursework",
            "Software Engineering coursework"
        ],
        "desired_skills": [
            "Agile coursework"
        ],
        "qualifications": [
            "Bachelor in a CS-related field"
        ]
    },

    "Python Engineer": {
        "required_skills": [
            "3 years Python development",
            "1 year data development",
            "Experience in Agile projects"
        ],
        "desired_skills": [
            "Used Git"
        ],
        "qualifications": [
            "Bachelor in a CS-related field"
        ]
    },

    "Project Manager (PMI Lean)": {
        "required_skills": [
            "3 years managing software projects",
            "2 years experience in Agile projects"
        ],
        "desired_skills": [],
        "qualifications": [
            "PMI Lean Project Management Certification"
        ]
    },

    "Senior Knowledge Engineer": {
        "required_skills": [
            "4 years using Python to develop",
            "2 years developing Expert Systems",
            "2 years data architecture and data development"
        ],
        "desired_skills": [],
        "qualifications": [
            "Masters or PhD in a CS-related field"
        ]
    },

    "Director of Data & AI": {
        "required_skills": [
            "5 years managing software projects",
            "4 years data architecture and data development",
            "3 years in Agile projects"
        ],
        "desired_skills": [],
        "qualifications": [
            "Masters or PhD in a CS-related field"
        ]
    }
}

# Degree options
DEGREE_LEVELS = [
    "High School",
    "Associate",
    "Bachelor",
    "Masters",
    "PhD",
]

DEGREE_LEVEL_RANK = {
    "High School": 1,
    "Associate": 2,
    "Bachelor": 3,
    "Masters": 4,
    "PhD": 5,
}

# Degree fields
FIELDS = [
    "Does not apply",
    "Computer Science",
    "Software Engineering",
    "Information Systems",
    "Information Technology",
    "Data Science",
    "Cybersecurity",
    "Computer Engineering",
    "Artificial Intelligence",
    "Machine Learning",
    "Mathematics",
    "Statistics",
    "Electrical Engineering",
    "Other",
]

# CS‑related fields
CS_EQUIV_FIELDS = {
    "computer science",
    "software engineering",
    "information systems",
    "information technology",
    "data science",
    "cybersecurity",
    "computer engineering",
    "artificial intelligence",
    "machine learning",
}

# Field normalization
def normalize(field):
    return field.strip().lower()

# Check if any field is CS‑related
def has_cs_any(fields):
    print("[DEBUG] has_cs_any() input fields:", fields)
    result = any(normalize(f) in CS_EQUIV_FIELDS for f in fields)
    print("[DEBUG] has_cs_any() result:", result)
    return result

# Check if Masters/PhD field is CS‑related
def has_cs_masters_or_phd(fields):
    normalized = [normalize(f) for f in fields]
    print("[DEBUG] has_cs_masters_or_phd() normalized:", normalized)
    result = any(f in CS_EQUIV_FIELDS for f in normalized)
    print("[DEBUG] has_cs_masters_or_phd() result:", result)
    return result

# Text normalization
def normalize_text(text: str):
    return text.strip().lower().replace("\n", "").replace("\r", "")

# Validate degree level
def validate_degree_level_text(text: str):
    if text not in DEGREE_LEVELS:
        return False, (
            "Please choose a valid degree such as High School, Associate, Bachelor, Masters, PhD."
        )
    return True, ""

# Validate field text
def validate_field_text(text: str):
    if text.strip() == "":
        return False, ""

    normalized = normalize_text(text)
    valid_normalized = [normalize_text(f) for f in FIELDS]

    if normalized not in valid_normalized:
        return False, (
            "Please type the full field name such as Computer Science. "
            "Abbreviations like CS are not accepted."
        )

    return True, ""

# Validate experience years
def validate_years_dict(years_dict):
    for key, value in years_dict.items():
        if value == "":
            return False, "All experience fields must contain a whole number (0 or greater)."
        if not value.isdigit():
            return False, "Please enter only whole numbers for years of experience."
    return True, ""
# Applicant evaluation
def evaluate_applicant(a):
    print("\n================ EVALUATION DEBUG ================")
    print("Degree Level:", a.get("degree_level"))
    print("Degree Fields:", a.get("degree_fields"))
    print("Years Python:", a.get("years_python"))
    print("Years Data:", a.get("years_data"))
    print("Years Agile:", a.get("years_agile"))
    print("Years Manage:", a.get("years_manage"))
    print("Years Expert:", a.get("years_expert"))
    print("Years Data Arch:", a.get("years_data_arch"))
    print("Used Git:", a.get("used_git"))
    print("Python Coursework:", a.get("python_course"))
    print("SE Coursework:", a.get("se_course"))
    print("PMI Lean:", a.get("pmi_lean"))
    print("=================================================\n")

    degree_level = a["degree_level"]
    fields = a["degree_fields"]

    level_rank = DEGREE_LEVEL_RANK.get(degree_level, 0)
    cs_any = has_cs_any(fields)

    normalized_fields = [f.lower() for f in fields]
    math_or_stats = any(f in ["mathematics", "statistics"] for f in normalized_fields)

    python_course = a.get("python_course", False)
    se_course = a.get("se_course", False)

    years_python = a["years_python"]
    years_data = a["years_data"]
    years_agile = a["years_agile"]
    years_manage = a["years_manage"]
    years_expert = a["years_expert"]
    years_data_arch = a["years_data_arch"]
    pmi_lean = a["pmi_lean"]

    positions = []

    # Entry-Level Python Engineer
    positions.append({
        "name": "Entry-Level Python Engineer",
        "requirements": [
            ("Minimum degree: Bachelor", level_rank >= DEGREE_LEVEL_RANK["Bachelor"]),
            (
                "CS-related degree OR Math/Statistics OR Python + SE coursework",
                cs_any or math_or_stats or (python_course and se_course)
            ),
        ],
    })

    # Python Engineer
    positions.append({
        "name": "Python Engineer",
        "requirements": [
            ("Minimum degree: Bachelor", level_rank >= DEGREE_LEVEL_RANK["Bachelor"]),
            ("Any CS-related degree field", cs_any),
            ("At least 3 years Python development", years_python >= 3),
            ("At least 1 year data development", years_data >= 1),
            ("Experience in Agile projects", years_agile >= 1),
        ],
    })

    # Project Manager (PMI Lean)
    positions.append({
        "name": "Project Manager (PMI Lean)",
        "requirements": [
            ("PMI Lean Project Management Certification", pmi_lean),
            ("At least 3 years managing software projects", years_manage >= 3),
            ("At least 2 years experience in Agile projects", years_agile >= 2),
        ],
    })

    # Senior Knowledge Engineer
    positions.append({
        "name": "Senior Knowledge Engineer",
        "requirements": [
            ("Minimum degree: Masters or PhD", level_rank >= DEGREE_LEVEL_RANK["Masters"]),
            ("Masters or PhD field is CS-related", has_cs_masters_or_phd(fields)),
            ("At least 4 years using Python to develop", years_python >= 4),
            ("At least 2 years developing Expert Systems", years_expert >= 2),
            ("At least 2 years data architecture and data development", years_data_arch >= 2),
        ],
    })

    # Director of Data & AI
    positions.append({
        "name": "Director of Data & AI",
        "requirements": [
            ("Minimum degree: Masters or PhD", level_rank >= DEGREE_LEVEL_RANK["Masters"]),
            ("Any CS-related degree field", cs_any),
            ("At least 5 years managing software projects", years_manage >= 5),
            ("At least 4 years data architecture and data development", years_data_arch >= 4),
            ("At least 3 years in Agile projects", years_agile >= 3),
        ],
    })

    qualified = []
    not_qualified = []

    for pos in positions:
        missing = [desc for desc, ok in pos["requirements"] if not ok]
        if not missing:
            qualified.append(pos["name"])
        else:
            not_qualified.append((pos["name"], missing))

    return qualified, not_qualified


# Qualification reasoning
def get_qualification_reason(role_name, applicant_data):
    degree_fields = [f.lower() for f in applicant_data.get("degree_fields", [])]
    python_course = applicant_data.get("python_course", False)
    se_course = applicant_data.get("se_course", False)

    if role_name == "Entry-Level Python Engineer":
        if any(f in [
            "computer science", "software engineering", "information systems",
            "data science", "cybersecurity"
        ] for f in degree_fields):
            return "You qualified because you have a CS-related degree field."

        if any(f in ["mathematics", "statistics"] for f in degree_fields):
            return (
                "You qualified because Mathematics and Statistics are accepted as "
                "technical fields for entry-level software roles."
            )

        if python_course and se_course:
            return (
                "You qualified because you completed both Python and Software Engineering coursework, "
                "which satisfies the entry-level technical foundation requirement even without a CS-related degree."
            )

        return "You met the minimum requirements for this role."

    return "You met all required qualifications for this role."
# Streamlit setup
st.set_page_config(
    page_title="Job Application Expert System",
    page_icon="🎓",
    layout="wide",
)

# Session state
if "step" not in st.session_state:
    st.session_state.step = 0
if "education_data" not in st.session_state:
    st.session_state.education_data = {}
if "experience_data" not in st.session_state:
    st.session_state.experience_data = {}
if "results" not in st.session_state:
    st.session_state.results = None

# Sidebar summary
# Sidebar summary
with st.sidebar:
    st.markdown("### Summary")

    edu = st.session_state.education_data
    exp = st.session_state.experience_data

    degree_level = edu.get("degree_level", "—")
    fields = ", ".join(edu.get("degree_fields", [])) or "—"

    coursework = []
    if edu.get("python_course"):
        coursework.append("Python")
    if edu.get("se_course"):
        coursework.append("Software Eng.")
    if edu.get("agile_course"):
        coursework.append("Agile")
    coursework_text = ", ".join(coursework) if coursework else "—"

    pmi_text = "Yes" if edu.get("pmi_lean") else "No" if "pmi_lean" in edu else "—"

    st.write(f"**Degree:** {degree_level}")
    st.write(f"**Fields:** {fields}")
    st.write(f"**Coursework:** {coursework_text}")
    st.write(f"**PMI Lean:** {pmi_text}")

    st.markdown("**Experience:**")

    if exp:
        st.markdown(
            f"""
   • Python: {exp.get("years_python", 0)} year(s)  
   • Data Development: {exp.get("years_data", 0)} year(s)  
   • Agile Projects: {exp.get("years_agile", 0)} year(s)  
   • Project Management: {exp.get("years_manage", 0)} year(s)  
   • Expert Systems: {exp.get("years_expert", 0)} year(s)  
   • Data Architecture: {exp.get("years_data_arch", 0)} year(s)  
   • Used Git: {"Yes" if exp.get("used_git") else "No"}  
   • Other Tools: {"Yes" if exp.get("other_skill") else "No"}  
            """
        )
    else:
        st.write("—")

# Step 0: Welcome
if st.session_state.step == 0:
    st.title("Job Application Expert System")

    st.write(
        "This expert system evaluates your qualifications for several technical and management roles."
    )

    st.markdown(
        """
        **Roles assessed:**
        - Entry-Level Python Engineer  
        - Python Engineer  
        - Project Manager (PMI Lean)  
        - Senior Knowledge Engineer  
        - Director of Data & AI
        """
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Education")
        st.write("Enter your highest degree and field of study.")
    with col2:
        st.subheader("Experience")
        st.write("Provide your years of experience in key areas.")
    with col3:
        st.subheader("Skills")
        st.write("Tell us about your technical skills and certifications.")

    if st.button("Start"):
        st.session_state.step = 1
        st.rerun()
# Step 1: Education
elif st.session_state.step == 1:
    st.header("Education")

    col_main, col_spacer = st.columns([3, 1])

    with col_main:
        degree_level = st.selectbox(
            "What is your highest level of education completed?",
            DEGREE_LEVELS,
            index=DEGREE_LEVELS.index(
                st.session_state.education_data.get("degree_level", DEGREE_LEVELS[0])
            ) if st.session_state.education_data.get("degree_level") in DEGREE_LEVELS else 0,
        )

        ok_degree, msg_degree = validate_degree_level_text(degree_level)
        if not ok_degree:
            st.error(msg_degree)

        st.markdown("**What field(s) of study did you complete?**")
        default_fields = st.session_state.education_data.get("degree_fields", [])
        degree_fields = st.multiselect(
            "Select one or more fields",
            FIELDS,
            default=default_fields,
            help="Choose the fields that best match your degrees.",
        )

        field_error = ""
        if not degree_fields:
            field_error = "Please select at least one field of study."
            st.error(field_error)

        st.markdown("**Relevant coursework**")
        python_course = st.checkbox(
            "Python coursework",
            value=st.session_state.education_data.get("python_course", False),
        )
        se_course = st.checkbox(
            "Software Engineering coursework",
            value=st.session_state.education_data.get("se_course", False),
        )
        agile_course = st.checkbox(
            "Agile course (Optional)",
            value=st.session_state.education_data.get("agile_course", False),
        )

        st.markdown("**Certification**")
        pmi_lean = st.checkbox(
            "I have PMI Lean Project Management Certification",
            value=st.session_state.education_data.get("pmi_lean", False),
        )

        col_back, col_next = st.columns([1, 1])
        with col_back:
            if st.button("Back"):
                st.session_state.step = 0
                st.rerun()
        with col_next:
            disabled = not (ok_degree and degree_fields)
            if st.button("Next", disabled=disabled):
                st.session_state.education_data = {
                    "degree_level": degree_level,
                    "degree_fields": degree_fields,
                    "python_course": python_course,
                    "se_course": se_course,
                    "agile_course": agile_course,
                    "pmi_lean": pmi_lean,
                }
                st.session_state.step = 2
                st.rerun()
# Step 2: Experience and Skills
elif st.session_state.step == 2:
    st.header("Experience and Skills")
    st.write("Please enter your years of experience in the areas below.")

    ed = st.session_state.education_data
    if not ed:
        st.warning("Please complete the Education step first.")
        if st.button("Go to Education"):
            st.session_state.step = 1
            st.rerun()

    def years_input(label, key, default=0):
        return st.number_input(
            label,
            min_value=0,
            max_value=50,
            step=1,
            value=int(st.session_state.experience_data.get(key, default)),
            key=key,
        )

    years_python = years_input("Years using Python to develop", "years_python")
    years_data = years_input("Years data development", "years_data")
    years_agile = years_input("Years in Agile projects", "years_agile")
    years_manage = years_input("Years managing software projects", "years_manage")
    years_expert = years_input("Years developing Expert Systems", "years_expert")
    years_data_arch = years_input("Years data architecture and data development", "years_data_arch")

    st.markdown("**Skills**")
    used_git = st.checkbox(
        "Used Git",
        value=st.session_state.experience_data.get("used_git", False),
    )
    other_skill = st.checkbox(
        "Other relevant tools or platforms",
        value=st.session_state.experience_data.get("other_skill", False),
    )

    all_ok = True  # Streamlit enforces valid numbers

    col_back, col_submit = st.columns([1, 1])
    with col_back:
        if st.button("Back"):
            st.session_state.step = 1
            st.rerun()
    with col_submit:
        if st.button("Submit", disabled=not all_ok):
            st.session_state.experience_data = {
                "years_python": years_python,
                "years_data": years_data,
                "years_agile": years_agile,
                "years_manage": years_manage,
                "years_expert": years_expert,
                "years_data_arch": years_data_arch,
                "used_git": used_git,
                "other_skill": other_skill,
            }

            applicant = {
                **st.session_state.education_data,
                **st.session_state.experience_data,
            }

            qualified, not_qualified = evaluate_applicant(applicant)
            st.session_state.results = (qualified, not_qualified, applicant)
            st.session_state.step = 3
            st.rerun()
# Step 3: Results
elif st.session_state.step == 3:
    st.header("Evaluation Results")

    if not st.session_state.results:
        st.warning("No evaluation found. Please complete the previous steps.")
    else:
        qualified, not_qualified, applicant_data = st.session_state.results

        degree_level = applicant_data.get("degree_level", "N/A")
        fields = ", ".join(applicant_data.get("degree_fields", []))

        st.markdown(
            f"**Applicant Education:** {degree_level} in {fields or 'N/A'}  \n"
            f"**Summary:** You qualify for {len(qualified)} position(s) and "
            f"do not qualify for {len(not_qualified)} position(s)."
        )

        # Qualified roles
        if qualified:
            st.subheader("Qualified Positions")
            for role in qualified:
                explanation = get_qualification_reason(role, applicant_data)
                st.markdown(f"**{role}**")
                st.write("You meet all required qualifications for this role.")
                st.markdown(f"*{explanation}*")

                role_info = BASE_POSITIONS.get(role, {})
                required = role_info.get("required_skills", [])
                desired = role_info.get("desired_skills", [])
                qualifications = role_info.get("qualifications", [])

                with st.expander("Role overview"):
                    if required:
                        st.markdown("**Required Skills:**")
                        for r in required:
                            st.write(f"- {r}")
                    if desired:
                        st.markdown("**Desired Skills (not required):**")
                        for d in desired:
                            st.write(f"- {d}")
                    if qualifications:
                        st.markdown("**Required Qualifications:**")
                        for q in qualifications:
                            st.write(f"- {q}")
        else:
            st.subheader("Qualified Positions")
            st.write("You do not currently qualify for any of the defined positions.")

        # Not qualified roles
        if not_qualified:
            st.subheader("Positions You Do Not Currently Qualify For")
            for role, missing in not_qualified:
                st.markdown(f"**{role}**")
                st.markdown("**Missing Required Qualifications:**")
                for m in missing:
                    st.write(f"- {m}")

                role_info = BASE_POSITIONS.get(role, {})
                required = role_info.get("required_skills", [])
                desired = role_info.get("desired_skills", [])
                qualifications = role_info.get("qualifications", [])

                with st.expander("Role overview"):
                    if required:
                        st.markdown("**Required Skills:**")
                        for r in required:
                            st.write(f"- {r}")
                    if desired:
                        st.markdown("**Desired Skills (not required):**")
                        for d in desired:
                            st.write(f"- {d}")
                    if qualifications:
                        st.markdown("**Required Qualifications:**")
                        for q in qualifications:
                            st.write(f"- {q}")

    # Restart logic
    if st.button("Restart"):
        st.session_state.step = 0
        st.session_state.education_data = {}
        st.session_state.experience_data = {}
        st.session_state.results = None
        st.rerun()

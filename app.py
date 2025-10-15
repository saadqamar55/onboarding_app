import streamlit as st
import json
import os

st.set_page_config(page_title="User Onboarding", page_icon="💬", layout="centered")

st.title(" User Onboarding Form")

# Function to append data as JSON string
def save_data(data, file_path="onboarding_data.txt"):
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(data) + "\n")

st.write("### Section 1: Your Professional Identity & Foundation")
gender = st.radio("Select Gender", ["Male", "Female", "Other"])
age = st.number_input("Enter your age", min_value=10, max_value=100, step=1)
resume_link = st.text_input("LinkedIn Profile or Resume URL")
elevator_pitch = st.text_area("Your Elevator Pitch (max 500 chars)", max_chars=500)

st.write("#### Core Strengths")
core_strengths = []
for i in range(1, 4):
    core_strengths.append(st.text_input(f"Core Strength {i}"))

st.write("### Section 2: Your Core Objectives (The 'Why')")
objectives = [
    "Raising capital for my startup",
    "Finding investment opportunities (as a VC, angel, etc.)",
    "Generating qualified sales leads for my business",
    "Finding a mentor or career advisor",
    "Offering mentorship to others",
    "Exploring strategic partnerships or collaborations",
    "Recruiting for a key role",
    "General learning and professional development"
]
selected_objectives = st.multiselect("Select your core objectives", objectives)

goal_details = {}

if "Raising capital for my startup" in selected_objectives:
    st.subheader("Raising Capital Details")
    goal_details["funding_stage"] = st.text_input("What is your funding stage?")
    goal_details["target_check_size"] = st.text_input("Target check size?")
    goal_details["key_metrics"] = st.text_input("Key metrics to share?")

if "Finding investment opportunities (as a VC, angel, etc.)" in selected_objectives:
    st.subheader("Investment Opportunities Details")
    goal_details["stage_preference"] = st.multiselect("Stage Preference", ["Pre-seed", "Seed", "Series A", "Series B+", "Revenue-generating", "Still pre-product"])
    goal_details["industry_focus"] = st.text_area("Industry Focus Areas (comma-separated)")

if "Generating qualified sales leads for my business" in selected_objectives:
    st.subheader("Lead Generation Details")
    goal_details["ideal_customer"] = st.text_area("Describe your ideal customer profile (ICP)")
    goal_details["purchase_signals"] = st.text_area("What signals indicate a good lead?")

if "Finding a mentor or career advisor" in selected_objectives:
    st.subheader("Mentorship Details")
    goal_details["skills_to_learn"] = st.text_area("What specific skills do you want to learn?")
    goal_details["career_hurdles"] = st.text_area("What career hurdles are you trying to overcome?")

if "Offering mentorship to others" in selected_objectives:
    st.subheader("Offering Mentorship Details")
    goal_details["mentor_areas"] = st.text_area("What areas can you mentor in?")
    goal_details["mentee_type"] = st.text_area("What kind of mentees are you best suited to help?")

if "Exploring strategic partnerships or collaborations" in selected_objectives:
    st.subheader("Strategic Partnership Details")
    goal_details["collaboration_type"] = st.text_area("What kind of collaboration are you seeking?")
    goal_details["ideal_partner"] = st.text_area("Describe your ideal partner profile")

if "Recruiting for a key role" in selected_objectives:
    st.subheader("Recruiting Details")
    goal_details["role_title"] = st.text_input("Role Title & Responsibilities")
    goal_details["qualifications"] = st.text_area("Key Qualifications You're Looking For")
    goal_details["culture_fit"] = st.text_area("Company Culture Fit or Values")

if "General learning and professional development" in selected_objectives:
    st.subheader("Learning & Development Details")
    goal_details["topics"] = st.text_area("Topics You’re Exploring")
    goal_details["learning_style"] = st.multiselect("Preferred Learning Style", ["Podcasts", "Short Articles", "Deep Dives", "Mentorship"])

st.write("### Section 3: Defining Your Ideal Connections (The 'Who')")
preferred_roles = st.text_area("Preferred roles/titles?")
industries_interest = st.text_area("Industries of interest?")
avoid_roles = st.text_area("Avoid these roles/industries (optional)")
desired_qualities = st.text_area("Desired qualities or backgrounds?")
deal_breakers = st.text_area("Deal breakers?")

st.write("### Section 4: Your Networking Style & Preferences (The 'How')")
intro_pacing = st.radio("Preferred volume of introductions", ["Quality over Quantity", "Steady Flow", "Event-based"])
communication_style = st.radio("Communication style", ["Formal and direct", "Casual and conversational", "Data-driven and to the point"])

st.write("### Section 5: Share Anything Else")
additional_notes = st.text_area("Anything else you'd like to share?")

if st.button("Submit"):
    data = {
        "gender": gender,
        "age": age,
        "resume_link": resume_link,
        "elevator_pitch": elevator_pitch,
        "core_strengths": core_strengths,
        "objectives": selected_objectives,
        "goal_details": goal_details,
        "preferred_roles": preferred_roles,
        "industries_interest": industries_interest,
        "avoid_roles": avoid_roles,
        "desired_qualities": desired_qualities,
        "deal_breakers": deal_breakers,
        "intro_pacing": intro_pacing,
        "communication_style": communication_style,
        "additional_notes": additional_notes
    }

    save_data(data)
    st.success("Data saved successfully! Appended to onboarding_data.txt")
    st.json(data)

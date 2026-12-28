import streamlit as st
import sqlite3
import pandas as pd
import PyPDF2
import docx
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Next-Gen Resume Parser & Skill-Gap Analytics", page_icon="🚀", layout="wide")

st.markdown("""<style>
.hero {background: linear-gradient(120deg, #1e3a8a, #6d28d9); padding: 22px 28px; border-radius: 14px; color: white; margin-bottom: 18px;}
.hero h2 {color: white !important; margin: 0 0 5px 0;}
.hero p {color: #e0e7ff; margin: 0;}
.badge-g {display: inline-block; background: #065f46; color: #34d399; padding: 5px 12px; border-radius: 15px; margin: 3px; font-weight: bold;}
.badge-r {display: inline-block; background: #7f1d1d; color: #f87171; padding: 5px 12px; border-radius: 15px; margin: 3px; font-weight: bold;}
.ai-box {background: #1e293b; border-left: 5px solid #8b5cf6; padding: 16px; border-radius: 8px; color: #f1f5f9;}
</style>
<div class="hero">
    <h2>🚀 Next-Gen Resume Parser & Market-Driven Job Recommendation System</h2>
    <p>Skill-Gap Analytics, Profile Radar & Multi-Role Learning Roadmap | B.Tech CSE Final Year Project</p>
</div>""", unsafe_allow_html=True)

conn = sqlite3.connect("job_market.db")
jobs_df = pd.read_sql_query("SELECT * FROM jobs", conn)
conn.close()

learning_resources = {
    "python": "Python for Everybody (Coursera) / Official Python Docs",
    "sql": "SQLBolt Interactive Lessons / Mode SQL Tutorial",
    "excel": "Microsoft Excel Data Analysis Specialization (Coursera)",
    "power bi": "Microsoft Learn: Power BI Data Analyst Path",
    "tableau": "Tableau Public Official Free Training",
    "machine learning": "Machine Learning Specialization by Andrew Ng",
    "deep learning": "DeepLearning.AI TensorFlow Developer Certificate",
    "react": "React Official Interactive Documentation (react.dev)",
    "git": "Git & GitHub Version Control Crash Course",
    "docker": "Docker Getting Started Official Workshop",
    "aws": "AWS Cloud Practitioner Essentials (AWS Skill Builder)",
    "spark": "Apache Spark Fundamentals (Databricks Academy)",
    "kubernetes": "Kubernetes Basics Official Interactive Tutorial",
    "data structures": "Data Structures & Algorithms (GeeksforGeeks)",
    "nlp": "Natural Language Processing Specialization (DeepLearning.AI)"
}

with st.sidebar:
    st.header("📄 1. Upload Resume")
    uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])
    st.info("Supported Formats: PDF and Word (.docx) files.")
    st.markdown("---")
    st.success("● SQLite Database: **Connected**")
    st.success("● NLP Skill Extractor: **Active**")

if uploaded_file is not None:
    resume_text = ""
    if uploaded_file.name.endswith(".pdf"):
        for page in PyPDF2.PdfReader(uploaded_file).pages:
            if page.extract_text():
                resume_text += page.extract_text().lower() + " "
    else:
        for para in docx.Document(uploaded_file).paragraphs:
            resume_text += para.text.lower() + " "

    ats_sections = ["education", "experience", "projects", "skills", "email", "github", "linkedin"]
    action_verbs = ["developed", "built", "analyzed", "designed", "implemented", "managed", "created"]
    found_sections = [sec for sec in ats_sections if sec in resume_text]
    found_verbs = [v for v in action_verbs if v in resume_text]

    ats_pct = int((len(found_sections) / len(ats_sections)) * 100)
    verb_pct = int((len(found_verbs) / len(action_verbs)) * 100)
    ats_score = int((len(found_sections) / len(ats_sections)) * 40)

    # Build Multi-Role Table showing BOTH All Required Skills AND Missing Skills
    recommendations = []
    for _, row in jobs_df.iterrows():
        req_skills = [s.strip() for s in row["skills"].split(",")]
        matched = [s for s in req_skills if s in resume_text]
        missing = [s for s in req_skills if s not in resume_text]
        match_pct = int((len(matched) / len(req_skills)) * 100)
        all_req_str = ", ".join([s.upper() for s in req_skills])
        what_to_learn = ", ".join([s.upper() for s in missing]) if missing else "✅ Ready (0 Missing)"
        recommendations.append({
            "Job Role": row["role"],
            "Match (%)": match_pct,
            "Avg Salary (LPA)": row["avg_salary_lpa"],
            "All Required Skills For This Job": all_req_str,
            "What Else You Need To Learn": what_to_learn
        })

    rec_df = pd.DataFrame(recommendations).sort_values(by="Match (%)", ascending=False)
    best_role = rec_df["Job Role"].values.item(0)
    best_match_pct = rec_df["Match (%)"].values.item(0)

    st.success(f"🏆 Top Recommended Role Based on Your Profile: **{best_role}** ({best_match_pct}% Skill Match)")

    st.subheader("🎯 Detailed Skill-Gap & Market Analytics")
    default_index = list(jobs_df["role"]).index(best_role)
    selected_role = st.selectbox("Select a Target Job Role to analyze:", jobs_df["role"], index=default_index)

    role_row = jobs_df[jobs_df["role"] == selected_role]
    required_skills = [s.strip() for s in role_row["skills"].values.item(0).split(",")]
    avg_salary = role_row["avg_salary_lpa"].values.item(0)
    top_cities = role_row["top_cities"].values.item(0)
    demand_level = role_row["demand_level"].values.item(0)

    matched_skills = [skill for skill in required_skills if skill in resume_text]
    missing_skills = [skill for skill in required_skills if skill not in resume_text]

    skill_pct = int((len(matched_skills) / len(required_skills)) * 100)
    skill_score = int((len(matched_skills) / len(required_skills)) * 60)
    total_resume_score = ats_score + skill_score

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Overall Resume Score", f"{total_resume_score} / 100", f"ATS: {ats_score}/40 | Skills: {skill_score}/60")
    m2.metric("Average Market Salary", f"₹ {avg_salary} LPA")
    m3.metric("Market Demand", demand_level)
    m4.metric("Skills Matched", f"{len(matched_skills)} of {len(required_skills)}")

    st.info(f"📍 **Top Hiring Hubs in India:** {top_cities}")

    # ROW 1: Large Clear Profile Radar + Skill-Gap Donut Chart
    st.write("---")
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown("### 🕸️ 4-Pillar Candidate Profile Radar")
        fig_radar = go.Figure(data=go.Scatterpolar(
            r=[skill_pct, ats_pct, verb_pct, best_match_pct],
            theta=["Technical Skills", "ATS Structure", "Action Verbs", "Role Compatibility"],
            fill="toself",
            line=dict(color="#8b5cf6", width=3),
            fillcolor="rgba(139, 92, 246, 0.35)"
        ))
        fig_radar.update_layout(
            polar=dict(
                bgcolor="rgba(30, 41, 59, 0.7)",
                radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(size=10, color="#cbd5e1"), gridcolor="#475569"),
                angularaxis=dict(tickfont=dict(size=13, color="#ffffff"), gridcolor="#475569")
            ),
            showlegend=False,
            height=420,
            margin=dict(l=90, r=90, t=40, b=40)
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    with chart_col2:
        st.markdown("### 📊 Skill-Gap Analytics Matrix")
        gap_data = pd.DataFrame({
            "Category": ["Skills You Have", "Missing Skills (Gap)"],
            "Count": [len(matched_skills), len(missing_skills)]
        })
        fig_pie = px.pie(
            gap_data,
            names="Category",
            values="Count",
            hole=0.45,
            color="Category",
            color_discrete_map={"Skills You Have": "#10b981", "Missing Skills (Gap)": "#ef4444"}
        )
        fig_pie.update_layout(height=420, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_pie, use_container_width=True)

    # ROW 2: Matched Skills & What You Need To Learn
    st.write("---")
    detail_col1, detail_col2 = st.columns(2)
    with detail_col1:
        st.subheader("✅ Matched Skills (Found in Your Resume)")
        if matched_skills:
            st.markdown("".join([f'<span class="badge-g">✓ {s.upper()}</span>' for s in matched_skills]), unsafe_allow_html=True)
        else:
            st.write("No matching core skills found for this role.")

    with detail_col2:
        st.subheader(f"❌ What You Need To Learn for {selected_role}")
        if missing_skills:
            st.markdown("".join([f'<span class="badge-r">✗ {s.upper()}</span>' for s in missing_skills]), unsafe_allow_html=True)
            st.write("")
            for s in missing_skills:
                resource = learning_resources.get(s, f"Complete {s.title()} Certification Course (Coursera / Udemy)")
                st.write(f"📚 **Learn {s.upper()}** ➔ *Recommended:* {resource}")
        else:
            st.balloons()
            st.success("🎉 Congratulations! You possess all required skills for this target role.")

    # ROW 3: Complete Multi-Role Skills Table (Required Skills + Missing Skills for EVERY Job)
    st.write("---")
    st.subheader("🧭 Complete Job-Wise Skill Guide: Required Skills & What Else To Learn")
    st.caption("See every job role's full required skill set alongside the exact skills you still need to learn:")
    st.dataframe(rec_df, use_container_width=True, height=450, hide_index=True)

    # ROW 4: Market Salary Benchmark Chart
    st.write("---")
    st.subheader("💰 Live Market Salary Benchmark Across All Roles (INR LPA)")
    fig_bar = px.bar(
        jobs_df.sort_values(by="avg_salary_lpa"),
        x="avg_salary_lpa",
        y="role",
        orientation="h",
        color="avg_salary_lpa",
        color_continuous_scale="Turbo",
        labels={"role": "Job Role", "avg_salary_lpa": "Average Salary (LPA)"}
    )
    fig_bar.update_layout(height=420)
    st.plotly_chart(fig_bar, use_container_width=True)
# AI Summary Box
    gap_msg = f"Focus on learning <b>{', '.join([s.upper() for s in missing_skills])}</b> to qualify for <b>{selected_role}</b> (₹{avg_salary} LPA)." if missing_skills else f"Your resume is 100% skill-ready for <b>{selected_role}</b>!"
    st.markdown(f"""<div class="ai-box">
        <h4>🤖 Smart Career Advisor Summary</h4>
        <p>Your profile matches best with <b>{best_role} ({best_match_pct}%)</b>. {gap_msg}</p>
    </div>""", unsafe_allow_html=True)

    # Downloadable Career Report
    st.write("")
    report_text = f"""NEXT-GEN RESUME PARSER & SKILL-GAP ANALYTICS REPORT
====================================================
Uploaded File: {uploaded_file.name}
Target Job Role: {selected_role}
Overall Resume Score: {total_resume_score}/100 (ATS Score: {ats_score}/40, Skill Score: {skill_score}/60)
Average Market Salary: INR {avg_salary} LPA
Top Hiring Locations: {top_cities}

MATCHED SKILLS ({len(matched_skills)}):
{', '.join([s.upper() for s in matched_skills]) if matched_skills else 'None'}

MISSING SKILLS & LEARNING ROADMAP ({len(missing_skills)}):
{chr(10).join([f'- {s.upper()}: {learning_resources.get(s, "Coursera / Udemy Certification")}' for s in missing_skills]) if missing_skills else 'None - Ready for Role!'}
"""
    st.download_button(
        label="📥 Download Complete Skill-Gap & Career Report (.txt)",
        data=report_text,
        file_name=f"{selected_role.replace(' ', '_')}_Skill_Gap_Report.txt",
        mime="text/plain"
    )

else:
    st.info("👈 **Start Here:** Upload your **PDF or DOCX Resume** in the left sidebar to unlock your **Resume Score, Profile Radar, Skill-Gap Charts & Job-Wise Learning Roadmap**!")

    f1, f2, f3 = st.columns(3)
    with f1:
        st.markdown('<div style="background:#1e293b; border-top:4px solid #3b82f6; padding:18px; border-radius:12px;"><h4 style="color:#60a5fa; margin:0 0 8px 0;">🧠 1. NLP Resume & ATS Audit</h4><p style="color:#cbd5e1; margin:0; font-size:0.92rem;">Extracts skills from PDF/DOCX resumes and evaluates ATS readiness out of 100.</p></div>', unsafe_allow_html=True)
    with f2:
        st.markdown('<div style="background:#1e293b; border-top:4px solid #8b5cf6; padding:18px; border-radius:12px;"><h4 style="color:#a78bfa; margin:0 0 8px 0;">🕸️ 2. 4-Pillar Profile Radar</h4><p style="color:#cbd5e1; margin:0; font-size:0.92rem;">Visualizes Tech Skills, ATS Structure, Action Verbs, and Role Compatibility at a glance.</p></div>', unsafe_allow_html=True)
    with f3:
        st.markdown('<div style="background:#1e293b; border-top:4px solid #10b981; padding:18px; border-radius:12px;"><h4 style="color:#34d399; margin:0 0 8px 0;">🧭 3. Multi-Role Skill Guide</h4><p style="color:#cbd5e1; margin:0; font-size:0.92rem;">Compares your profile across 15 IT roles and shows exact missing skills & courses.</p></div>', unsafe_allow_html=True)

    st.write("")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Tracked IT Roles", f"{len(jobs_df)} Roles", "Live SQLite DB")
    k2.metric("Average Market Salary", f"₹ {round(jobs_df['avg_salary_lpa'].mean(), 1)} LPA", "India Benchmark")
    k3.metric("Highest Role Package", f"₹ {jobs_df['avg_salary_lpa'].max()} LPA", "Cloud Architect")
    k4.metric("Top Hiring Hubs", "6+ Tech Cities", "Bangalore, Pune, Noida")

    st.write("---")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("💰 Live Market Salary Benchmark (LPA)")
        fig_home = px.bar(
            jobs_df.sort_values(by="avg_salary_lpa"),
            x="avg_salary_lpa",
            y="role",
            orientation="h",
            color="avg_salary_lpa",
            color_continuous_scale="Turbo",
            labels={"role": "Job Role", "avg_salary_lpa": "Avg Salary (LPA)"}
        )
        fig_home.update_layout(height=400, margin=dict(l=10, r=10, t=20, b=10))
        st.plotly_chart(fig_home, use_container_width=True)

    with c2:
        st.subheader("🌐 Job Market Dataset (15 IT Roles)")
        display_df = jobs_df.drop(columns=["job_id"]).rename(columns={
            "role": "Job Role",
            "skills": "Required Skills",
            "avg_salary_lpa": "Salary (LPA)",
            "top_cities": "Top Cities",
            "demand_level": "Demand"
        })
        st.dataframe(display_df, use_container_width=True, height=400, hide_index=True)
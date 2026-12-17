
from pathlib import Path
import streamlit as st
from components.about import render_about
from components.experience import render_experience
from components.skills import render_skills
from components.projects import render_projects
from components.education import render_education
from components.certifications import render_certifications
from components.contact import render_contact
from components.resume import render_resume

# Project paths
BASE_DIR = Path(__file__).resolve().parent
STYLE_FILE = BASE_DIR / "styles" / "style.css"

# Page configuration
st.set_page_config(
    page_title="Purnima Kishore | AI/ML Engineer",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# Load custom CSS
def load_css():
    if STYLE_FILE.exists():
        css = STYLE_FILE.read_text(encoding="utf-8")
        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )


load_css()


# Navigation
st.markdown(
    """
    <nav class="navbar">
        <div class="nav-logo">PK.</div>
        <div class="nav-links">
            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#experience">Experience</a>
            <a href="#skills">Skills</a>
            <a href="#projects">Projects</a>
            <a href="#education">Education</a>
            <a href="#resume">Resume</a>
            <a href="#contact">Contact</a>
        </div>
    </nav>
    """,
    unsafe_allow_html=True
)


# Hero section
st.markdown(
    """
    <section class="hero" id="home">
        <div class="hero-content fade-up">
           <p class="accent">ARTIFICIAL INTELLIGENCE & MACHINE LEARNING</p>
            <h1>Hi, I'm <span>Purnima Kishore</span></h1>
            <h2>Machine Learning Data Associate-II | AI/ML Graduate</h2>
            <p>
                Exploring Generative AI, Large Language Models, intelligent
                systems and trustworthy AI. Building technology that combines
                analytical thinking with real-world impact.
            </p>
            <div class="hero-buttons">
                <a href="#projects" class="btn">Explore Projects</a>
                <a href="#contact" class="btn btn-outline">Get in Touch</a>
            </div>
        </div>
    </section>
    """,
    unsafe_allow_html=True
)


# Temporary development message
render_about()
render_experience()
render_skills()
render_projects()
render_education()
render_resume()
render_certifications()
render_contact()


# Footer
st.markdown(
    """
    <footer>
        <p>Designed & Built by <span class="accent">Purnima Kishore</span></p>
        <p>AI/ML Graduate | Machine Learning Data Associate-II</p>
       <p>&copy; 2026 Purnima Kishore. All Rights Reserved.</p>
        <p>Learning continuously, building intelligently.</p>
    </footer>
    """,
    unsafe_allow_html=True
)

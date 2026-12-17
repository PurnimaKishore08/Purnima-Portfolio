
import base64
from pathlib import Path
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent.parent

PROFILE_IMAGE = (
    BASE_DIR / "assets" / "images" / "Purnima Kishore.jpeg"
)


def render_about():

    image_html = ""

    if PROFILE_IMAGE.exists():
        image_data = base64.b64encode(
            PROFILE_IMAGE.read_bytes()
        ).decode("utf-8")

        image_html = f"""
            <div class="about-photo">
                <img
                    src="data:image/jpeg;base64,{image_data}"
                    alt="Purnima Kishore"
                >
            </div>
        """
    else:
        image_html = """
            <div class="about-photo">
                <div class="photo-placeholder">
                    Profile Photo
                </div>
            </div>
        """

    st.html(
        f"""
        <section class="about" id="about">
            <div class="container">

                <p class="accent">GET TO KNOW ME</p>

                <h2 class="section-title">
                    About <span>Me</span>
                </h2>

                <div class="about-content">

                    <div class="about-profile">

                        {image_html}

                        <div class="card">
                            <h3>AI/ML Graduate</h3>
                            <p>
                                Artificial Intelligence & Machine Learning
                                graduate from Maharaja Agrasen Institute
                                of Technology.
                            </p>
                        </div>

                    </div>

                    <div class="about-text">

                        <p>
                            I am an AI/ML graduate with a strong interest
                            in building intelligent, reliable and impactful
                            technology solutions.
                        </p>

                        <p>
                            I completed my B.Tech in Artificial Intelligence
                            and Machine Learning at Maharaja Agrasen Institute
                            of Technology (MAIT), following a Diploma in
                            Electronics and Communication Engineering from
                            Pusa Institute of Technology.
                        </p>

                        <p>
                            Currently, I work as a Machine Learning Data
                            Associate-II at Amazon, contributing to AI
                            response evaluation and quality assessment
                            workflows supporting Alexa experiences.
                        </p>

                        <p>
                            My technical interests include Generative AI,
                            Large Language Models, Natural Language Processing,
                            Retrieval-Augmented Generation, Computer Vision
                            and trustworthy AI evaluation.
                        </p>

                        <p>
                            I enjoy combining software intelligence with
                            hardware technologies, exploring new ideas
                            and continuously improving my technical skills.
                        </p>

                        <h3 class="accent">
                            Learning continuously, building intelligently,
                            and creating impact through technology.
                        </h3>

                    </div>

                </div>
            </div>
        </section>
        """
    )

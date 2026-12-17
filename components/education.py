
import streamlit as st


def render_education():
    st.html(
        """
        <section class="education" id="education">
            <div class="container">

                <p class="accent">MY ACADEMIC BACKGROUND</p>

                <h2 class="section-title">
                    Education & <span>Qualifications</span>
                </h2>

                <p class="education-intro">
                    My academic journey combines a foundation in
                    electronics engineering with specialised education
                    in Artificial Intelligence and Machine Learning.
                </p>

                <div class="cards-grid">

                    <div class="card education-card">
                        <span class="education-level">UNDERGRADUATE</span>
                        <p class="experience-date">2023 - 2026</p>

                        <h3>Maharaja Agrasen Institute of Technology</h3>

                        <h4>
                            B.Tech - Artificial Intelligence & Machine Learning
                        </h4>

                        <p class="education-score">
                            GPA: 7.756
                        </p>

                        <p>
                            Focus areas: Artificial Intelligence,
                            Machine Learning, Deep Learning,
                            Data Science and Software Development.
                        </p>
                    </div>

                    <div class="card education-card">
                        <span class="education-level">DIPLOMA</span>
                        <p class="experience-date">2020 - 2023</p>

                        <h3>Pusa Institute of Technology</h3>

                        <h4>
                            Diploma - Electronics & Communication Engineering
                        </h4>

                        <p class="education-score">
                            Percentage: 77.51%
                        </p>

                        <p>
                            Academic foundation in electronics,
                            communication systems, electrical concepts
                            and practical engineering.
                        </p>
                    </div>

                    <div class="card education-card">
                        <span class="education-level">SECONDARY EDUCATION</span>
                        <p class="experience-date">2018 - 2019</p>

                        <h3>Govt. Sarvodaya Co-ed Vidyalaya</h3>

                        <h4>Class 10 - CBSE</h4>

                        <p class="education-score">
                            Percentage: 69.8%
                        </p>

                        <p>Sector 8, Rohini, Delhi.</p>
                    </div>

                </div>
            </div>
        </section>
        """
    )

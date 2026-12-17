
import streamlit as st


def render_certifications():
    st.html(
        """
        <section class="certifications">
            <div class="container">

                <p class="accent">CONTINUOUS LEARNING</p>
                <h2 class="section-title">
                    Certifications & <span>Achievements</span>
                </h2>

                <div class="cards-grid">

                    <div class="card">
                        <p class="experience-date">July – August 2025</p>
                        <h3>IBM SkillsBuild</h3>
                        <h4>Project-Based Learning Program</h4>
                        <p>
                            Decoding Data: Insight and Impact through Analytics
                            with CSRBOX.
                        </p>
                    </div>

                    <div class="card">
                        <p class="experience-date">February – March 2025</p>
                        <h3>Coursera</h3>
                        <h4>Neural Networks and Deep Learning</h4>
                        <p>
                            Learning neural network fundamentals and
                            deep learning concepts.
                        </p>
                    </div>

                    <div class="card">
                        <h3>FUJI MAIT</h3>
                        <h4>Secretary – Japanese Language & Culture Society</h4>
                        <p>
                            Participated in student activities promoting
                            Japanese language and cultural learning.
                        </p>
                    </div>

                    <div class="card">
                        <h3>Technovation Club</h3>
                        <h4>Presentation Department Coordinator</h4>
                        <p>
                            Contributed to club activities and
                            presentation-related coordination.
                        </p>
                    </div>

                    <div class="card">
                        <h3>Teaching & Mentoring</h3>
                        <h4>Academic Tutor</h4>
                        <p>
                            Around six years of experience supporting
                            school students with academic learning
                            and helping peers understand technical subjects.
                        </p>
                    </div>

                </div>
            </div>
        </section>
        """,
        
    )

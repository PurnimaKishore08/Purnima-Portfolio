
import streamlit as st


def render_skills():
    st.html(
        """
        <section class="skills" id="skills">
            <div class="container">

                <p class="accent">MY TECHNICAL TOOLKIT</p>

                <h2 class="section-title">
                    Technical <span>Skills</span>
                </h2>

                <p class="skills-intro">
                    Technologies, frameworks and tools I use to explore,
                    develop and evaluate intelligent solutions.
                </p>

                <div class="cards-grid">

                    <div class="card skill-card">
                        <span class="skill-number">01</span>
                        <h3>Programming Languages</h3>
                        <div class="skill-tags">
                            <span>Python</span>
                            <span>Java</span>
                            <span>C++</span>
                            <span>SQL</span>
                        </div>
                    </div>

                    <div class="card skill-card">
                        <span class="skill-number">02</span>
                        <h3>Artificial Intelligence & ML</h3>
                        <div class="skill-tags">
                            <span>Machine Learning</span>
                            <span>Deep Learning</span>
                            <span>NLP</span>
                            <span>Computer Vision</span>
                            <span>Generative AI</span>
                            <span>LLMs</span>
                        </div>
                    </div>

                    <div class="card skill-card">
                        <span class="skill-number">03</span>
                        <h3>Frameworks & Libraries</h3>
                        <div class="skill-tags">
                            <span>TensorFlow</span>
                            <span>Keras</span>
                            <span>Scikit-learn</span>
                            <span>Pandas</span>
                            <span>NumPy</span>
                            <span>Streamlit</span>
                            <span>Flask</span>
                        </div>
                    </div>

                    <div class="card skill-card">
                        <span class="skill-number">04</span>
                        <h3>Data & Databases</h3>
                        <div class="skill-tags">
                            <span>MySQL</span>
                            <span>MongoDB</span>
                            <span>Oracle</span>
                            <span>Data Analysis</span>
                            <span>Data Visualization</span>
                        </div>
                    </div>

                    <div class="card skill-card">
                        <span class="skill-number">05</span>
                        <h3>Generative AI & Evaluation</h3>
                        <div class="skill-tags">
                            <span>Prompt Engineering</span>
                            <span>RAG</span>
                            <span>Ollama</span>
                            <span>Hugging Face</span>
                            <span>AI Evaluation</span>
                            <span>Hallucination Analysis</span>
                        </div>
                    </div>

                    <div class="card skill-card">
                        <span class="skill-number">06</span>
                        <h3>Tools & Technologies</h3>
                        <div class="skill-tags">
                            <span>Git</span>
                            <span>GitHub</span>
                            <span>VS Code</span>
                            <span>Arduino</span>
                            <span>IoT</span>
                            <span>HTML</span>
                            <span>CSS</span>
                            <span>JavaScript</span>
                        </div>
                    </div>

                </div>
            </div>
        </section>
        """
    )

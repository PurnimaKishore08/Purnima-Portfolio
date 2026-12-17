
import streamlit as st


def render_experience():
    st.html(
        """
        <section class="experience" id="experience">
            <div class="container">

                <p class="accent">MY PROFESSIONAL JOURNEY</p>
                <h2 class="section-title">
                    Professional <span>Experience</span>
                </h2>

                <div class="cards-grid">

                    <div class="card">
                        <p class="experience-date">
                            July 2026 - Present | Hyderabad, India
                        </p>
                        <h3>Amazon</h3>
                        <h4>Machine Learning Data Associate-II</h4>
                        <p>
                            Working on AI/ML data evaluation and quality
                            assessment workflows supporting Alexa experiences.
                        </p>
                        <ul>
                            <li>Evaluate AI-generated responses for accuracy,
                            relevance, consistency and overall quality.</li>
                            <li>Contribute to Alexa Response Quality-7,
                            Stepwise Voice Quality Analysis, Arena and
                            Banyan EFD Query and Response.</li>
                            <li>Support Explore with Alexa and other
                            response evaluation workflows.</li>
                            <li>Perform structured assessments using
                            defined quality guidelines.</li>
                        </ul>
                    </div>

                    <div class="card">
                        <p class="experience-date">
                            April 2026 - June 2026 | Delhi, India
                        </p>
                        <h3>Valeur Fabtex Pvt. Ltd.</h3>
                        <h4>Intern - Robotics Instructor</h4>
                        <p>
                            Trained students and teachers at ATL and
                            RAA Labs through practical technology sessions.
                        </p>
                        <ul>
                            <li>Conducted hands-on sessions in AI, ML,
                            robotics and electronics.</li>
                            <li>Guided students in developing chatbots
                            and hand gesture recognition applications.</li>
                            <li>Mentored learners in practical AI and
                            robotics projects.</li>
                        </ul>
                    </div>

                    <div class="card">
                        <p class="experience-date">
                            June 2024 - July 2024 | Gurugram, India
                        </p>
                        <h3>Kurious Learning Labs Pvt. Ltd.</h3>
                        <h4>AI/ML Intern</h4>
                        <ul>
                            <li>Worked on STEM learning projects and
                            educational technology kits.</li>
                            <li>Performed Python debugging and testing.</li>
                            <li>Explored IoT and Arduino integration
                            for practical learning applications.</li>
                        </ul>
                    </div>

                    <div class="card">
                        <p class="experience-date">
                            June 2023 - August 2023 | Gurugram, India
                        </p>
                        <h3>Sudhir Power Limited</h3>
                        <h4>Diploma Trainee Engineer</h4>
                        <ul>
                            <li>Compiled technical specifications
                            for transformers.</li>
                            <li>Prepared PDF brochures covering
                            ratings, safety features and compliance.</li>
                            <li>Supported technical documentation
                            for the sales team.</li>
                        </ul>
                    </div>

                    <div class="card">
                        <p class="experience-date">
                            July 2022 - August 2022 | Delhi, India
                        </p>
                        <h3>Delhi Metro Rail Corporation (DMRC)</h3>
                        <h4>Engineering Intern - Fire Aspects</h4>
                        <ul>
                            <li>Studied ventilation and fire safety
                            systems in metro infrastructure.</li>
                            <li>Learned about fire dampers, shafts,
                            fans and integrated fire alarm systems.</li>
                        </ul>
                    </div>

                    <div class="card">
                        <p class="experience-date">
                            June 2022 - July 2022 | Ghaziabad, India
                        </p>
                        <h3>Central Electronics Limited</h3>
                        <h4>Technical Intern</h4>
                        <ul>
                            <li>Worked on a project involving a machine
                            to monitor tyre speed on railway tracks.</li>
                            <li>Explored sensor integration, real-time
                            data acquisition and system calibration.</li>
                        </ul>
                    </div>

                </div>
            </div>
        </section>
        """
    )

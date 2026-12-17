
import streamlit as st


def render_contact():
    st.html(
        """
        <section class="contact" id="contact">
            <div class="container">

                <p class="accent">LET'S CONNECT</p>

                <h2 class="section-title">
                    Get in <span>Touch</span>
                </h2>

                <p>
                    Interested in AI/ML opportunities, innovative projects
                    or meaningful collaborations?
                </p>

                <p>
                    I'm always open to connecting with people who are
                    passionate about technology and innovation.
                </p>

                <div class="hero-buttons" style="justify-content:center;">

                    <a class="btn"
                       href="https://www.linkedin.com/in/purnima-kishore-02a405215/"
                       target="_blank">
                       LinkedIn Profile
                    </a>

                    <a class="btn btn-outline"
                       href="mailto:Purnimakishore003@gmail.com">
                       Email Me
                    </a>

                </div>

            </div>
        </section>
        """,
        
    )

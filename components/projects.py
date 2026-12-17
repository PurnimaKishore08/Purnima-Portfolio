
import streamlit as st


def render_projects():
    st.html(
        """
        <section class="projects" id="projects">
            <div class="container">

                <p class="accent">SELECTED WORK & TECHNICAL EXPLORATIONS</p>

                <h2 class="section-title">
                    Featured <span>Projects</span>
                </h2>

                <p class="projects-intro">
                    A collection of projects reflecting my interests
                    in artificial intelligence, machine learning,
                    computer vision and intelligent applications.
                </p>

                <div class="cards-grid">

                    <div class="card project-card">
                        <span class="project-category">PREDICTIVE ANALYTICS</span>
                        <h3>Crime Rate Prediction Dashboard</h3>
                        <p>
                            An interactive dashboard analysing crime
                            trends across Indian States and Union Territories
                            using historical data from 2020-2022.
                        </p>
                        <p>
                            <strong>Key Features:</strong>
                            Data visualisation, trend analysis
                            and ARIMA-based forecasting.
                        </p>
                        <p>
                            <strong>Technologies:</strong>
                            Python, Streamlit, Pandas, ARIMA.
                        </p>
                        <div class="project-links">
                            <a href="https://crime-rate-prediction-rjvoqo4anvzwg8m9g589vw.streamlit.app/"
                               target="_blank" rel="noopener noreferrer">
                                Live Demo &rarr;
                            </a>
                            <a href="https://github.com/PurnimaKishore08/crime-rate-prediction"
                               target="_blank" rel="noopener noreferrer">
                                GitHub &rarr;
                            </a>
                        </div>
                    </div>

                    <div class="card project-card">
                        <span class="project-category">CYBERSECURITY</span>
                        <h3>Phishing Website Detector</h3>
                        <p>
                            A machine learning project focused on
                            identifying potentially fraudulent websites
                            and supporting safer browsing decisions.
                        </p>
                        <p>
                            <strong>Technologies:</strong>
                            Python, Machine Learning, Data Analysis.
                        </p>
                        <div class="project-links">
                            <a href="https://phishing-detectorweb-6m957scqu8hzrkl35ynj5m.streamlit.app/"
                               target="_blank" rel="noopener noreferrer">
                                Live Demo &rarr;
                            </a>
                        </div>
                    </div>

                    <div class="card project-card">
                        <span class="project-category">NLP & CHATBOTS</span>
                        <h3>Mental Health Chatbot</h3>
                        <p>
                            A conversational application designed to
                            provide supportive mental wellness information
                            and encourage positive self-care.
                        </p>
                        <p>
                            <strong>Technologies:</strong>
                            Python, NLP, Chatbot Development.
                        </p>
                        <div class="project-links">
                            <a href="https://mental-health-chatbot-clean-zperyg3zfbfh3bq5vdkzhm.streamlit.app/"
                               target="_blank" rel="noopener noreferrer">
                                Live Demo &rarr;
                            </a>
                        </div>
                    </div>

                    <div class="card project-card">
                        <span class="project-category">MACHINE LEARNING</span>
                        <h3>Obesity Risk Prediction</h3>
                        <p>
                            A predictive modelling project exploring
                            obesity risk classification and BMI estimation.
                        </p>
                        <p>
                            Classification accuracy: 91%.
                            BMI prediction R²: 0.93.
                        </p>
                        <p>
                            <strong>Technologies:</strong>
                            Python, Machine Learning, Scikit-learn.
                        </p>
                        <div class="project-links">
                            <a href="https://github.com/PurnimaKishore08/-Data-Driven-Estimation-of-Obesity-Risk-from-Lifestyle-Habits"
                               target="_blank" rel="noopener noreferrer">
                                GitHub &rarr;
                            </a>
                        </div>
                    </div>

                    <div class="card project-card">
                        <span class="project-category">COMPUTER VISION</span>
                        <h3>Traffic Sign Recognition</h3>
                        <p>
                            A computer vision project using the GTSRB
                            dataset to classify traffic signs.
                        </p>
                        <p>
                            <strong>Technologies:</strong>
                            Python, TensorFlow, Keras, CNN.
                        </p>
                    </div>

                    <div class="card project-card">
                        <span class="project-category">UNSUPERVISED LEARNING</span>
                        <h3>E-Commerce Customer Segmentation</h3>
                        <p>
                            An unsupervised learning project using
                            customer segmentation to explore purchasing
                            behaviour and customer groups.
                        </p>
                        <p>
                            <strong>Technologies:</strong>
                            Python, K-Means, PCA, Scikit-learn.
                        </p>
                    </div>

                    <div class="card project-card">
                        <span class="project-category">AI & FASHION</span>
                        <h3>Fashion Sensei - Virtual Fashion Mentor</h3>
                        <p>
                            An AI-based fashion project focused on
                            clothing analysis and personalised
                            fashion recommendations.
                        </p>
                        <p>
                            <strong>Technologies:</strong>
                            Python, CNN, Machine Learning.
                        </p>
                        <div class="project-links">
                            <a href="https://github.com/PurnimaKishore08/Fashion-Sensei-Virtual-Fashion-Mentor"
                               target="_blank" rel="noopener noreferrer">
                                GitHub &rarr;
                            </a>
                        </div>
                    </div>

                    <div class="card project-card">
                        <span class="project-category">AUTOMATION</span>
                        <h3>JARVIS - Voice Assistant</h3>
                        <p>
                            A Python-based voice assistant designed
                            to recognise speech and perform
                            voice-controlled tasks.
                        </p>
                        <p>
                            <strong>Technologies:</strong>
                            Python, Speech Recognition, Pyttsx3.
                        </p>
                        <div class="project-links">
                            <a href="https://github.com/PurnimaKishore08/JARVIS--Voice-Assistant"
                               target="_blank" rel="noopener noreferrer">
                                GitHub &rarr;
                            </a>
                        </div>
                    </div>

                </div>
            </div>
        </section>
        """
    )

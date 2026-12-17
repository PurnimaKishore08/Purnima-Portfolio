
from pathlib import Path
import pymupdf
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent.parent
RESUME_FILE = BASE_DIR / "assets" / "resume" / "Purnima Kishore Resume.pdf"


def render_resume():
    st.html("""
        <section class="resume" id="resume" style="padding-bottom: 5px;">
            <div class="container">
                <p class="accent" style="margin-bottom: 8px;">
                    MY PROFESSIONAL PROFILE
                </p>
                <h2 class="section-title" style="margin-bottom: 8px;">
                    My <span>Resume</span>
                </h2>
            </div>
        </section>
    """)

    if not RESUME_FILE.exists():
        st.error("Resume PDF not found. Please check the file location.")
        return

    pdf_bytes = RESUME_FILE.read_bytes()

    st.markdown("""
        <div style="
            text-align: center;
            margin: 0 auto 15px auto;
        ">
            <p style="
                color: #B9C0CD;
                font-size: 16px;
                margin-bottom: 8px;
            ">
                Explore my professional experience, technical skills
                and qualifications.
            </p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 2])

    with col1:
        st.write("")

    with col2:
        preview_clicked = st.button(
            "Preview My Resume",
            key="preview_resume",
            use_container_width=True
        )

    with col3:
        st.download_button(
            label="Download My Resume",
            data=pdf_bytes,
            file_name="Purnima_Kishore_Resume.pdf",
            mime="application/pdf",
            key="download_resume",
            use_container_width=True
        )

    if preview_clicked:
        st.session_state["show_resume_preview"] = (
            not st.session_state.get("show_resume_preview", False)
        )

    if st.session_state.get("show_resume_preview", False):
        st.markdown("### Resume Preview")

        pdf_document = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        for page_number, page in enumerate(pdf_document):
            pixmap = page.get_pixmap(
                matrix=pymupdf.Matrix(1.5, 1.5),
                alpha=False
            )

            page_image = pixmap.tobytes("png")

            st.image(
                page_image,
                use_container_width=True
            )

            if page_number < len(pdf_document) - 1:
                st.divider()

        pdf_document.close()

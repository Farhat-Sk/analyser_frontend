import streamlit as st

def show_results():
    """
    Display LinkedIn profile analysis results stored in st.session_state['analysis'].
    Uses expanders for each section instead of sidebar navigation.
    """
    analysis = st.session_state.get("analysis", None)
    if not analysis:
        st.info("Upload a PDF or submit the form to see analysis.")
        return

    st.subheader("📊 Analysis Results")

    # Loop over each section
    for section_name, data in analysis.items():
        with st.expander(f"📁 {section_name.capitalize()}"):
            # Score
            score = data.get("score", None)
            if score is not None:
                st.metric("Score", f"{score}/5")

            # Suggestions
            suggestions = data.get("suggestions", [])
            if suggestions:
                st.markdown("**💡 Suggestions:**")
                for s in suggestions:
                    st.write(f"- {s}")

            # Missing Keywords
            missing_info = data.get("missing_keywords", {})
            missing_keywords = missing_info.get("missing_keywords", [])
            keyword_counts = missing_info.get("keyword_counts", {})
            if missing_keywords:
                st.markdown("**🔑 Missing Keywords:**")
                for kw in missing_keywords:
                    count = keyword_counts.get(kw, 0)
                    st.warning(f"❌ {kw} (count: {count})")
            elif keyword_counts:
                st.success("✅ All important keywords present")

            # Tips
            tips = data.get("tips", [])
            if tips:
                st.markdown("**📌 Tips:**")
                for t in tips:
                    st.write(f"- {t}")

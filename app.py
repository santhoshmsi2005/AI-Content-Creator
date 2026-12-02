
import streamlit as st

from services.ai_service import generate_content


# --------------------------------
# 1. Application title
# --------------------------------

st.title("AI Content Generator")

st.write("Create content with artificial intelligence.")


# --------------------------------
# 2. Content type selection
# --------------------------------

content_type = st.selectbox(
    "What type of content do you want to create?",
    [
        "YouTube Script",
        "Blog Post",
        "Instagram Caption",
        "Product Description"
    ]
)


# --------------------------------
# 3. User input fields
# --------------------------------

topic = st.text_input(
    "Enter your topic",
    placeholder="Example: Python Functions"
)

channel_name = st.text_input(
    "Enter your channel or brand name",
    placeholder="Example: Code With Santhosh"
)

audience = st.text_input(
    "Who is your target audience?",
    placeholder="Example: Python Beginners"
)

duration = st.selectbox(
    "Select content duration",
    ["1 minute", "3 minutes", "5 minutes", "10 minutes"]
)


# --------------------------------
# 4. Generate content
# --------------------------------

if st.button("Generate Content"):

    if not topic.strip():

        st.warning("Please enter a topic!")

    else:

        # Create the prompt
        prompt = f"""
        Create a {content_type}.

        Topic: {topic}
        Channel Name: {channel_name}
        Target Audience: {audience}
        Duration: {duration}

        Use a friendly tone.
        Make the content engaging and beginner-friendly.

        Format the content with proper headings,
        paragraphs, and bullet points where appropriate.
        """

        try:

            # Show loading animation
            with st.spinner("Gemini is generating your content..."):

                result = generate_content(prompt)

            # Show success message
            st.success("Content generated successfully!")

            # Display generated content
            st.subheader("Your AI Generated Content")

            st.markdown(result)

            # Copy-friendly text area
            st.text_area(
                "Copy your generated content",
                value=result,
                height=300
            )

            # Download button
            st.download_button(
                label="Download Content",
                data=result,
                file_name="generated_content.txt",
                mime="text/plain"
            )

        except Exception as error:

            st.error(
                "Something went wrong while generating content."
            )

            st.write("Error details:", error)

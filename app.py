import streamlit as st
from api_call import note_generator,audio_transcription,quiz_generator


st.title("Note Summary and Quiz Generator",anchor=False)
st.markdown("Upload upto 3 images to generate note summary and quiz")
st.divider()

with st.sidebar:
    st.header("Controls")
    has_error = False
    # image
    images = st.file_uploader(
        "Upload the photos of your note",
        type=['jpg','jpeg','png'],
        accept_multiple_files=True
    )
    image_error = st.empty()
    if images:
        if(len(images)>3):
            image_error.error("Upload at max 3 images")
            has_error = True
        else:
            st.subheader("Uploaded images")

            col = st.columns(len(images))

            for i in range(len(images)):
                with col[i]:
                    st.image(images[i])

    # difficulty
    selected = st.selectbox(
        "Choose your difficulty of quiz",
        ('Easy','Medium','Hard'),
        index=None
    )
    difficulty_error = st.empty()
    if selected:
        st.markdown(f"Selected Difficulty: **{selected}**")
    # else:
    #     st.warning("You must select a difficulty")

    pressed = st.button("Submit",type="primary")
    

    if pressed:
        if not images:
            image_error.error("You must upload atleast 1 image")
            has_error = True
        if not selected:
            difficulty_error.error("You must select a difficulty")
            has_error = True

if pressed and images and selected and has_error != True:

    # note
    with st.container(border=True):
        st.subheader("Your note",anchor=False)
        
        with st.spinner("Generating response..."):
            generated_text = note_generator(images)
            st.markdown(generated_text)
        


    # audio
    with st.container(border=True):
        st.subheader("Audio Transcription")
        
        with st.spinner("Generating response..."):
            audio_transcript = audio_transcription(generated_text)
            st.audio(audio_transcript)



    # quiz
    with st.container(border=True):
        st.subheader(f"Quiz Difficulty: {selected}")

        with st.spinner("Generating response..."):
            quiz = quiz_generator(images,selected)
            st.markdown(quiz)
        

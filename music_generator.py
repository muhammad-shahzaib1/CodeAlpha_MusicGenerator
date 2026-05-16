import streamlit as st
from music21 import stream, note
import random

st.title("AI Music Generator")

st.write("Click the button to generate music.")

notes_list = [
    "C4", "D4", "E4",
    "F4", "G4", "A4", "B4"
]

if st.button("Generate Music"):

    melody = stream.Stream()

    for i in range(20):

        random_note = random.choice(notes_list)

        music_note = note.Note(random_note)

        melody.append(music_note)

    melody.write('midi', fp='generated_music.mid')

    st.success("Music generated successfully!")

    st.write("MIDI file saved as generated_music.mid")
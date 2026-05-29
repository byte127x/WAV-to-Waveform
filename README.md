# WAV to Waveform
Tool for making waveform image sequences out of WAV files. Originally created around February 2024.

<img width="168" height="366" alt="image" src="https://github.com/user-attachments/assets/3bdc17d2-ab4b-4e41-b6b5-a5894d4267ce" />

The program takes a wave file as input, and at each 24th of a second (or however long a frame is) the average amplitude of the left channel at that duration is calculated. This is plotted at the rightmost plot. For each new frame, a new rightmost bar is calculated and amplitudes of previous frames are moved to the left of the image to give the form of scrolling through a waveform.

<img width="1124" height="628" alt="image" src="https://github.com/user-attachments/assets/f33403e8-6208-4d9d-965e-ca1ff56e7def" />

compared with DaVinci Resolve's waveform drawing:

<img width="255" height="59" alt="image" src="https://github.com/user-attachments/assets/64f28b98-6642-40b7-b772-f41502a830d7" />



## Changes made (reflected in first git change on the file)
- Line 16 originally hardcoded a wave file to source from when creating the video. This had been changed to whatever command-line argument is provided, so that other users can input their own WAVs.
- Line 25 also hardcoded a max value that always assumed a 16 bit sample rate. This has not been changed but a comment was added for clarification

## Requirements:
- Python 3
- pillow
- numpy

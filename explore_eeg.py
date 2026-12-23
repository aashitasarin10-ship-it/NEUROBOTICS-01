
import mne

print("Preparing to download a real EEG recording...")

files = mne.datasets.eegbci.load_data(
    subjects=[1],
    runs=[4]

)

print("\nDownload complete!")
print("EEG file location:", files[0])

raw = mne.io.read_raw_edf(files[0], preload=False, verbose=False)

print("\n--- EEG RECORDING DETAILS ---")
print("Number of channels:", len(raw.ch_names))
print("Sampling frequency:", raw.info["sfreq"], "Hz")
print("Recording duration:", round(raw.times[-1], 2), "seconds")
print("Channel names:", raw.ch_names[:10])

print("\nWe have successfully loaded real recorded EEG data!")
print("\nOpening EEG signal viewer...")

print("\nSTEP A: Reached the plotting section.", flush=True)

print("STEP B: Opening EEG viewer now...", flush=True)

fig = raw.plot(
    duration=10,
    n_channels=10,
    scalings="auto",
    show=True,
    block=True
)

print("STEP C: EEG viewer has closed.", flush=True)


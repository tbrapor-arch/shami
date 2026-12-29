"""Who speaks with which voice, and the file name of each spoken line. No heavy import: build_app.py uses it too.

A line's file is audio/<key>.mp3. The key is a hash of the voice and the text, so a line whose text or voice changes
gets a new key: the app stops playing the old recording at once, and generate.py makes only the missing files."""
import hashlib, os, re

VERSION = "leva-1"
# Reference clips published with Leva-TTS (reference_audios/): file, start and end in seconds (cut in a pause)
CLIPS = {
    "Fadi": ("Fadi.mp3", 0, 4.62), "Rami": ("Rami.mp3", 0, 7.15), "Badr": ("Badr.wav", 0, 6.0),
    "Mohamed": ("Mohamed.wav", 0, 7.7), "Saad": ("Saad.wav", 0, 4.77),
    "Lamyaa": ("Lamyaa.wav", 0, 5.93), "Amina": ("Amina.wav", 2.95, 8.4), "Haneen": ("Haneen.mp3", 0, 5.35),
    "Fatma": ("Fatma.wav", 0, 7.4), "Mona": ("Mona.wav", 0, 5.9),
}
# character: (voice, pitch). Five men's and five women's voices for 35 characters: a slight pitch change tells apart
# two characters who share a voice.
VOICES = {
    "adam": ("Fadi", 1), "rami": ("Rami", 1), "father": ("Mohamed", 1), "driver": ("Saad", 1), "abu_rim": ("Badr", 1),
    "samir": ("Rami", 1.07), "abu_rami": ("Mohamed", .94), "villager": ("Badr", .94), "ghassan": ("Fadi", 1.06),
    "generator": ("Badr", .94), "restaurant": ("Mohamed", .94), "shopowner": ("Mohamed", 1.05), "jeweller": ("Badr", 1.05),
    "mover": ("Saad", 1.06), "doctor": ("Mohamed", 1.05), "repairman": ("Saad", 1.06), "mechanic": ("Badr", .94),
    "policeman": ("Badr", .94), "tv": ("Badr", 1.03), "radio": ("Badr", 1.03), "actor": ("Mohamed", 1.05),
    "teta": ("Lamyaa", .95), "rim": ("Amina", 1), "nada": ("Haneen", 1), "zeina": ("Fatma", 1), "imm_rim": ("Mona", 1),
    "imm_rami": ("Fatma", .95), "imm_hala": ("Mona", .95), "hala": ("Haneen", 1.04), "landlady": ("Mona", .95),
    "neighbour": ("Badr", 1.04), "owner": ("Mohamed", .97), "agent": ("Saad", 1.05),
    "lady": ("Haneen", .96), "visitor": ("Haneen", 1.04),
}
LATIN = {"Bonjour": "بونجور", "send": "سِنْد"}

def text(ar):
    """The text sent to the voice: the lesson's own spelling and vowel marks, without quotation marks."""
    for a, b in LATIN.items():
        ar = ar.replace(a, b)
    return re.sub(r"\s+", " ", re.sub(r'["«»“”]', "", ar)).strip()

def key(line):
    v = VOICES.get(line["who"])
    return v and hashlib.sha1(f"{VERSION}|{v[0]}|{v[1]}|{text(line['ar'])}".encode()).hexdigest()[:12]

def find(root, line):
    """The key of a line whose recording exists, else None."""
    k = key(line)
    return k if k and os.path.exists(os.path.join(root, "audio", k + ".mp3")) else None

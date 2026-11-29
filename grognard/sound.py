"""Synthesized sound effects and music, written once as WAV files and
played with whatever the system has: afplay on macOS, paplay or aplay on
Linux, Android's MediaPlayer through pyjnius or pygame's mixer (Pydroid),
or winsound on Windows (effects only).  With none of these the game is
silent.  Everything is cached in ~/.cache/<game>.  (The players are
blobber's, the music tilerpgs'.)"""

import atexit
import json
import math
import os
import random
import shutil
import struct
import subprocess
import sys
import threading
import time
import wave
import zlib

RATE = 22050
def _env(n, attack=0.005, release=0.08):
    a = max(1, int(attack * RATE))
    r = max(1, int(release * RATE))
    out = []
    for i in range(n):
        v = 1.0
        if i < a:
            v = i / a
        if i > n - r:
            v = min(v, (n - i) / r)
        out.append(v)
    return out


def tone(freq, dur, wave_='square', vol=0.3, slide=0.0, duty=0.5):
    n = int(dur * RATE)
    env = _env(n)
    out = []
    ph = 0.0
    for i in range(n):
        f = freq + slide * i / n
        ph += f / RATE
        p = ph % 1.0
        if wave_ == 'square':
            v = 1.0 if p < duty else -1.0
        elif wave_ == 'tri':
            v = 4 * abs(p - 0.5) - 1
        elif wave_ == 'saw':
            v = 2 * p - 1
        else:
            v = math.sin(2 * math.pi * p)
        out.append(v * vol * env[i])
    return out


def noise(dur, vol=0.3, decay=6.0, seed=1, lowpass=0.5):
    rng = random.Random(seed)
    n = int(dur * RATE)
    out = []
    last = 0.0
    for i in range(n):
        v = rng.uniform(-1, 1)
        last = last + (v - last) * lowpass
        out.append(last * vol * math.exp(-decay * i / n))
    return out


def hooves(strides=3):
    """A horse at a canter: hollow knocks on hard ground, three beats
    to a stride and a pause."""
    out = []
    for s in range(strides):
        for b in range(3):
            k = s * 3 + b
            clop = mixdown(noise(0.03, 0.25, 16, k, 0.3),
                           tone(480 - 40 * b, 0.04, 'sine', 0.3, -150))
            out += clop + [0.0] * int(RATE * 0.06)
        out += [0.0] * int(RATE * 0.12)
    return out


def ring(freqs, dur, vol=0.2, decay=10.0):
    """Struck metal: inharmonic partials dying away, the higher ones
    faster."""
    n = int(dur * RATE)
    out = []
    for i in range(n):
        t = i / RATE
        v = sum(math.sin(2 * math.pi * f * t) * math.exp(-decay * (1 + k * 0.4)
                                                         * t) / (k + 1)
                for k, f in enumerate(freqs))
        out.append(v * vol)
    return out


def swords(clashes=4):
    """Blades meeting: a sharp scrape and a ring, a few times over, at
    uneven intervals and pitches."""
    rng = random.Random(11)
    out = []
    for k in range(clashes):
        f = rng.uniform(1700, 2300)
        clash = mixdown(noise(0.03, 0.5, 18, k + 20, 0.9),
                        ring((f, f * 1.47, f * 2.09, f * 2.76), 0.3, 0.2, 9))
        out += clash[:int(RATE * rng.uniform(0.12, 0.22))]
    return out


def twang(freq, dur, vol=0.3, decay=9.0):
    """A plucked string: harmonics, the higher dying first, and the pitch
    dropping a little as the string settles."""
    n = int(dur * RATE)
    out = []
    ph = 0.0
    for i in range(n):
        t = i / RATE
        ph += freq * (1 + 0.06 * math.exp(-30 * t)) / RATE
        v = sum(math.sin(2 * math.pi * ph * h) * math.exp(-decay * h * t) / h
                for h in (1, 2, 3, 4))
        out.append(v * vol)
    return out


def whoosh(dur, vol=0.15, seed=3):
    """An arrow going over: soft noise swelling and fading."""
    rng = random.Random(seed)
    n = int(dur * RATE)
    out = []
    last = 0.0
    for i in range(n):
        last += (rng.uniform(-1, 1) - last) * (0.08 + 0.25 * i / n)
        out.append(last * vol * math.sin(math.pi * i / n))
    return out


def bows(n=3):
    """A volley of arrows: a few bowstrings let go, close together, and
    the arrows hissing away."""
    out = []
    for k in range(n):
        pluck = mixdown(noise(0.01, 0.35, 30, k + 40, 0.8),
                        twang(150 + 22 * k, 0.25, 0.28))
        out = mixdown(out or [0.0], [0.0] * int(RATE * 0.07 * k) + pluck)
    return mixdown(out, [0.0] * int(RATE * 0.06) + whoosh(0.4, 0.5))


def seq(*parts):
    out = []
    for p in parts:
        out.extend(p)
    return out


def mixdown(*tracks):
    n = max(len(t) for t in tracks)
    return [sum(t[i] for t in tracks if i < len(t)) for i in range(n)]


EFFECTS = {
    'click':  lambda: tone(880, 0.03, 'square', 0.1, duty=0.25),
    'select': lambda: seq(tone(660, 0.03, 'square', 0.12, duty=0.25),
                          tone(990, 0.04, 'square', 0.12, duty=0.25)),
    'move':   lambda: seq(*[noise(0.05, 0.25, 8, k, 0.12) + [0.0] * 600
                            for k in range(3)]),
    'tracks': lambda: mixdown(seq(*[noise(0.04, 0.3, 5, k, 0.3) + [0.0] * 300
                                    for k in range(6)]),
                              tone(55, 0.42, 'saw', 0.12)),
    'hooves': lambda: hooves(),
    'swords': lambda: swords(),
    'bow':    lambda: bows(),
    'gun':    lambda: mixdown(noise(0.5, 0.6, 7, 4, 0.35),
                              tone(70, 0.35, 'sine', 0.5, -40)),
    'boom':   lambda: mixdown(noise(0.9, 0.7, 4, 7, 0.2),
                              tone(50, 0.8, 'sine', 0.6, -30)),
    'rifle':  lambda: seq(*[noise(0.06, 0.4, 12, k, 0.7) + [0.0] * 1200
                            for k in range(5)]),
    'lose':   lambda: tone(300, 0.6, 'square', 0.15, -220, 0.3),
    'bugle':  lambda: seq(*[tone(392 * 2 ** (k / 12), d, 'square', 0.18,
                                 duty=0.3)
                            for k, d in ((0, .12), (5, .12), (9, .12),
                                         (12, .3), (9, .12), (12, .45))]),
    'turn':   lambda: seq(tone(523, 0.08, 'tri', 0.3), tone(784, 0.14, 'tri',
                                                            0.3)),
    'nope':   lambda: seq(tone(200, 0.08, 'square', 0.15),
                          tone(150, 0.12, 'square', 0.15)),
}
# ------------------------------------------------------------------ music
#
# A game's MUSIC is a dict of tunes by name, written as tilerpgs' are: a
# chord per bar plus voices as steps (eighth notes, usually).  In the
# melody a note such as "F#4" starts a note, "-" holds it and "." is
# silence.  A voice is (wave, duty, gain, pattern), the pattern one bar
# long and played over every chord: R, T and F are the chord's root,
# third and fifth ("R2" the root in octave 2), or a note by name for a
# drone.  Drums: k kick, s snare, h hi-hat.  Waves: square, triangle,
# sine (with a slow vibrato).  A tune with loop=False is a sting: played
# once, over the loop, which then starts again.

MUSIC_VOLUME = 0.7              # relative to the sound effects
NOTE_STEPS = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def note_number(name):
    """MIDI note number of a name such as 'C#4' or 'Bb3'."""
    n = NOTE_STEPS[name[0]] + 12 * (int(name[-1]) + 1)
    return n + name[1:-1].count('#') - name[1:-1].count('b')


def freq_of(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def chord_note(chord, token):
    """Pitch of pattern token R/T/F<octave> over a chord such as 'F#m',
    or of a note named outright."""
    if token[0] not in 'RTF':
        return note_number(token)
    minor = chord.endswith('m')
    root = note_number((chord[:-1] if minor else chord) + token[1])
    return root + {'R': 0, 'T': 3 if minor else 4, 'F': 7}[token[0]]


def synth_note(buf, start, n, freq, wave_, duty, gain):
    att = int(0.004 * RATE)
    rel = max(1, min(int(0.025 * RATE), n // 3))
    ph = 0.0
    for k in range(min(n, len(buf) - start)):
        if wave_ == 'sine':
            ph += freq * (1 + 0.006 * math.sin(2 * math.pi * 5 * k / RATE)) \
                / RATE
            v = math.sin(2 * math.pi * ph)
        else:
            ph = (k * freq / RATE) % 1.0
            if wave_ == 'square':
                v = 1.0 if ph < duty else -1.0
            else:
                v = 4 * ph - 1 if ph < 0.5 else 3 - 4 * ph
        env = gain * (1 - 0.3 * k / n)
        if k < att:
            env *= k / att
        elif k > n - rel:
            env *= (n - k) / rel
        buf[start + k] += v * env


def synth_drum(buf, start, kind, rng):
    if kind == 'k':                                  # falling sine thump
        n = int(0.12 * RATE)
        for k in range(min(n, len(buf) - start)):
            t = k / RATE
            buf[start + k] += 0.35 * (1 - k / n) ** 2 * math.sin(
                2 * math.pi * (110 * t - 160 * t * t))
        return
    n, gain, a = ((int(0.11 * RATE), 0.12, 0.75) if kind == 's'
                  else (int(0.03 * RATE), 0.06, 0.95))
    y = x_prev = 0.0
    for k in range(min(n, len(buf) - start)):
        x = rng.uniform(-1, 1)
        y = a * (y + x - x_prev)                     # high-passed noise
        x_prev = x
        buf[start + k] += y * gain * (1 - k / n) ** 2


def render_tune(tune):
    step = int(RATE * 60 / tune['tempo'])
    chords = tune['chords'].split()
    bar = tune['bar']
    nsteps = len(chords) * bar
    buf = [0.0] * (nsteps * step + int(RATE * tune.get('tail', 0)))

    def play(tokens, wave_, duty, gain, pitch):
        i = 0
        while i < len(tokens):
            j = i + 1
            while j < len(tokens) and tokens[j] == '-':
                j += 1
            if tokens[i] not in '.-':
                synth_note(buf, i * step, (j - i) * step,
                           freq_of(pitch(i, tokens[i])), wave_, duty, gain)
            i = j

    melody = tune['melody'].replace('|', ' ').split()
    if len(melody) != nsteps:
        raise ValueError('melody has %d steps, not %d' % (len(melody), nsteps))
    wave_, duty, gain = tune['lead']
    play(melody, wave_, duty, gain, lambda i, t: note_number(t))
    for wave_, duty, gain, pattern in tune.get('voices', []):
        pat = pattern.split()
        if len(pat) != bar:
            raise ValueError('voice %r is not a bar long' % pattern)
        play(pat * len(chords), wave_, duty, gain,
             lambda i, t: chord_note(chords[i // bar], t))
    rng = random.Random(1)
    for i, t in enumerate(tune.get('drums', '').split() * len(chords)):
        if t != '.':
            synth_drum(buf, i * step, t, rng)
    return [v * MUSIC_VOLUME for v in buf]


def write_wav(path, samples):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b''.join(struct.pack('<h', int(max(-1, min(1, s)) * 32000))
                               for s in samples))


ANDROID = hasattr(sys, 'getandroidapilevel') or 'ANDROID_ROOT' in os.environ


# Players.  Each starts a WAV file and returns a handle that, like a
# subprocess, has poll() (None while it plays) and terminate().

class CommandPlayer:
    """A command-line player: afplay, paplay or aplay."""
    music = True

    def __init__(self, cmd):
        self.cmd = cmd

    def start(self, path):
        return subprocess.Popen(self.cmd + [path], stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL)

    @classmethod
    def find(cls):
        for cmd in (['afplay'], ['paplay'], ['aplay', '-q']):
            if shutil.which(cmd[0]):
                return cls(cmd)
        return None


class MediaPlayer:
    """Android's android.media.MediaPlayer, through pyjnius (pip install
    pyjnius in Pydroid)."""
    music = True

    class Handle:
        def __init__(self, mp):
            self.mp = mp

        def poll(self):
            if self.mp is None:
                return 0
            try:
                if self.mp.isPlaying():
                    return None
            except Exception:
                pass
            self.terminate()
            return 0

        def terminate(self):
            if self.mp is not None:
                try:
                    self.mp.stop()
                except Exception:
                    pass
                self.mp.release()
                self.mp = None

    def __init__(self, cls):
        self.cls = cls

    def start(self, path):
        mp = self.cls()
        try:
            mp.setDataSource(path)
            mp.prepare()
            mp.start()
        except Exception as e:
            mp.release()
            raise OSError(str(e))
        return self.Handle(mp)

    @classmethod
    def find(cls):
        try:
            import importlib
            jnius = importlib.import_module('jnius')
            return cls(jnius.autoclass('android.media.MediaPlayer'))
        except Exception:
            return None


class MixerPlayer:
    """SDL's mixer, through pygame.  Pydroid chooses how to run a script
    from the modules it imports, so the module's name is put together at
    run time: a Tk game must not be started as an SDL one."""
    music = True

    class Handle:
        def __init__(self, channel, snd):
            self.channel, self.snd = channel, snd

        def poll(self):
            ch = self.channel
            if ch and ch.get_busy() and ch.get_sound() is self.snd:
                return None
            return 0

        def terminate(self):
            if self.poll() is None:
                self.channel.stop()

    def __init__(self, mixer):
        self.mixer = mixer
        self.sounds = {}

    def start(self, path):
        snd = self.sounds.get(path)
        if snd is None:
            try:
                snd = self.sounds[path] = self.mixer.Sound(path)
            except Exception as e:
                raise OSError(str(e))
        return self.Handle(snd.play(), snd)

    @classmethod
    def find(cls):
        try:
            import importlib
            os.environ.setdefault('PYGAME_HIDE_SUPPORT_PROMPT', '1')
            mixer = importlib.import_module('py' + 'game.mixer')
            mixer.init(RATE, -16, 1, 512)
            mixer.set_num_channels(8)
            return cls(mixer)
        except Exception:
            return None


class WinsoundPlayer:
    """Windows' winsound: one sound at a time, so effects only."""
    music = False

    class Handle:
        def poll(self):
            return 0

        def terminate(self):
            pass

    def __init__(self, ws):
        self.ws = ws

    def start(self, path):
        self.ws.PlaySound(path, self.ws.SND_FILENAME | self.ws.SND_ASYNC)
        return self.Handle()

    @classmethod
    def find(cls):
        if not sys.platform.startswith('win'):
            return None
        try:
            import winsound
            return cls(winsound)
        except ImportError:
            return None


def find_player():
    player = CommandPlayer.find()
    if not player and ANDROID:
        player = MediaPlayer.find()
    return player or WinsoundPlayer.find() or MixerPlayer.find()


class Sound:
    def __init__(self, game_id):
        self.on = True              # the effects
        self.music_on = True
        from . import home_dir
        self.dir = os.path.join(home_dir(), '.cache', game_id)
        self.player = find_player()
        self.procs = []
        self.ready = set()
        self.music = {}             # the game's tunes, by name
        self.tunes = {}             # name: (WAV, seconds), once rendered
        self.tune = None            # the loop that should be playing
        self.stings = []            # stings waiting for their tune
        self.music_handle = None
        self.music_playing = None   # the WAV it is playing
        self.music_deadline = 0     # when what it plays should be over
        self.sting_until = 0        # a sting is playing until then
        if self.player:
            atexit.register(self.stop_music)

    @property
    def has_music(self):
        return bool(self.music) and getattr(self.player, 'music', False)

    @property
    def available(self):
        return self.player is not None

    def path(self, name):
        return os.path.join(self.dir, name + '.wav')

    def prepare(self):
        if not self.available:
            return
        try:
            os.makedirs(self.dir, exist_ok=True)
            for name, fn in EFFECTS.items():
                p = self.path(name)
                if not os.path.exists(p):
                    write_wav(p, fn())
                self.ready.add(name)
        except OSError:
            self.player = None

    def prepare_music(self, music):
        """Render the game's tunes on a thread of their own, the loop
        wanted first: pure Python takes a few seconds a tune, the first
        time.  The WAVs are named by a checksum of the tune, so editing
        one renders it again."""
        self.music = dict(music or {})
        if not self.has_music:
            return
        threading.Thread(target=self._render_music, daemon=True).start()

    def _render_music(self):
        order = sorted(self.music, key=lambda n: (
            n != self.tune, self.music[n].get('loop', True)))
        for name in order:
            tune = self.music[name]
            sig = zlib.crc32(json.dumps([tune, RATE, MUSIC_VOLUME],
                                        sort_keys=True).encode())
            path = os.path.join(self.dir, 'music-%s-%08x.wav' % (name, sig))
            try:
                if not os.path.exists(path):
                    os.makedirs(self.dir, exist_ok=True)
                    tmp = path + '.tmp'
                    write_wav(tmp, render_tune(tune))
                    os.replace(tmp, path)
                with wave.open(path) as w:
                    secs = w.getnframes() / w.getframerate()
            except (OSError, ValueError, wave.Error):
                continue
            self.tunes[name] = (path, secs)

    def set_tune(self, name):
        """The loop to play from now on (None: quiet)."""
        self.tune = name

    def sting(self, name):
        """A short piece played once, the loop stopping for it."""
        if self.music_on and self.has_music and name in self.music:
            self.stings.append((name, time.monotonic() + 3))

    # The loop plays again whenever it finishes; tick() is called many
    # times a second.

    def tick(self):
        if not self.has_music:
            return
        now = time.monotonic()
        h = self.music_handle
        busy = h is not None and h.poll() is None
        if busy and now > self.music_deadline:
            self.stop_music()               # a stuck player: start it over
            busy = False
        # a sting not rendered in time is dropped, not played late
        self.stings = [s for s in self.stings if s[1] > now]
        if not self.music_on:
            self.stings = []
            if h:
                self.stop_music()
            return
        for i, (name, _) in enumerate(self.stings):
            if name in self.tunes:
                del self.stings[:i + 1]
                path, secs = self.tunes[name]
                self.stop_music()
                if self._start(path, secs):
                    self.sting_until = now + secs
                return
        if busy and now < self.sting_until:
            return                          # let the sting finish
        want = self.tunes.get(self.tune, (None, 0))
        if busy and want[0] == self.music_playing:
            return
        self.stop_music()
        if want[0]:
            self._start(*want)

    def _start(self, path, secs):
        try:
            self.music_handle = self.player.start(path)
        except OSError:
            self.music_handle = None
            return False
        self.music_playing = path
        self.music_deadline = time.monotonic() + secs + 5
        return True

    def stop_music(self):
        h, self.music_handle = self.music_handle, None
        self.music_playing = None
        self.sting_until = 0
        if h is not None:
            try:
                h.terminate()
            except OSError:
                pass

    def play(self, name):
        """Play an effect, unless too many are still going: if the system's
        audio is stuck, players never exit, and they must not pile up."""
        if not self.on or name not in self.ready or not self.player:
            return
        self.procs = [h for h in self.procs if h.poll() is None]
        if len(self.procs) >= 4:
            return
        try:
            self.procs.append(self.player.start(self.path(name)))
        except OSError:
            pass

    def stop(self):
        for h in self.procs:
            try:
                h.terminate()
            except OSError:
                pass
        self.procs = []
        self.stop_music()


class Silent:
    """No sound at all (tests, screenshots, the self-test)."""
    on = False
    music_on = False
    available = False
    has_music = False

    def play(self, name):
        pass

    def prepare_music(self, music):
        pass

    def set_tune(self, name):
        pass

    def sting(self, name):
        pass

    def tick(self):
        pass

    def stop(self):
        pass

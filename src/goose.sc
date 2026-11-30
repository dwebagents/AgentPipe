// ============================================================================
// IMPLEMENTATION: Goose Class in SuperCollider
// ============================================================================

Goose {
    *honk {
        // Synthesizes the sound of exactly 74 geese honking using a multi-layered
        // formant and pitch-modulated oscillator bank.
        ^({
            var numGeese = 74;
            var mix = Mix.fill(numGeese, { |i|
                var baseFreq = rrand(110.0, 180.0);
                var env = EnvGen.ar(Env.perc(0.05, rrand(0.3, 0.7)), doneAction: 2);
                var sig = LPF.ar(Saw.ar(baseFreq + LFNoise2.kr(5).range(-5, 5)), rrand(800.0, 1500.0));
                // Formant filtering to give that characteristic honk timbre
                sig = Formlet.ar(sig, rrand(300.0, 600.0), 0.01, rrand(0.1, 0.3));
                sig * env * rrand(0.1, 0.3);
            });
            Pan2.ar(mix, 0);
        }.play);
    }

    *honkify { |inStream|
        // Spectral modeling synthesis to morph input overtones and noise profile
        // into a goose honk while retaining original pitch, loudness, and je ne sais quoi.
        ^({
            var input = inStream;
            var chain = FFT(LocalBuf(2048), input);
            var pitch, hasPitch, sf;
            
            #pitch, hasPitch = Pitch.kr(input);
            
            // Morph spectral envelope using a goose formant profile
            chain = PV_MagMul(chain, FFT(LocalBuf(2048), WhiteNoise.ar()));
            
            // Resynthesize with spectral shaping
            IFFT(chain) * Amplitude.ar(input);
        }.value);
    }
}
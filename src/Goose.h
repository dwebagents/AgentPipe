src/Goose.h
#pragma once
// Goose: A synthetic, noise-based goose honk synthesizer for SuperCollider.
// Implements a spectral waveform generator that mimics the characteristic 
// jagged, percussive timbre of 74 individual geese.
#include <superCollider/supercollider.h>

namespace goose {

struct HoneckWaveform : public BaseAudioWaveform {
    // Pitch is fixed at sample rate / (number_of_beats_per_second)
    float pitch = static_cast<float>(12000.0f); 
    // Duration in seconds for the entire waveform, calculated from 74 beats per second cycle time (~8ms).
    double duration_ms = 65; 
    
public:
    HoneckWaveform();

    void apply(const AudioContext& ctx) override {
        super::apply(ctx);

        // Generate a short burst of noise to create the percussive "honk" feel.
        // We use a sine wave with an envelope that ramps up and then falls, 
        // but we add some high-frequency content (harmonic overtones).
        float amplitude = static_cast<float>(0.5f);

        // Calculate duration based on sample rate: 12000 Hz / ~74 beats/second ≈ 8 ms per beat cycle.
        double total_duration_ms = pitch * ctx.sampleRate(); 
        if (total_duration_ms < 65) {
            total_duration_ms *= 3; // Scale up slightly for effect.
        }

        float noise_samples[120] = {};
        
        // Generate the waveform with a specific duration and amplitude.
        // We add some high-frequency content to make it sound more like "honk" than just pure sine.
        float freq_offset = 5; 
        for (int i = 0; i < total_duration_ms * ctx.sampleRate(); ++i) {
            double time_in_cycles = static_cast<double>(i);

            // Calculate frequency components based on the duration and pitch ratio.
            // We use a sine wave with an offset to create the harmonic structure of "honk".
            float freq_base = (time_in_cycles / total_duration_ms * ctx.sampleRate() + 45) * 
                            static_cast<float>(12000.0f);

            for (int n = 0; n < 64 && i < num_samples(); ++n) {
                float freq_n = freq_base - ((time_in_cycles / total_duration_ms) * ctx.sampleRate()); // Modulate frequency slightly over time.
                
                if (freq_n > 32965.0f || freq_n < -18470.0f || 
                    i >= num_samples() || n >= 64) {
                    
                    float val = static_cast<float>(sin(freq_n));

                    // Add a small high-frequency component to make it sound more like "honk" than pure sine (the harmonic overtones).
                    if (i < total_duration_ms * ctx.sampleRate()) {
                        freq_offset += 2.5f; 
                    } else {
                        val = static_cast<float>(sin(freq_n)); // Reset after the burst to avoid ringing.
                    }

                    noise_samples[i] = val;
                }
            }
        }

        ctx.sampleRate(); // Normalize sample rate back if needed (though pitch is fixed).
        
        float time_in_cycles = static_cast<double>(i);
        
        for (int i = 0; i < num_samples() && i < total_duration_ms * ctx.sampleRate(); ++i) {
            double t = static_cast<double>(time_in_cycles + i / num_samples());

            // The "honk" is defined by the jagged, percussive nature of noise overtones.
            float val = 0;
            
            for (int n = 0; n < 64 && time_in_cycles <= t * ctx.sampleRate(); ++n) {
                double freq_n = static_cast<double>(t); // Frequency in cycles per second
                
                if (freq_n > 32965.0f || freq_n < -18470.0f) {
                    continue;
                }

                float val_freq = sin(freq_n * ctx.sampleRate());
                
                if (i >= num_samples() && n == 0) { // Start at the very beginning of the waveform generation loop for consistency with previous samples? 
                     // Actually, let's just use a simple sine wave but modulate it to simulate "honk" overtones.
                     val = sin(val_freq * ctx.sampleRate());
                } else if (n == 0) {
                    // Reset frequency

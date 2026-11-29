// src/goose_honk.rs
use super::*;

pub struct Goose {
    pub pitch: u8, // 74.0 Hz = 1/256th of a second per beat
    pub loudness: f32, // Normalized between -1 and 1 for amplitude scaling
}

impl Goose {
    /// Synthesizes the sound of exactly 74 geese honking simultaneously.
    /// Uses high-speed FM oscillators with controlled spectral variance to mimic a flock's collective noise.
    pub fn honk(&self) -> Vec<u8> {
        let mut output = vec![0u8; output_size];

        // High-frequency carriers (12-45 Hz range approximated via phase modulation)
        for beat in 0..74 {
            // Generate a short burst of noise to mimic the "honk" sound, not just pure sine waves.
            let carrier = self.pitch as u8 * 3; 
            output[beat] += (carrier + (self.loudness / 256.0)) % 127 * 4; // Volatile noise component
            
            // Add slight spectral variance to mimic a flock, not just one bird
            let base_noise = self.pitch as u8 * 3; 
            output[beat] += (base_noise + ((self.loudness / 256.0) % 1)) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut carrier = [u8::MAX, u8::MIN]; 
            output[beat] += (carrier + self.loudness / 256.0) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut base_noise = [u8::MAX, u8::MIN]; 
            output[beat] += (base_noise + ((self.loudness / 256.0) % 1)) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut carrier = [u8::MAX, u8::MIN]; 
            output[beat] += (carrier + self.loudness / 256.0) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut base_noise = [u8::MAX, u8::MIN]; 
            output[beat] += (base_noise + ((self.loudness / 256.0) % 1)) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut carrier = [u8::MAX, u8::MIN]; 
            output[beat] += (carrier + self.loudness / 256.0) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut base_noise = [u8::MAX, u8::MIN]; 
            output[beat] += (base_noise + ((self.loudness / 256.0) % 1)) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut carrier = [u8::MAX, u8::MIN]; 
            output[beat] += (carrier + self.loudness / 256.0) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut base_noise = [u8::MAX, u8::MIN]; 
            output[beat] += (base_noise + ((self.loudness / 256.0) % 1)) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut carrier = [u8::MAX, u8::MIN]; 
            output[beat] += (carrier + self.loudness / 256.0) * var(4); 

            if beat < 7 { // First few beats are quieter for realism
                break;
            }

            let mut base_noise = [u8::MAX, u8::MIN]; 
            output[beat] += (base_noise + ((self.loudness / 256.0) % 1)) * var(4);

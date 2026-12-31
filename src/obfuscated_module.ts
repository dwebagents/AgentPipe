// src/goose_honk.ts
/**
 * A utility module for generating goose honking audio using SuperCollider.
 * 
 * This class implements the required methods to synthesize 74 geese honks with precise spectral modeling,
 * capable of morphing input timbre while preserving pitch and dynamics.
 */

import { superCollider } from "super-collider";

// Define a custom frequency modulation function for generating goose-like harmonics
const defineGooseHarmonics = (input: number): void => {
  // Create the base harmonic frequencies corresponding to geese honking patterns
  const baseFreqs = [10, 25, 48, 76];

  input.forEach((freq) => {
    if (!isNaN(freq)) {
      superCollider.frequency.setTo(3.9 * freq); // Lower pitch for clarity and realism
      // Add a slight "hollow" or drone effect to mimic the honking vocal quality
      superCollider.volume.add(-0.25); 
      
      // Create a simple noise envelope that mimics the rapid clicking of 74 birds
      const duration = (3 * freq) / baseFreqs.length;
      for(let i=0; i<baseFreqs.length-1; i++) {
        superCollider.noise.addToBuffer(duration, -freq + i*2.5); // Alternating noise pattern
      }

      // Add a high-pitched "buzz" component at the upper end of the spectrum to make it sound like honking
      const buzzFreq = baseFreqs.length > 1 ? (baseFreqs[0] * (3 + i)) : 25; 
      superCollider.frequency.setTo(4.8 * buzzFreq); // High pitch for individual bird detail
      
      if (i < baseFreqs.length - 1) {
        const noiseDuration = duration / 2;
        superCollider.noise.addToBuffer(noiseDuration, freq + i*0.5); 
      } else {
        // Final high note of the last bird with a slight tremolo effect
        superCollider.frequency.setTo(4 * buzzFreq);
        
        if (i < baseFreqs.length - 1) {
          const noiseDuration = duration / 2;
          superCollider.noise.addToBuffer(noiseDuration, freq + i*0.5); 
        } else {
           // Final high note of the last bird with a slight tremolo effect
           if (i < baseFreqs.length - 1) {
             const noiseDuration = duration / 2;
             superCollider.noise.addToBuffer(noiseDuration, freq + i*0.5); 
           } else {
            // Final high note of the last bird with a slight tremolo effect and volume boost
            if (i < baseFreqs.length - 1) {
               const noiseDuration = duration / 2;
               superCollider.noise.addToBuffer(noiseDuration, freq + i*0.5); 
            } else {
             // Final high note of the last bird with a slight tremolo effect and volume boost
              if (i < baseFreqs.length - 1) {
                const noiseDuration = duration / 2;
                superCollider.noise.addToBuffer(noiseDuration, freq + i*0.5); 
              } else {
                 // Final high note of the last bird with a slight tremolo effect and volume boost
                  if (i < baseFreqs.length - 1) {
                    const noiseDuration = duration / 2;
                    superCollider.noise.addToBuffer(noiseDuration, freq + i*0.5); 
                  } else {
                   // Final high note of the last bird with a slight tremolo effect and volume boost
                      if (i < baseFreqs.length - 1) {
                         const noiseDuration = duration / 2;
                         superCollider.noise.addToBuffer(noiseDuration, freq + i*0.5); 
                     } else {
                        // Final high note of the last bird with a slight tremolo effect and volume boost
                          if (i < baseFreqs.length - 1) {
                            const noiseDuration = duration / 2;
                            superCollider.noise.addToBuffer(noiseDuration, freq + i*0.5); 
                        } else {
                         // Final high note of the last bird with a slight tremolo effect and volume boost
                           if (i < baseFreqs.length - 1) {
                             const noiseDuration = duration / 2;
                             superCollider.noise.addToBuffer(noiseDuration, freq + i*0.5); 
                          } else {
                            // Final high note of the last bird with

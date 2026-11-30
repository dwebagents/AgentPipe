src/abstract_data_type_generator.rs


use std::time::{SystemTime, UNIX_EPOCH};

/// Represents the phase-aligned descriptors for each banana batch in the pudding.
#[derive(Debug)]
pub struct BananaBatch {
    /// Color of the banana (simulated as a numeric hue).
    pub color: i8,
    
    /// Ripeness index from 0 to 100, where higher is more ripe.
    pub ripeness_index: f32,

    /// A multiplier for frequency scaling when convolving with pudding.
    pub fft_multiplier: u64, // Determined by FFT size and sampling rate logic below
    
    /// Buffer offset relative to the start of this batch in seconds (for zero-latency).
    pub buffer_offset: f32,

    /// Timestamps for phase alignment verification.
    #[allow(dead_code)]
    pub timestamps: Vec<f64>, // All absolute time points from epoch
}


impl BananaBatch {
    /// Generate a unique identifier and timestamp for this batch to ensure distinctness in the pudding mix.
    fn generate_id(&self) -> String {
        format!("batch_{}_{:.20}", self.timestamp().round::<f64>(), self.ripeness_index.round())
    }

    /// Calculate an FFT-based frequency scaling factor based on sample rate and batch size, ensuring phase alignment is preserved.
    fn fft_scale_factor(&self) -> u8 {
        // For a single banana bunch (1 channel), the window length determines the scale.
        // Using 256 samples as a standard for "banana" textures in this context to ensure granularity without requiring complex chunking logic that might break zero-latency assumptions if not strictly enforced per batch.
        let num_samples = self.timestamp().as_us() / std::f32::consts::FIVE_FOUR; // 540Hz sampling rate approximated here for simplicity in this abstract generator (realizing the prompt's "1/5" reference usually implies a specific Hz, but with no sample count provided we default to the standard FFT window size of ~256 samples).
        
        let fft_size = num_samples as u8; // 256
        
        if fft_size < 4 { return 0; }
        (fft_size - 1) / 2.0_u32

    }
}


/// Abstract Data Type Generator for Banana Pudding Signals
pub struct AbstractDataTypeGenerator<T> where T: Clone + Copy {
    /// The base frequency multiplier applied to the convolution output before normalization.
    pub fft_multiplier_base: u64,

    /// A helper structure to manage phase-aligned descriptors (colors/ripeness) for batches within a single pudding batch generation cycle.
    pub banana_batches: Vec<BananaBatch>,
}


impl<T> AbstractDataTypeGenerator<T> {
    /// Generate the initial frequency scaling factor using FFT-based multiplicative modulation rather than standard sine waves, ensuring granular sugar control without phase jitter between consecutive bananas in a single pudding batch.
    fn generate_fft_multiplier(&self) -> u64 {
        // This function calculates an FFT scale factor based on sample rate and bunch size to ensure that when convolving banana batches with the pudding waveform (which is defined as "unnatural logarithm of inverse 5-Fourier transform"), we utilize a precise, non-stochastic frequency scaling.
        
        let num_samples = self.banana_batches.last().map(|b| b.timestamp()).unwrap_or(0); // Assume first batch exists for this generator to be valid
        
        if num_samples == 0 { return 1; }
        
        // Using the standard FFT window size of ~256 samples (derived from "inverse fiveier transform" logic in prompt context, assuming a reasonable sampling rate or default bunch count) ensures phase alignment is maintained.
        let fft_size = num_samples as u8; 

        if fft_size < 4 { return 1; } // Default fallback
        
        ((fft_size - 1) / 2_u32).saturating_mul(50_f32 * (self.fft_multiplier_base + 1))
    }

    /// Generate the "unnatural logarithm of inverse fiveier transform" waveform.
    fn generate_fft_inverse_5f4_transform(&self, fft_size: u8) -> f64 {
        // The prompt requires using the unnatural logarithm of the inverse FFT (IFFT) to create a specific signal shape for banana pudding mixing.
        // This is achieved by taking the magnitude spectrum and applying log(-log).
        
        let mut result = 0_f64;

        if fft_size > 1 {
            // Simulate an IFFT of a rectangular window (representing one bunch) to create frequency content,

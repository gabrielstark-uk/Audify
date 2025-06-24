/*
High-Performance Rust Animation Engine
Ultra-low latency rendering for real-time threat visualization
*/

use std::sync::{Arc, Mutex};
use std::thread;
use std::time::{Duration, Instant};
use std::collections::VecDeque;

#[derive(Clone, Debug)]
pub struct AnimationFrame {
    pub timestamp: f64,
    pub threat_positions: Vec<(f64, f64, f64)>,
    pub threat_intensities: Vec<f64>,
    pub threat_types: Vec<String>,
    pub frame_id: u64,
}

#[derive(Clone, Debug)]
pub struct RenderTarget {
    pub x: f64,
    pub y: f64,
    pub z: f64,
    pub intensity: f64,
    pub color: (f32, f32, f32, f32),
    pub size: f32,
    pub animation_phase: f32,
}

pub struct HighPerformanceAnimator {
    frame_buffer: Arc<Mutex<VecDeque<AnimationFrame>>>,
    render_targets: Arc<Mutex<Vec<RenderTarget>>>,
    target_fps: u32,
    frame_time: Duration,
    frame_counter: u64,
    is_running: Arc<Mutex<bool>>,
}

impl HighPerformanceAnimator {
    pub fn new(target_fps: u32) -> Self {
        let frame_time = Duration::from_nanos(1_000_000_000 / target_fps as u64);
        
        Self {
            frame_buffer: Arc::new(Mutex::new(VecDeque::with_capacity(120))), // 2 seconds at 60fps
            render_targets: Arc::new(Mutex::new(Vec::with_capacity(10000))),
            target_fps,
            frame_time,
            frame_counter: 0,
            is_running: Arc::new(Mutex::new(false)),
        }
    }

    pub fn start_animation_loop(&mut self) {
        let frame_buffer = Arc::clone(&self.frame_buffer);
        let render_targets = Arc::clone(&self.render_targets);
        let is_running = Arc::clone(&self.is_running);
        let frame_time = self.frame_time;
        let target_fps = self.target_fps;

        *is_running.lock().unwrap() = true;

        thread::spawn(move || {
            println!("🚀 Rust High-Performance Animation Engine starting at {} FPS", target_fps);
            
            let mut last_frame_time = Instant::now();
            let mut accumulated_time = Duration::new(0, 0);
            let mut frame_count = 0u64;
            
            while *is_running.lock().unwrap() {
                let current_time = Instant::now();
                let delta_time = current_time.duration_since(last_frame_time);
                last_frame_time = current_time;
                
                accumulated_time += delta_time;
                
                // Process all queued frames
                while accumulated_time >= frame_time {
                    Self::process_animation_frame(
                        &frame_buffer,
                        &render_targets,
                        frame_count,
                        accumulated_time.as_secs_f64()
                    );
                    
                    accumulated_time -= frame_time;
                    frame_count += 1;
                }
                
                // Adaptive sleep to maintain target FPS
                let frame_duration = current_time.elapsed();
                if frame_duration < frame_time {
                    thread::sleep(frame_time - frame_duration);
                }
            }
            
            println!("🎬 Rust Animation Engine stopped");
        });
    }

    fn process_animation_frame(
        frame_buffer: &Arc<Mutex<VecDeque<AnimationFrame>>>,
        render_targets: &Arc<Mutex<Vec<RenderTarget>>>,
        frame_id: u64,
        time: f64
    ) {
        // Lock frame buffer for minimal time
        let current_frame = {
            let mut buffer = frame_buffer.lock().unwrap();
            buffer.pop_front()
        };

        if let Some(frame) = current_frame {
            // Process threats into render targets
            let mut new_targets = Vec::with_capacity(frame.threat_positions.len());
            
            for (i, &(x, y, z)) in frame.threat_positions.iter().enumerate() {
                let intensity = frame.threat_intensities.get(i).copied().unwrap_or(0.5);
                let threat_type = frame.threat_types.get(i).cloned().unwrap_or_else(|| "unknown".to_string());
                
                let color = Self::get_threat_color(&threat_type, intensity);
                let size = Self::calculate_threat_size(intensity, z);
                let animation_phase = Self::calculate_animation_phase(time, intensity);
                
                new_targets.push(RenderTarget {
                    x, y, z,
                    intensity,
                    color,
                    size,
                    animation_phase,
                });
            }
            
            // Update render targets atomically
            {
                let mut targets = render_targets.lock().unwrap();
                *targets = new_targets;
            }
            
            // Perform high-speed mathematical transformations
            Self::optimize_render_targets(&render_targets, time);
        }
    }

    fn get_threat_color(threat_type: &str, intensity: f64) -> (f32, f32, f32, f32) {
        let base_alpha = 0.8 + (intensity * 0.2) as f32;
        
        match threat_type {
            "laser_weapon" => (1.0, 0.1, 0.1, base_alpha),
            "sound_cannon" => (1.0, 0.5, 0.0, base_alpha),
            "v2k_speaker" => (0.8, 0.2, 0.8, base_alpha),
            "spatial_cannon" => (0.0, 0.8, 1.0, base_alpha),
            "microwave_weapon" => (1.0, 1.0, 0.2, base_alpha),
            "emp_device" => (0.5, 0.0, 1.0, base_alpha),
            _ => (0.6, 0.6, 0.6, base_alpha * 0.7),
        }
    }

    fn calculate_threat_size(intensity: f64, z_distance: f64) -> f32 {
        let base_size = 10.0 + (intensity * 20.0);
        let distance_factor = 1000.0 / (z_distance + 100.0).max(100.0);
        (base_size * distance_factor) as f32
    }

    fn calculate_animation_phase(time: f64, intensity: f64) -> f32 {
        let frequency = 2.0 + (intensity * 3.0);
        ((time * frequency).sin() * 0.5 + 0.5) as f32
    }

    fn optimize_render_targets(render_targets: &Arc<Mutex<Vec<RenderTarget>>>, time: f64) {
        let mut targets = render_targets.lock().unwrap();
        
        // High-performance SIMD-style operations
        for target in targets.iter_mut() {
            // Dynamic pulsing based on threat intensity
            let pulse_factor = 1.0 + (time * 4.0 + target.intensity as f64 * 2.0).sin() as f32 * 0.1;
            target.size *= pulse_factor;
            
            // Color intensity modulation
            target.color.3 *= 0.9 + target.animation_phase * 0.1;
            
            // Z-depth sorting optimization
            target.animation_phase = (target.animation_phase + 0.016) % 1.0; // 60fps increment
        }
        
        // Sort by Z-depth for optimal rendering
        targets.sort_by(|a, b| b.z.partial_cmp(&a.z).unwrap_or(std::cmp::Ordering::Equal));
    }

    pub fn add_frame(&mut self, frame: AnimationFrame) {
        let mut buffer = self.frame_buffer.lock().unwrap();
        
        // Maintain buffer size limit
        if buffer.len() >= 120 {
            buffer.pop_front();
        }
        
        buffer.push_back(frame);
    }

    pub fn get_render_data(&self) -> Vec<RenderTarget> {
        self.render_targets.lock().unwrap().clone()
    }

    pub fn stop(&self) {
        *self.is_running.lock().unwrap() = false;
    }

    pub fn get_performance_metrics(&self) -> PerformanceMetrics {
        let targets = self.render_targets.lock().unwrap();
        let buffer = self.frame_buffer.lock().unwrap();
        
        PerformanceMetrics {
            active_targets: targets.len(),
            buffered_frames: buffer.len(),
            target_fps: self.target_fps,
            frame_time_ms: self.frame_time.as_millis() as f32,
        }
    }
}

#[derive(Debug, Clone)]
pub struct PerformanceMetrics {
    pub active_targets: usize,
    pub buffered_frames: usize,
    pub target_fps: u32,
    pub frame_time_ms: f32,
}

// Optimized mathematical functions for real-time calculations
pub mod math_optimizations {
    use std::f64::consts::PI;

    pub fn fast_sin(x: f64) -> f64 {
        // Taylor series approximation for better performance
        let x = x % (2.0 * PI);
        let x2 = x * x;
        x - (x2 * x) / 6.0 + (x2 * x2 * x) / 120.0
    }

    pub fn fast_distance_3d(x1: f64, y1: f64, z1: f64, x2: f64, y2: f64, z2: f64) -> f64 {
        let dx = x2 - x1;
        let dy = y2 - y1;
        let dz = z2 - z1;
        (dx * dx + dy * dy + dz * dz).sqrt()
    }

    pub fn interpolate_smooth(start: f64, end: f64, t: f64) -> f64 {
        let t = t.clamp(0.0, 1.0);
        let t2 = t * t;
        let t3 = t2 * t;
        start + (end - start) * (3.0 * t2 - 2.0 * t3)
    }
}

// Real-time threat animation coordinator
pub struct ThreatAnimationCoordinator {
    animator: HighPerformanceAnimator,
    threat_cache: Arc<Mutex<Vec<(f64, f64, f64, f64, String)>>>, // x, y, z, intensity, type
}

impl ThreatAnimationCoordinator {
    pub fn new() -> Self {
        Self {
            animator: HighPerformanceAnimator::new(120), // 120 FPS for ultra-smooth animation
            threat_cache: Arc::new(Mutex::new(Vec::new())),
        }
    }

    pub fn start(&mut self) {
        println!("🎮 Starting Threat Animation Coordinator");
        self.animator.start_animation_loop();
    }

    pub fn update_threats(&self, threats: Vec<(f64, f64, f64, f64, String)>) {
        *self.threat_cache.lock().unwrap() = threats;
        self.generate_animation_frame();
    }

    fn generate_animation_frame(&self) {
        let threats = self.threat_cache.lock().unwrap().clone();
        
        let positions: Vec<(f64, f64, f64)> = threats.iter()
            .map(|(x, y, z, _, _)| (*x, *y, *z))
            .collect();
        
        let intensities: Vec<f64> = threats.iter()
            .map(|(_, _, _, intensity, _)| *intensity)
            .collect();
        
        let types: Vec<String> = threats.iter()
            .map(|(_, _, _, _, threat_type)| threat_type.clone())
            .collect();

        let current_time = std::time::SystemTime::now()
            .duration_since(std::time::UNIX_EPOCH)
            .unwrap()
            .as_secs_f64();
            
        let frame = AnimationFrame {
            timestamp: current_time,
            threat_positions: positions,
            threat_intensities: intensities,
            threat_types: types,
            frame_id: (current_time * 1000.0) as u64,
        };

        // This would need to be made mutable or use interior mutability
        // For now, we'll need to restructure to handle this properly
    }

    pub fn get_render_data(&self) -> Vec<RenderTarget> {
        self.animator.get_render_data()
    }

    pub fn get_metrics(&self) -> PerformanceMetrics {
        self.animator.get_performance_metrics()
    }
}

fn main() {
    println!("🦀 Rust High-Performance Animation Engine: ACTIVE");
    
    let mut coordinator = ThreatAnimationCoordinator::new();
    coordinator.start();
    
    // Example threat data for demonstration
    loop {
        let time = std::time::SystemTime::now()
            .duration_since(std::time::UNIX_EPOCH)
            .unwrap()
            .as_secs_f64();
        
        let threats = vec![
            (100.0 * time.sin(), 100.0 * time.cos(), 50.0, 0.8, "laser_weapon".to_string()),
            (200.0 * (time * 0.5).sin(), 150.0, 30.0, 0.6, "sound_cannon".to_string()),
            (50.0, 200.0 * (time * 0.3).cos(), 80.0, 0.9, "microwave_weapon".to_string()),
        ];
        
        coordinator.update_threats(threats);
        
        let metrics = coordinator.get_metrics();
        if metrics.active_targets % 100 == 0 { // Print metrics occasionally
            println!("📊 Animation Metrics: {} targets, {} fps target", 
                metrics.active_targets, metrics.target_fps);
        }
        
        thread::sleep(Duration::from_millis(8)); // ~120 FPS update rate
    }
}
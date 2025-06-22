
use std::thread;
use std::time::Duration;

fn main() {
    println!("Rust Safety Renderer: ACTIVE");
    
    loop {
        render_safety_field();
        thread::sleep(Duration::from_millis(16));
    }
}

fn render_safety_field() {
    let time = std::time::SystemTime::now()
        .duration_since(std::time::UNIX_EPOCH)
        .unwrap()
        .as_secs_f64();
    
    let interference = (time * 2.0).sin() * 0.5 + 0.5;
    
    for x in 0..100 {
        for y in 0..100 {
            let distance = ((x*x + y*y) as f64).sqrt();
            let _field = (-distance / 50.0).exp() * interference;
        }
    }
}

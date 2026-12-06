// SCRIPT: STAIRCASE_INDEPENDENT_CHECK_RUST
// Samwise port of claude-labelled-staircase-beyond-26/independent.cpp to Rust, parallel over the first gap.
// Usage: indep_rs L h need [threads]  -> prints exists + total visited (same count as the C++ for "no cover" cases).
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Arc;

struct S { l: i32, h: i32, need: i32, taken: [bool; 512], g: [i32; 64], visited: u64 }

fn rec(s: &mut S, i: i32, k: i32) -> bool {
    s.visited += 1;
    if k + (s.h * (s.h + 1) - i * (i + 1)) / 2 < s.need { return false; }
    if i == s.h { return k >= s.need; }
    let mut added = [0i32; 64];
    for x in 1..=s.l {
        let mut d = x; let mut used = 0usize; let mut ok = true;
        let mut j = i;
        while d <= s.l {
            if s.taken[d as usize] { ok = false; break; }
            s.taken[d as usize] = true; added[used] = d; used += 1;
            if j == 0 { break; }
            d += s.g[(j - 1) as usize];
            j -= 1;
        }
        if ok {
            s.g[i as usize] = x;
            if rec(s, i + 1, k + used as i32) { return true; }
        }
        while used > 0 { used -= 1; s.taken[added[used] as usize] = false; }
    }
    false
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let l: i32 = a[1].parse().unwrap(); let h: i32 = a[2].parse().unwrap(); let need: i32 = a[3].parse().unwrap();
    let threads: usize = a.get(4).map(|t| t.parse().unwrap()).unwrap_or(4);
    // root node (i = 0): prune check counts as one visit
    let root_pruned = 0 + (h * (h + 1)) / 2 < need;
    let next = Arc::new(AtomicUsize::new(1));
    let mut hs = vec![];
    for _ in 0..threads {
        let next = next.clone();
        hs.push(std::thread::spawn(move || {
            let mut vis = 0u64; let mut found: Option<Vec<i32>> = None;
            loop {
                let x0 = next.fetch_add(1, Ordering::SeqCst) as i32;
                if x0 > l { break; }
                let mut s = S { l, h, need, taken: [false; 512], g: [0; 64], visited: 0 };
                // place first gap x0 : label x0 taken (single suffix)
                s.taken[x0 as usize] = true; s.g[0] = x0;
                if rec(&mut s, 1, 1) { found = Some(s.g[..h as usize].to_vec()); }
                vis += s.visited;
                if found.is_some() { break; }
            }
            (vis, found)
        }));
    }
    let mut total = 1u64; let mut found = None;
    for t in hs { let (v, f) = t.join().unwrap(); total += v; if f.is_some() { found = f; } }
    if root_pruned { total = 1; found = None; }
    match found {
        Some(g) => println!("{{\"L\":{},\"h\":{},\"need\":{},\"exists\":true,\"visited_partial\":{},\"gaps\":{:?}}}", l, h, need, total, g),
        None => println!("{{\"L\":{},\"h\":{},\"need\":{},\"exists\":false,\"visited\":{}}}", l, h, need, total),
    }
}

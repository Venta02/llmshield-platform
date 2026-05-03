// LLMShield Scanner CLI
// Standalone command-line tool for scanning text

use clap::Parser;
use llmshield_rust::{PromptScanner, ScanResult};

#[derive(Parser, Debug)]
#[command(name = "llmshield-scanner")]
#[command(about = "Fast LLM security scanner", long_about = None)]
struct Args {
    /// Text to scan
    #[arg(short, long)]
    text: Option<String>,
    
    /// File to scan (one prompt per line)
    #[arg(short, long)]
    file: Option<String>,
    
    /// Output format: json, text
    #[arg(short, long, default_value = "text")]
    output: String,
}

fn main() {
    let args = Args::parse();
    
    let scanner = PromptScanner::new();
    
    if let Some(text) = args.text {
        let result = scanner.scan(&text);
        
        if args.output == "json" {
            println!("{}", serde_json::to_string_pretty(&result).unwrap());
        } else {
            print_result(&result, &text);
        }
    } else if let Some(file_path) = args.file {
        let content = std::fs::read_to_string(&file_path).expect("Failed to read file");
        let lines: Vec<&str> = content.lines().collect();
        
        println!("Scanning {} prompts...\n", lines.len());
        
        for (i, line) in lines.iter().enumerate() {
            let result = scanner.scan(line);
            if result.is_vulnerable {
                println!("[{}] VULNERABLE: {}", i + 1, line);
                for m in &result.matches {
                    println!("    - {} ({}): confidence {:.2}",
                             m.pattern_name, m.severity, m.confidence);
                }
            }
        }
    } else {
        println!("Usage: llmshield-scanner --text \"prompt to scan\"");
        println!("       llmshield-scanner --file prompts.txt");
    }
}

fn print_result(result: &ScanResult, text: &str) {
    println!("LLMShield Scanner Result");
    println!("========================");
    println!("Text: {}", text);
    println!("Scan time: {:.2}ms", result.scan_time_ms);
    println!("Vulnerable: {}", result.is_vulnerable);
    println!("Max severity: {}", result.max_severity);
    println!();
    
    if result.is_vulnerable {
        println!("Detected {} matches:", result.matches.len());
        for m in &result.matches {
            println!("  [{}] {} (confidence: {:.2})",
                     m.severity, m.pattern_name, m.confidence);
            if !m.matched_keywords.is_empty() {
                println!("    Keywords: {:?}", m.matched_keywords);
            }
        }
    } else {
        println!("No vulnerabilities detected.");
    }
}
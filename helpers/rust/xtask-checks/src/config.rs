//! Configuration for one repository check run.

use std::path::PathBuf;

/// Settings controlling a repository check run.
#[derive(Debug, Clone)]
pub struct Config {
    /// Source roots inspected for `.rs` files, relative to the current directory.
    pub roots: Vec<PathBuf>,

    /// Maximum non-blank lines in one source file.
    pub max_file_lines: usize,

    /// Functions longer than this many lines fail, counting signature and braces.
    pub max_function_lines: usize,

    /// Maximum brace nesting inside one function.
    pub max_nesting: usize,

    /// Token window treated as a duplicate.
    pub duplicate_run: usize,

    /// Identifier tokens a duplicate window must contain.
    pub min_identifiers: usize,

    /// Generated value spellings rejected inside literal branches.
    pub generated_spellings: Vec<String>,

    /// Extra path prefixes exempt from scalability checks.
    pub scalability_exempt_prefixes: Vec<PathBuf>,

    /// Whether generic public API naming and field-shape checks run.
    pub check_api: bool,
}

impl Default for Config {
    fn default() -> Self {
        Self {
            roots: vec![PathBuf::from("src")],
            max_file_lines: 400,
            max_function_lines: 60,
            max_nesting: 4,
            duplicate_run: 40,
            min_identifiers: 8,
            generated_spellings: Vec::new(),
            scalability_exempt_prefixes: Vec::new(),
            check_api: true,
        }
    }
}

use super::*;

fn spacing_failures(text: &str) -> Vec<(usize, &'static str)> {
    spacing::failures(text)
}

#[test]
fn doc_comment_spacing_flags_a_new_top_level_item() {
    let text = "const FIRST: u32 = 1;\n/// Second.\nconst SECOND: u32 = 2;\n";

    assert_eq!(spacing_failures(text).len(), 1);
}

#[test]
fn doc_comment_spacing_flags_a_struct_field() {
    let text = "struct Sample {\n    first: u32,\n    /// Second.\n    second: u32,\n}\n";

    assert_eq!(spacing_failures(text).len(), 1);
}

#[test]
fn doc_comment_spacing_flags_an_enum_variant() {
    let text = "enum Sample {\n    First,\n    /// Second.\n    Second,\n}\n";

    assert_eq!(spacing_failures(text).len(), 1);
}

#[test]
fn doc_comment_spacing_flags_a_field_attribute() {
    let text = "struct Sample {\n    first: u32,\n    #[serde(default)]\n    second: u32,\n}\n";

    assert_eq!(spacing_failures(text).len(), 1);
}

#[test]
fn ordinary_comment_after_a_statement_needs_a_blank_line() {
    let text = "fn sample() {\n    one();\n    // Explain.\n    two();\n}\n";

    assert_eq!(spacing_failures(text).len(), 1);
}

#[test]
fn doc_comment_spacing_allows_groups_attributes_and_openers() {
    let text = "const FIRST: u32 = 1;\n\n/// Second.\nconst SECOND: u32 = 2;\n\n#[derive(Debug)]\n/// Third.\nstruct Third;\n\nstruct Sample {\n    /// First.\n    first: u32,\n\n    #[serde(default)]\n    /// Second.\n    second: u32,\n\n    #[serde(default)]\n    #[serde(rename = \"third\")]\n    third: u32,\n}\n";

    assert!(spacing_failures(text).is_empty());
}

fn statement_spacing_messages(text: &str) -> Vec<String> {
    let file = syn::parse_file(text).expect("parse");

    spacing::statement_failures(&file)
        .into_iter()
        .map(|(_, message)| message)
        .collect()
}

#[test]
fn tail_expression_after_a_statement_needs_a_blank_line() {
    let tight = "fn sample() -> Option<u32> {\n    let value = 1;\n    Some(value)\n}\n";
    let spaced = "fn sample() -> Option<u32> {\n    let value = 1;\n\n    Some(value)\n}\n";

    assert_eq!(statement_spacing_messages(tight).len(), 1);
    assert!(statement_spacing_messages(spaced).is_empty());
}

#[test]
fn explicit_return_after_a_statement_needs_a_blank_line() {
    let tight =
        "fn sample(value: u32) -> u32 {\n    let doubled = value * 2;\n    return doubled;\n}\n";
    let spaced =
        "fn sample(value: u32) -> u32 {\n    let doubled = value * 2;\n\n    return doubled;\n}\n";

    assert_eq!(statement_spacing_messages(tight).len(), 1);
    assert!(statement_spacing_messages(spaced).is_empty());
}

#[test]
fn single_expression_block_needs_no_blank_line() {
    let text = "fn sample() -> Option<u32> {\n    Some(1)\n}\n";

    assert!(statement_spacing_messages(text).is_empty());
}

fn api_messages(source: &str) -> Vec<String> {
    let file: syn::File = syn::parse_str(source).expect("parse");

    api::failures(&file, false)
        .into_iter()
        .map(|violation| violation.message)
        .collect()
}

#[test]
fn api_rules_reject_arrays_generic_names_and_numbered_fields() {
    let messages = api_messages(
        "pub struct Sample { pub translation: [f32; 3], row0: f32 }\nstruct Vector3 { x: f32 }\npub(crate) struct Hidden { values: [f32; 2] }\n",
    );

    assert!(
        messages
            .iter()
            .any(|message| message.contains("fixed-size array"))
    );
    assert!(
        messages
            .iter()
            .any(|message| message.contains("numbered field"))
    );
    assert!(
        messages
            .iter()
            .any(|message| message.contains("generic component type"))
    );
}

#[test]
fn api_rules_reject_unnamed_enum_variants() {
    let messages = api_messages("pub enum Mode { Open(u32) }\n");

    assert!(
        messages
            .iter()
            .any(|message| message.contains("unnamed fields"))
    );
}

#[test]
fn const_rules_reject_variant_like_constant_groups() {
    let file: syn::File = syn::parse_str(
        "const EXTENSION_NIF: u8 = 1;\nconst EXTENSION_KF: u8 = 2;\nconst EXTENSION_DDS: u8 = 3;\n",
    )
    .expect("parse");

    let messages: Vec<_> = consts::failures(&file)
        .into_iter()
        .map(|violation| violation.message)
        .collect();

    assert!(
        messages
            .iter()
            .any(|message| message.contains("use an enum"))
    );
}

fn scalability_messages(source: &str) -> Vec<String> {
    let file: syn::File = syn::parse_str(source).expect("parse");

    scalability::failures(&file, false)
        .into_iter()
        .map(|violation| violation.message)
        .collect()
}

#[test]
fn scalability_rules_reject_unbounded_channels_raw_threads_and_fs_write() {
    let messages = scalability_messages(
        "fn bad() { let _ = std::sync::mpsc::channel::<u8>(); std::thread::spawn(|| {}); std::fs::write(\"a\", b\"b\"); }",
    );

    assert!(
        messages
            .iter()
            .any(|message| message.contains("unbounded channel"))
    );
    assert!(
        messages
            .iter()
            .any(|message| message.contains("raw thread::spawn"))
    );
    assert!(
        messages
            .iter()
            .any(|message| message.contains("direct fs::write"))
    );
}

#[test]
fn scalability_rules_require_named_worker_threads() {
    let unnamed =
        scalability_messages("fn bad() { let _ = std::thread::Builder::new().spawn(|| {}); }");

    assert!(
        unnamed
            .iter()
            .any(|message| message.contains("Builder::new().name"))
    );

    let good = scalability_messages(
        "fn good() { let _ = std::thread::Builder::new().name(\"worker\".to_string()).spawn(|| {}); let _ = std::sync::mpsc::sync_channel::<u8>(1); }",
    );

    assert!(good.is_empty(), "{good:?}");
}

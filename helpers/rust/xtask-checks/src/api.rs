//! Public API naming and field-shape rules.

use syn::spanned::Spanned;

/// One API rule violation with its source line.
pub(crate) struct Violation {
    /// Line where the violation starts.
    pub(crate) line: usize,

    /// Human-readable reason.
    pub(crate) message: String,
}

/// Checks every item for array fields, generic names and numbered fields.
pub(crate) fn failures(file: &syn::File, test_support: bool) -> Vec<Violation> {
    let mut violations = Vec::new();
    visit_items(&file.items, test_support, &mut violations);

    violations
}

/// Walks module items in source order.
fn visit_items(items: &[syn::Item], test_support: bool, violations: &mut Vec<Violation>) {
    for item in items {
        visit_item(item, test_support, violations);
    }
}

/// Checks one item and descends into inline modules.
fn visit_item(item: &syn::Item, test_support: bool, violations: &mut Vec<Violation>) {
    match item {
        syn::Item::Mod(module) => {
            if let Some((_, items)) = &module.content {
                visit_items(items, test_support, violations);
            }
        }
        syn::Item::Struct(item) => check_struct(item, test_support, violations),
        syn::Item::Enum(item) => check_enum(item, test_support, violations),
        syn::Item::Type(item) => check_type_name(&item.ident, item.span(), violations),
        _ => {}
    }
}

/// Checks one struct declaration.
fn check_struct(item: &syn::ItemStruct, test_support: bool, violations: &mut Vec<Violation>) {
    check_type_name(&item.ident, item.span(), violations);

    for field in &item.fields {
        check_field(
            &field.vis,
            &field.ident,
            &field.ty,
            field.span(),
            &item.ident,
            test_support,
            violations,
        );
    }
}

/// Checks one enum declaration and its variant fields.
fn check_enum(item: &syn::ItemEnum, test_support: bool, violations: &mut Vec<Violation>) {
    check_type_name(&item.ident, item.span(), violations);

    for variant in &item.variants {
        check_variant(variant, test_support, violations);
    }
}

/// Checks one enum variant and its public fields.
fn check_variant(variant: &syn::Variant, test_support: bool, violations: &mut Vec<Violation>) {
    if matches!(&variant.fields, syn::Fields::Unnamed(_)) {
        violations.push(Violation {
            line: variant.span().start().line,
            message: format!("{} has unnamed fields", variant.ident),
        });
    }

    for field in &variant.fields {
        check_field(
            &syn::Visibility::Public(syn::token::Pub::default()),
            &field.ident,
            &field.ty,
            field.span(),
            &variant.ident,
            test_support,
            violations,
        );
    }
}

/// Rejects generic component type names.
fn check_type_name(ident: &syn::Ident, span: proc_macro2::Span, violations: &mut Vec<Violation>) {
    let name = ident.to_string();
    let generic = matches!(
        name.as_str(),
        "Vector2" | "Vector3" | "Vector4" | "Matrix3" | "Matrix4" | "Vec2" | "Vec3" | "Vec4"
    );

    if generic {
        violations.push(Violation {
            line: span.start().line,
            message: format!("{name} is a generic component type; name the value for its role"),
        });
    }
}

/// Checks one named field's visibility, type and spelling.
fn check_field(
    visibility: &syn::Visibility,
    ident: &Option<syn::Ident>,
    ty: &syn::Type,
    span: proc_macro2::Span,
    owner: &syn::Ident,
    test_support: bool,
    violations: &mut Vec<Violation>,
) {
    let Some(ident) = ident else {
        return;
    };
    let name = ident.to_string();

    if name.bytes().any(|byte| byte.is_ascii_digit()) {
        violations.push(Violation {
            line: span.start().line,
            message: format!("{name} uses a numbered field name; use a clear name"),
        });
    }

    let exposed = !matches!(visibility, syn::Visibility::Inherited);

    if !test_support && exposed && type_has_array(ty) {
        violations.push(Violation {
            line: span.start().line,
            message: format!("{owner}::{name} exposes a fixed-size array; use named fields"),
        });
    }
}

/// Returns whether a type contains a fixed-size array anywhere in its shape.
fn type_has_array(ty: &syn::Type) -> bool {
    type_contains(ty, &|inner| matches!(inner, syn::Type::Array(_)))
}

/// Walks a type and tests each nested type node.
fn type_contains(ty: &syn::Type, predicate: &impl Fn(&syn::Type) -> bool) -> bool {
    if predicate(ty) {
        return true;
    }

    match ty {
        syn::Type::Reference(reference) => type_contains(&reference.elem, predicate),
        syn::Type::Paren(paren) => type_contains(&paren.elem, predicate),
        syn::Type::Group(group) => type_contains(&group.elem, predicate),
        syn::Type::Path(path) => path.path.segments.iter().any(|segment| {
            let syn::PathArguments::AngleBracketed(arguments) = &segment.arguments else {
                return false;
            };

            arguments.args.iter().any(|argument| match argument {
                syn::GenericArgument::Type(inner) => type_contains(inner, predicate),
                _ => false,
            })
        }),
        syn::Type::Tuple(tuple) => tuple
            .elems
            .iter()
            .any(|inner| type_contains(inner, predicate)),
        _ => false,
    }
}

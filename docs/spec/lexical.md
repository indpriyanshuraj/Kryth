# Lexical structure

**Status: Provisional.**

## Source encoding

- Source files are UTF-8, without a byte order mark.
- Line endings are `LF`. A `CRLF` pair is accepted and normalised to `LF` before
  lexing, so column numbers match what an editor shows.
- A file that is not valid UTF-8 is rejected with a diagnostic naming the byte
  offset, not with a panic.

## Identifiers

An identifier starts with `XID_Start` or `_` and continues with `XID_Continue`.
Unicode identifiers are allowed in the same positions as ASCII ones. Two
identifiers are equal if their Unicode normalisation form NFC is equal.

Convention, enforced by the formatter rather than the compiler:

| Kind                | Convention          | Example            |
| ------------------- | ------------------- | ------------------ |
| binding, function   | `snake_case`        | `take_damage`      |
| type, trait, enum   | `UpperCamelCase`    | `NetworkState`     |
| constant            | `SCREAMING_SNAKE`   | `MAX_RETRIES`      |

## Keywords

```text
as      async    await    break     catch    const    continue
else    enum     false    fn        for      if       impl
import  in       let      loop      match    mod      pub
return  struct   trait    true      try      unsafe   use
var     while
```

Keywords are reserved and cannot be identifiers. `_` is reserved as the
wildcard pattern and cannot be a binding name.

## Comments

```kryth
// line comment
/// documentation comment, attaches to the following item
/* block comment, /* nests */ still inside */
```

A documentation comment attaches to the next declaration. An unattached one is a
warning, not an error.

## Literals

### Integers

```text
42        0xFF      0b1010     0o755     1_000_000
```

- Underscores are separators and may not lead or trail.
- The type is inferred from context. Without context the literal is `Int`
  (64-bit signed). A literal that does not fit its inferred type is a
  compile-time error, never a silent truncation.

### Floating point

```text
3.5       1.0e9     2.5e-3    0.5
```

- A float literal always has a decimal point or an exponent, so `3` and `3.0`
  are different literals of different default types.
- Without context a float literal is `Float64`.

### Booleans, characters, strings

```kryth
true
'a'                 // Char: one Unicode scalar value
"hello"             // String
"tab\there"         // escapes: \n \t \r \0 \\ \" \' \u{1F600}
r"raw \n is literal"  // raw string, no escape processing
"""
multi-line strings use triple quotes
"""
```

- `Char` holds exactly one Unicode scalar value; a multi-scalar grapheme is a
  `String`.
- String literals are UTF-8 and may contain any scalar value except an
  unescaped `"`.

### Unit

`()` is the unit value, and `Unit` its type. It is the result of a function with
no `->` clause, and of a block whose tail expression is absent.

## Token categories

The lexer emits: identifier, keyword, integer, float, string, char, punctuation,
`INDENT`, `DEDENT`, `NEWLINE`, `EOF`.

`INDENT` and `DEDENT` are produced only where an indentation block begins or
ends; inside parentheses, brackets and braces the off-side rule is suspended and
newlines are insignificant. See [Grammar](grammar.md).

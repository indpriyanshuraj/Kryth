# Grammar

**Status: Provisional.** The EBNF below is the reference grammar. If an example
anywhere else disagrees with it, the example is wrong.

## Blocks: braces and indentation

Kryth has one block construct with two surface forms. The lexer normalises both
into the same token stream, so the parser never knows which was written.

```kryth
fn a(x: Int) -> Int {
    x + 1
}

fn b(x: Int) -> Int:
    x + 1
```

Rules, from decision record [0001](../decisions/0001-hybrid-block-syntax.md):

1. A block opens with `{` or with `:` followed by an indented line.
2. Indentation is measured in columns; a tab counts as the next multiple of
   four. Mixed tabs and spaces on one line are an error.
3. A block ends at the first line indented less than the block's first line.
4. Inside `(`, `[` and `{`, the off-side rule is suspended. Newlines and
   indentation there are insignificant.
5. Braces and indentation may not be mixed inside a single block. A file may use
   both forms in different blocks; the formatter normalises per file.
6. A blank line or a comment-only line does not end a block.

## EBNF

```text
program        = { item } ;

item           = attribute* visibility? item_kind ;
item_kind      = function | struct_def | enum_def | trait_def
               | impl_block | module_decl | import_decl | const_decl ;

visibility     = "pub" [ "(" "pkg" ")" ] ;
attribute      = "@" ident [ "(" attr_args ")" ] NEWLINE ;

function       = "fn" ident [ generics ] "(" [ params ] ")" [ "->" type ] block ;
params         = [ receiver [ "," ] ] param { "," param } [ "," ] ;
receiver       = [ "&" [ "mut" ] ] "self" ;
param          = [ "&" [ "mut" ] ] ident ":" type [ "=" expr ] ;

struct_def     = "struct" ident [ generics ] "{" { field "," } "}" ;
field          = ident ":" type ;
enum_def       = "enum" ident [ generics ] "{" { variant "," } "}" ;
variant        = ident [ "(" type { "," type } ")" ] ;
trait_def      = "trait" ident [ generics ] "{" { function_sig } "}" ;
function_sig   = "fn" ident "(" [ params ] ")" [ "->" type ] ;
impl_block     = "impl" [ generics ] type [ ":" trait_bounds ] "{" { function } "}" ;

module_decl    = "mod" ident block ;
import_decl    = "import" path [ "::" "{" ident_list "}" ] [ "as" ident ] ;
const_decl     = "const" ident [ ":" type ] "=" expr NEWLINE ;

block          = "{" { statement } [ expr ] "}" ;        (* normalised form *)
statement      = let_stmt | var_stmt | assign | expr_stmt | item ;
let_stmt       = "let" pattern [ ":" type ] "=" expr NEWLINE ;
var_stmt       = "var" pattern [ ":" type ] "=" expr NEWLINE ;
assign         = expr "=" expr NEWLINE ;
expr_stmt      = expr NEWLINE ;

expr           = match_expr | if_expr | loop_expr | binary ;
if_expr        = "if" expr block [ "else" ( if_expr | block ) ] ;
match_expr     = "match" expr "{" { arm } "}" ;
arm            = pattern [ "if" expr ] "=>" ( expr | block ) "," ;
loop_expr      = "while" expr block | "loop" block | for_expr ;
for_expr       = "for" pattern "in" expr block ;
try_expr       = "try" block "catch" [ ident ] block ;

binary         = unary { binop unary } ;
unary          = ( "-" | "!" | "*" | "&" [ "mut" ] ) unary | postfix ;
postfix        = primary { call | index | field | "?" } ;
call           = "(" [ args ] ")" ;
args           = arg { "," arg } [ "," ] ;
arg            = [ ident "=" ] expr ;
primary        = literal | path | "(" expr ")" | block | struct_lit | array_lit ;

path           = ident { "::" ident } ;
pattern        = "_" | literal | ident | path [ "(" [ pattern { "," pattern } ] ")" ]
               | range_pat ;
range_pat      = literal ( ".." | "..=" ) literal ;
```

## Method receivers

A method's first parameter may be a receiver — `self`, `&self` or `&mut self` —
written without a type. Its type is the `impl` target, so writing it out is
redundant and not allowed:

```kryth
impl Player {
    fn take_damage(&mut self, amount: Int) {
        self.health = self.health - amount
    }
}
```

Every other parameter is annotated. A function that is not inside an `impl`
block has no receiver.

## Statements and semicolons

From decision record [0002](../decisions/0002-semicolons-and-tail-values.md):

- A statement ends at a newline. Semicolons are accepted and are **semantically
  inert**.
- A statement continues on the next line when the line ends with a binary
  operator, a comma, an opening delimiter, or `=`, or when the next line begins
  with `.`, `?`, or a binary operator.
- The tail expression of a block is its value. A declaration, an assignment or a
  unit-valued statement in tail position makes the block `Unit`.
- There is no "semicolon suppresses the value" rule. To discard a value, bind it
  to `_`.

## Operator precedence

Highest first. All binary operators are left-associative except `=`.

| Level | Operators                     | Notes                          |
| ----- | ----------------------------- | ------------------------------ |
| 1     | `.` `()` `[]` `?`             | postfix                        |
| 2     | `-` `!` `*` `&` `&mut`        | prefix                         |
| 3     | `as`                          | explicit cast                  |
| 4     | `*` `/` `%`                   |                                |
| 5     | `+` `-`                       |                                |
| 6     | `..` `..=`                    | non-associative, ranges        |
| 7     | `<` `<=` `>` `>=`             | non-associative                |
| 8     | `==` `!=`                     | non-associative                |
| 9     | `&&`                          | short-circuit                  |
| 10    | `\|\|`                        | short-circuit                  |
| 11    | `=`                           | right-associative, statement   |

## Control flow forms

```kryth
if cond { a } else { b }        // value-producing
let x = if ok { 1 } else { 0 }

for i in 0..10 { }              // exclusive
for i in 0..=10 { }             // inclusive
while running { }
loop { break }

match state {
    NetworkState::Disconnected => "offline",
    NetworkState::Connected(name) if name.len > 0 => name,
    _ => "unknown",
}
```

`match` must be exhaustive. A missing arm is an error listing the missing
patterns; an unreachable arm is a warning.

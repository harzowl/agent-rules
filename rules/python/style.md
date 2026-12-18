# Python style

- Put a blank line between adjacent statements in the same body when either statement is a compound block (`if`, `for`, `while`, `try`, `with`, `match`, `def`, `class`, and their `async` forms). The same applies when one statement is an assignment and the other is not, and when one statement is a `return` and the other is not.
- Consecutive assignments and consecutive plain expression statements stay together. Clauses of one compound statement (`if`/`elif`/`else`, `try`/`except`/`else`/`finally`, loop `else`) count as one block, and a leading module, function or class docstring does not force a blank line before the next statement. The repository check enforces this.

  Passing:

  ```python
  def total(values):
      result = 0

      for value in values:
          result += value

      return result
  ```

  Failing:

  ```python
  def total(values):
      result = 0
      for value in values:
          result += value
      return result
  ```

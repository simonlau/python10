# How to Use Python Lambda Functions

> Source: https://realpython.com/python-lambda/
> Collected: 2026-12-16
> Published: 2026-12-11 (page shows "Updated Dec 11, 2026"; original publication date not shown)

By Andre Burgaud. Reading time estimate 46m. Intermediate.

Python and other languages like Java, C#, and even C++ have had lambda functions added to their syntax, whereas languages like LISP or the ML family of languages, Haskell, OCaml, and F#, use lambdas as a core concept.

Python lambdas are little, anonymous functions, subject to a more restrictive but more concise syntax than regular Python functions.

By the end of this tutorial, you'll understand that:

- A Python lambda function is a single expression introduced by the `lambda` keyword, with no name of its own.
- A lambda compiles to the same bytecode as an equivalent `def` function, but it shows up as `<lambda>` in tracebacks.
- Lambdas can't contain statements or type annotations, so regular functions are the better choice for anything beyond a one-liner.
- Lambdas work well as key functions and short callbacks, for example in `sorted()`, `map()`, `timeit()`, or a Tkinter button.
- PEP 8 discourages binding a lambda to a name, and comprehensions often read better than `map()` or `filter()` with a lambda.

Notes: You'll see some code examples using `lambda` that seem to blatantly ignore Python style best practices. This is only intended to illustrate lambda calculus concepts or to highlight the capabilities of Python `lambda`. Those questionable examples will be contrasted with better approaches or alternatives as you progress through the article.

This tutorial is mainly for intermediate to experienced Python programmers, but it is accessible to any curious minds with interest in programming and lambda calculus.

All the examples included in this tutorial have been tested with Python 3.15. The interactive examples use the Python REPL, which since Python 3.13 reports `<python-input-N>` instead of `<stdin>` in tracebacks.

## Lambda Calculus

Lambda expressions in Python and other programming languages have their roots in lambda calculus, a model of computation invented by Alonzo Church. You'll uncover when lambda calculus was introduced and why it's a fundamental concept that ended up in the Python ecosystem.

### History of Lambda Calculus

Alonzo Church formalized lambda calculus, a language based on pure abstraction, in the 1930s. Lambda functions are also referred to as lambda abstractions, a direct reference to the abstraction model of Alonzo Church's original creation.

Lambda calculus can encode any computation. It is Turing complete, but contrary to the concept of a Turing machine, it is pure and does not keep any state.

Functional languages get their origin in mathematical logic and lambda calculus, while imperative programming languages embrace the state-based model of computation invented by Alan Turing.

The two models of computation, lambda calculus and Turing machines, are equivalent: anything that one of them can compute, the other can compute as well. This equivalence is a proven result, and it's one of the foundations of the Church-Turing thesis.

Functional languages directly inherit the lambda calculus philosophy, adopting a declarative approach of programming that emphasizes abstraction, data transformation, composition, and purity (no state and no side effects). Examples of functional languages include Haskell, Lisp, or Erlang.

By contrast, the Turing Machine led to imperative programming found in languages like Fortran, C, or Python.

The imperative style consists of programming with statements, driving the flow of the program step by step with detailed instructions. This approach promotes mutation and requires managing state.

The separation between the two families presents some nuances. Some functional languages, like OCaml, incorporate imperative features. Conversely, functional features have been permeating the imperative family of languages, in particular with the introduction of lambda functions in Java or Python.

Python is not inherently a functional language, but it adopted some functional concepts early on. In January 1994, `map()`, `filter()`, `reduce()`, and the `lambda` operator were added to the language.

### First Example

Here are a few examples to give you an appetite for some Python code, functional style.

The identity function, a function that returns its argument, is expressed with a standard Python function definition using the keyword `def` as follows:

```python
>>> def identity(x):
...     return x
```

`identity()` takes an argument `x` and returns it upon invocation.

In contrast, if you use a Python lambda construction, you get the following:

```python
>>> lambda x: x
<function <lambda> at 0x7f30c6ce9bc0>
```

The REPL echoes a function object back, since a lambda is an expression that evaluates to a function. In the example above, the expression is composed of:

- The keyword: `lambda`
- A bound variable: `x`
- A body: `x`

Note: In the context of this article, a bound variable is an argument to a lambda function. In contrast, a free variable is not bound and may be referenced in the body of the expression. A free variable can be a constant or a variable defined in the enclosing scope of the function.

You can write a slightly more elaborated example, a function that adds `1` to an argument, as follows:

```python
>>> lambda x: x + 1
<function <lambda> at 0x7f30c6ce9c60>
```

You can apply the function above to an argument by surrounding the function and its argument with parentheses:

```python
>>> (lambda x: x + 1)(2)
3
```

Reduction is a lambda calculus strategy to compute the value of the expression. In the current example, it consists of replacing the bound variable `x` with the argument `2`:

```
(lambda x: x + 1)(2) = lambda 2: 2 + 1
                     = 2 + 1
                     = 3
```

Because a lambda function is an expression, it can be named. Therefore you could write the previous code as follows:

```python
>>> add_one = lambda x: x + 1
>>> add_one(2)
3
```

The above lambda function is equivalent to writing this:

```python
def add_one(x):
    return x + 1
```

These functions all take a single argument. You may have noticed that, in the definition of the lambdas, the arguments don't have parentheses around them. Multi-argument functions (functions that take more than one argument) are expressed in Python lambdas by listing arguments and separating them with a comma (`,`) but without surrounding them with parentheses:

```python
>>> full_name = lambda first, last: f"Full name: {first.title()} {last.title()}"
>>> full_name("guido", "van rossum")
'Full name: Guido Van Rossum'
```

The lambda function assigned to `full_name` takes two arguments and returns a string interpolating the two parameters `first` and `last`. As expected, the definition of the lambda lists the arguments with no parentheses, whereas calling the function is done exactly like a normal Python function, with parentheses surrounding the arguments.

## Anonymous Functions

The following terms may be used interchangeably depending on the programming language type and culture:

- Anonymous functions
- Lambda functions
- Lambda expressions
- Lambda abstractions
- Lambda form
- Function literals

For the rest of this article after this section, you'll mostly see the term lambda function.

Taken literally, an anonymous function is a function without a name. In Python, an anonymous function is created with the `lambda` keyword. More loosely, it may or not be assigned a name. Consider a two-argument anonymous function defined with `lambda` but not bound to a variable. The lambda is not given a name:

```python
>>> lambda x, y: x + y
<function <lambda> at 0x7f30c6ce9d00>
```

The function above defines a lambda expression that takes two arguments and returns their sum. Because nothing holds a reference to it, the only trace it leaves is the function object that the REPL displays.

Other than providing you with the feedback that Python is perfectly fine with this form, it doesn't lead to any practical use. You could invoke the function in the Python interpreter:

```python
>>> _(1, 2)
3
```

The example above is taking advantage of the interactive interpreter-only feature provided via the underscore (`_`). You could not write similar code in a Python module. Consider the `_` in the interpreter as a side effect that you took advantage of. In a Python module, you would assign a name to the lambda, or you would pass the lambda to a function.

Note: In the interactive interpreter, the single underscore (`_`) is bound to the last expression evaluated.

Another pattern used in other languages like JavaScript is to immediately execute a Python lambda function. This is known as an Immediately Invoked Function Expression (IIFE, pronounce "iffy"). Here's an example:

```python
>>> (lambda x, y: x + y)(2, 3)
5
```

The lambda function above is defined and then immediately called with two arguments (`2` and `3`). It returns the value `5`, which is the sum of the arguments.

Several examples in this tutorial use this format to highlight the anonymous aspect of a lambda function and avoid focusing on `lambda` in Python as a shorter way of defining a function.

Python does not encourage using immediately invoked lambda expressions. It simply results from a lambda expression being callable, unlike the body of a normal function.

Lambda functions are frequently used with higher-order functions, which take one or more functions as arguments or return one or more functions.

A lambda function can be a higher-order function by taking a function (normal or lambda) as an argument like in the following contrived example:

```python
>>> high_ord_func = lambda x, func: x + func(x)
>>> high_ord_func(2, lambda x: x * x)
6
>>> high_ord_func(2, lambda x: x + 3)
7
```

Python exposes higher-order functions as built-in functions or in the standard library. Examples include `map()`, `filter()`, `functools.reduce()`, as well as key functions like `sort()`, `sorted()`, `min()`, and `max()`. You'll use lambda functions together with Python higher-order functions in Appropriate Uses of Lambda Expressions.

## Python Lambda and Regular Functions

This quote from the Python Design and History FAQ seems to set the tone about the overall expectation regarding the usage of lambda functions in Python:

> Unlike lambda forms in other languages, where they add functionality, Python lambdas are only a shorthand notation if you're too lazy to define a function. (Source: docs.python.org)

Nevertheless, don't let this statement deter you from using Python's `lambda`. At first glance, you may accept that a lambda function is a function with some syntactic sugar shortening the code to define or invoke a function. The following sections highlight the commonalities and subtle differences between normal Python functions and lambda functions.

### Function Objects and Bytecode

At this point, you may wonder what fundamentally distinguishes a lambda function bound to a variable from a regular function with a single `return` line: under the surface, almost nothing. You can verify how Python sees a function built with a single return statement versus a function constructed as an expression (`lambda`).

The `dis` module exposes functions to analyze Python bytecode generated by the Python compiler:

```python
>>> import dis
>>> add = lambda x, y: x + y
>>> type(add)
<class 'function'>
>>> dis.dis(add)
  1           RESUME                   0
              LOAD_FAST_BORROW_LOAD_FAST_BORROW 1 (x, y)
              BINARY_OP                0 (+)
              RETURN_VALUE
>>> add
<function <lambda> at 0x7f30c6ce9ea0>
```

You can see that `dis()` exposes a readable version of the Python bytecode allowing the inspection of the low-level instructions that the Python interpreter will use while executing the program.

Now see it with a regular function object:

```python
>>> import dis
>>> def add(x, y): return x + y
...
>>> type(add)
<class 'function'>
>>> dis.dis(add)
  1           RESUME                   0
              LOAD_FAST_BORROW_LOAD_FAST_BORROW 1 (x, y)
              BINARY_OP                0 (+)
              RETURN_VALUE
>>> add
<function add at 0x7f30c6ce9f28>
```

The bytecode interpreted by Python is the same for both functions. But you may notice that the naming is different: the function name is `add` for a function defined with `def`, whereas the Python lambda function is seen as `lambda`.

### Traceback Output

You saw in the previous section that, in the context of the lambda function, Python did not provide the name of the function, but only `<lambda>`. This can be a limitation to consider when an exception occurs, and a traceback shows only `<lambda>`:

```python
>>> div_zero = lambda x: x / 0
>>> div_zero(2)
Traceback (most recent call last):
  File "<python-input-1>", line 1, in <module>
    div_zero(2)
    ~~~~~~~~^^^
  File "<python-input-0>", line 1, in <lambda>
    div_zero = lambda x: x / 0
                         ~~^~~
ZeroDivisionError: division by zero
```

The traceback of an exception raised while a lambda function is executed only identifies the function causing the exception as `<lambda>`.

Here's the same exception raised by a normal function:

```python
>>> def div_zero(x): return x / 0
...
>>> div_zero(2)
Traceback (most recent call last):
  File "<python-input-1>", line 1, in <module>
    div_zero(2)
    ~~~~~~~~^^^
  File "<python-input-0>", line 1, in div_zero
    def div_zero(x): return x / 0
                            ~~^~~
ZeroDivisionError: division by zero
```

The normal function causes a similar error but results in a more precise traceback because it gives the function name, `div_zero`.

### Syntax

As you saw in the previous sections, a lambda form presents syntactic distinctions from a normal function. In particular, a lambda function has the following characteristics:

- It can only contain expressions and can't include statements in its body.
- It is written as a single line of execution.
- It does not support type annotations.
- It can be immediately invoked (IIFE).

**No Statements**

A lambda function can't contain any statements. In a lambda function, statements like `return`, `pass`, `assert`, or `raise` will raise a `SyntaxError` exception. Here's an example of adding `assert` to the body of a lambda:

```python
>>> (lambda x: assert x == 2)(2)
  File "<python-input-0>", line 1
    (lambda x: assert x == 2)(2)
               ^^^^^^
SyntaxError: invalid syntax
```

This contrived example intended to `assert` that parameter `x` had a value of `2`. But, the interpreter identifies a `SyntaxError` while parsing the code that involves the statement `assert` in the body of the `lambda`.

**Single Expression**

In contrast to a normal function, a Python lambda function is a single expression. Although, in the body of a `lambda`, you can spread the expression over several lines using parentheses or a multiline string, it remains a single expression:

```python
>>> (lambda x:
... ("odd" if x % 2 else "even"))(3)
'odd'
```

The example above returns the string `'odd'` when the lambda argument is odd, and `'even'` when the argument is even. The body is a conditional expression, which is the expression form of an `if` statement. It spreads across two lines because it is contained in a set of parentheses, but it remains a single expression.

**Type Annotations**

If you use type hints in your code, then you have another good reason to prefer normal functions over lambda functions. In a lambda function, there is no equivalent for the following:

```python
def full_name(first: str, last: str) -> str:
    return f"{first.title()} {last.title()}"
```

Any type error with `full_name()` can be caught by static type checkers like mypy, Pyright, or Pyrefly, whereas a `SyntaxError` with the equivalent lambda function is raised at runtime:

```python
>>> lambda first: str, last: str: first.title() + " " + last.title() -> str
  File "<python-input-0>", line 1
    lambda first: str, last: str: first.title() + " " + last.title() -> str
    ^^^^^^^^^^^^^^^^^
SyntaxError: only single target (not tuple) can be annotated
```

Like trying to include a statement in a lambda, adding type annotation immediately results in a `SyntaxError` at runtime.

**IIFE**

You've already seen several examples of immediately invoked function execution:

```python
>>> (lambda x: x * x)(3)
9
```

Outside of the Python interpreter, this feature is probably not used in practice. It's a direct consequence of a lambda function being callable as it is defined. For example, this allows you to pass the definition of a Python lambda expression to a higher-order function like `map()`, `filter()`, or `functools.reduce()`, or to a key function.

### Arguments

Like a normal function object defined with `def`, Python lambda expressions support all the different ways of passing arguments. This includes:

- Positional arguments
- Named arguments (sometimes called keyword arguments)
- Variable list of arguments (often referred to as varargs)
- Variable list of keyword arguments
- Keyword-only arguments

The following examples illustrate options open to you in order to pass arguments to lambda expressions:

```python
>>> (lambda x, y, z: x + y + z)(1, 2, 3)
6
>>> (lambda x, y, z=3: x + y + z)(1, 2)
6
>>> (lambda x, y, z=3: x + y + z)(1, y=2)
6
>>> (lambda *args: sum(args))(1,2,3)
6
>>> (lambda **kwargs: sum(kwargs.values()))(one=1, two=2, three=3)
6
>>> (lambda x, *, y=0, z=0: x + y + z)(1, y=2, z=3)
6
```

The first three calls cover positional arguments: all three values passed by position, then a default value for `z`, then `y` passed by name. The fourth and fifth calls collect a variable number of arguments with `*args` and `**kwargs`, exactly as a regular function would.

In the last call, the bare asterisk (`*`) in the parameter list is not an argument. It marks `y` and `z` as keyword-only, so the caller has to spell out `y=2` and `z=3`.

### Decorators

In Python, a decorator is the implementation of a pattern that allows adding a behavior to a function or a class. It is usually expressed with the `@decorator` syntax prefixing a function. Here's a contrived example:

```python
def some_decorator(f):
    def wraps(*args):
        print(f"Calling function '{f.__name__}'")
        return f(*args)
    return wraps

@some_decorator
def decorated_function(x):
    print(f"With argument '{x}'")
```

In the example above, `some_decorator()` is a function that adds a behavior to `decorated_function()`, so that invoking `decorated_function("Python")` results in the following output:

```
Calling function 'decorated_function'
With argument 'Python'
```

`decorated_function()` only prints `With argument 'Python'`, but the decorator adds an extra behavior that also prints `Calling function 'decorated_function'`.

A decorator can be applied to a lambda. Although it's not possible to decorate a lambda with the `@decorator` syntax, a decorator is just a function, so you can pass the lambda function to it as an argument:

```python
# Defining a decorator
def trace(f):
    def wrap(*args, **kwargs):
        print(f"[TRACE] func: {f.__name__}, args: {args}, kwargs: {kwargs}")
        return f(*args, **kwargs)

    return wrap

# Applying decorator to a function
@trace
def add_two(x):
    return x + 2

# Calling the decorated function
add_two(3)

# Applying decorator to a lambda
print((trace(lambda x: x ** 2))(3))
```

`add_two()`, decorated with `@trace`, is invoked with argument `3`. By contrast, a lambda function is defined inline and passed to `trace()`, the decorator, and the decorated result is invoked right away. When you execute the code above you obtain the following:

```
[TRACE] func: add_two, args: (3,), kwargs: {}
[TRACE] func: <lambda>, args: (3,), kwargs: {}
9
```

See how, as you've already seen, the name of the lambda function appears as `<lambda>`, whereas `add_two` is clearly identified for the normal function.

Decorating the lambda function this way could be useful for debugging purposes, possibly to debug the behavior of a lambda function used in the context of a higher-order function or a key function. Here's an example with `map()`:

```python
list(map(trace(lambda x: x*2), range(3)))
```

The first argument of `map()` is a lambda that multiplies its argument by `2`. This lambda is decorated with `trace()`. When executed, the example above outputs the following:

```
[TRACE] func: <lambda>, args: (0,), kwargs: {}
[TRACE] func: <lambda>, args: (1,), kwargs: {}
[TRACE] func: <lambda>, args: (2,), kwargs: {}
[0, 2, 4]
```

The result `[0, 2, 4]` is a list obtained from multiplying each element of `range(3)`. For now, consider `range(3)` equivalent to the list `[0, 1, 2]`.

A lambda can also be a decorator, but it's not recommended. If you find yourself needing to do this, consult PEP 8, Programming Recommendations.

### Lambdas as Closures

A closure is a function where every free variable, everything except parameters, used in that function is bound to a specific value defined in the enclosing scope of that function. In effect, closures define the environment in which they run, and so can be called from anywhere.

The concepts of lambdas and closures are not necessarily related, although lambda functions can be closures in the same way that normal functions can also be closures. Some languages have special constructs for closure or lambda (for example, Groovy with an anonymous block of code as Closure object), or a lambda expression (for example, Java Lambda expression with a limited option for closure).

Here's a closure constructed with a normal Python function:

```python
def outer_func(x):
    y = 4
    def inner_func(z):
        print(f"x = {x}, y = {y}, z = {z}")
        return x + y + z
    return inner_func

for i in range(3):
    closure = outer_func(i)
    print(f"closure({i+5}) = {closure(i+5)}")
```

`outer_func()` returns `inner_func()`, a nested function that computes the sum of three arguments:

- `x` is passed as an argument to `outer_func()`.
- `y` is a variable local to `outer_func()`.
- `z` is an argument passed to `inner_func()`.

To test the behavior of `outer_func()` and `inner_func()`, `outer_func()` is invoked three times in a `for` loop that prints the following:

```
x = 0, y = 4, z = 5
closure(5) = 9
x = 1, y = 4, z = 6
closure(6) = 11
x = 2, y = 4, z = 7
closure(7) = 13
```

On line 9 of the code, `inner_func()` returned by the invocation of `outer_func()` is bound to the name `closure`. On line 5, `inner_func()` captures `x` and `y` because it has access to its embedding environment, such that upon invocation of the closure, it is able to operate on the two free variables `x` and `y`.

Similarly, a `lambda` can also be a closure. Here's the same example with a Python lambda function:

```python
def outer_func(x):
    y = 4
    return lambda z: x + y + z

for i in range(3):
    closure = outer_func(i)
    print(f"closure({i+5}) = {closure(i+5)}")
```

When you execute the code above, you obtain the following output:

```
closure(5) = 9
closure(6) = 11
closure(7) = 13
```

On line 6, `outer_func()` returns a lambda and assigns it to the variable `closure`. On line 3, the body of the lambda function references `x` and `y`. The variable `y` is available at definition time, whereas `x` is defined at runtime when `outer_func()` is invoked.

In this situation, both the normal function and the lambda behave similarly. In the next section, you'll see a situation where the behavior of a lambda can be deceptive due to its evaluation time (definition time vs runtime).

### Evaluation Time

In some situations involving loops, the behavior of a Python lambda function as a closure may be counterintuitive. It requires understanding when free variables are bound in the context of a lambda. The following examples demonstrate the difference between a function that receives the loop variable as an argument and a lambda that reads it from the enclosing scope.

Test the scenario first using a regular function:

```python
>>> def wrap(n):
...     def f():
...         print(n)
...     return f
...
>>> numbers = "one", "two", "three"
>>> funcs = []
>>> for n in numbers:
...     funcs.append(wrap(n))
...
>>> for f in funcs:
...     f()
...
one
two
three
```

Here, `n` is a parameter of `wrap()`. Each call to `wrap(n)` creates a new scope with its own `n`, and the inner function `f()` captures that `n`, which never changes afterwards. In effect, the value is fixed at definition time, when the function is added to the list.

Now, with the implementation of the same logic with a lambda function, observe the unexpected behavior:

```python
>>> numbers = "one", "two", "three"
>>> funcs = []
>>> for n in numbers:
...     funcs.append(lambda: print(n))
...
>>> for f in funcs:
...     f()
...
three
three
three
```

The unexpected result occurs because the free variable `n`, as implemented, is bound at the execution time of the lambda expression. The lambda function is a closure that captures `n`, a free variable bound at runtime. At runtime, while invoking the function `f`, the value of `n` is `three`.

The same thing happens with `def`: a function defined inside the same loop and referencing the loop variable `n` behaves exactly the same way as the lambda. The difference between the two examples is that `wrap()` receives `n` as an argument, whereas the lambda reads it from the enclosing scope.

To overcome this issue, you can assign the free variable at definition time as follows:

```python
>>> numbers = "one", "two", "three"
>>> funcs = []
>>> for n in numbers:
...     funcs.append(lambda n=n: print(n))
...
>>> for f in funcs:
...     f()
...
one
two
three
```

A Python lambda function behaves like a normal function in regard to arguments. Therefore, a lambda parameter can be initialized with a default value: the parameter `n` takes the outer `n` as a default value. The Python lambda function could have been written as `lambda x=n: print(x)` and have the same result.

The Python lambda function is invoked without any argument on line 7, and it uses the default value `n` set at definition time.

This default-argument idiom is widespread, but it has a side effect: the lambda now accepts an optional argument that nothing is supposed to pass. If that bothers you, then the factory approach from the first example, a function that takes `n` as a parameter and returns the lambda, achieves the same result without changing the signature.

### Testing Lambdas

Python lambdas can be tested similarly to regular functions. It's possible to use both `unittest` and `doctest`.

**unittest**

The `unittest` module handles Python lambda functions similarly to regular functions:

```python
import unittest

addtwo = lambda x: x + 2

class LambdaTest(unittest.TestCase):
    def test_add_two(self):
        self.assertEqual(addtwo(2), 4)

    def test_add_two_point_two(self):
        self.assertEqual(addtwo(2.2), 4.2)

    def test_add_three(self):
        # Should fail
        self.assertEqual(addtwo(3), 6)

if __name__ == "__main__":
    unittest.main(verbosity=2)
```

`LambdaTest` defines a test case with three test methods, each of them exercising a test scenario for `addtwo()` implemented as a lambda function. The execution of the Python file `lambda_unittest.py` that contains `LambdaTest` produces the following:

```
$ python lambda_unittest.py
test_add_three (__main__.LambdaTest.test_add_three) ... FAIL
test_add_two (__main__.LambdaTest.test_add_two) ... ok
test_add_two_point_two (__main__.LambdaTest.test_add_two_point_two) ... ok

======================================================================
FAIL: test_add_three (__main__.LambdaTest.test_add_three)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "lambda_unittest.py", line 14, in test_add_three
    self.assertEqual(addtwo(3), 6)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^
AssertionError: 5 != 6

----------------------------------------------------------------------
Ran 3 tests in 0.001s

FAILED (failures=1)
```

As expected, there are two successful test cases and one failure for `test_add_three`: the result is `5`, but the expected result was `6`. This failure is due to an intentional mistake in the test case. Changing the expected result from `6` to `5` will satisfy all the tests for `LambdaTest`.

**doctest**

The `doctest` module extracts interactive Python code from `docstring` to execute tests. Although the syntax of Python lambda functions does not support a typical `docstring`, it is possible to assign a string to the `__doc__` element of a named lambda:

```python
addtwo = lambda x: x + 2
addtwo.__doc__ = """Add 2 to a number.
    >>> addtwo(2)
    4
    >>> addtwo(2.2)
    4.2
    >>> addtwo(3) # Should fail
    6
    """

if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
```

The `doctest` in the doc comment of lambda `addtwo()` describes the same test cases as in the previous section.

When you execute the tests via `doctest.testmod()`, you get the following:

```
$ python lambda_doctest.py
Trying:
    addtwo(2)
Expecting:
    4
ok
Trying:
    addtwo(2.2)
Expecting:
    4.2
ok
Trying:
    addtwo(3) # Should fail
Expecting:
    6
**********************************************************************
File "lambda_doctest.py", line 14, in __main__.addtwo
Failed example:
    addtwo(3) # Should fail
Expected:
    6
Got:
    5
1 item had no tests:
    __main__
**********************************************************************
1 item had failures:
   1 of   3 in __main__.addtwo
3 tests in 2 items.
2 passed and 1 failed.
***Test Failed*** 1 failure.
```

The failed test results from the same failure explained in the execution of the unit tests in the previous section.

You can add a `docstring` to a Python lambda via an assignment to `__doc__` to document a lambda function. Although possible, the Python syntax better accommodates `docstring` for normal functions than lambda functions.

## Lambda Expression Abuses

Several examples in this article, if written in the context of professional Python code, would qualify as abuses.

If you find yourself trying to overcome something that a lambda expression does not support, this is probably a sign that a normal function would be better suited. The `docstring` for a lambda expression in the previous section is a good example. Attempting to overcome the fact that a Python lambda function does not support statements is another red flag.

The next sections illustrate a few examples of lambda usages that should be avoided. Those examples might be situations where, in the context of Python lambda, the code exhibits the following pattern:

- It doesn't follow the Python style guide (PEP 8)
- It's cumbersome and difficult to read.
- It's unnecessarily clever at the cost of difficult readability.

### Raising an Exception

Trying to raise an exception in a Python lambda should make you think twice. There are some clever ways to do so, but even something like the following is better to avoid:

```python
>>> def throw(ex): raise ex
>>> (lambda: throw(Exception("Something bad happened")))()
Traceback (most recent call last):
  File "<python-input-1>", line 1, in <module>
    (lambda: throw(Exception("Something bad happened")))()
  File "<python-input-1>", line 1, in <lambda>
    (lambda: throw(Exception("Something bad happened")))()
  File "<python-input-0>", line 1, in throw
    def throw(ex): raise ex
Exception: Something bad happened
```

Because a statement is not syntactically correct in a Python lambda body, the workaround in the example above consists of abstracting the statement call with a dedicated function `throw()`. Using this type of workaround should be avoided. If you encounter this type of code, you should consider refactoring the code to use a regular function.

### Cryptic Style

As in any programming languages, you will find Python code that can be difficult to read because of the style used. Lambda functions, due to their conciseness, can be conducive to writing code that is difficult to read.

The following lambda example contains several bad style choices:

```python
>>> (lambda _: list(map(lambda _: _ // 2, _)))([1,2,3,4,5,6,7,8,9,10])
[0, 1, 1, 2, 2, 3, 3, 4, 4, 5]
```

The underscore (`_`) refers to a variable that you don't need to refer to explicitly. But in this example, three `_` refer to different variables. An initial upgrade to this lambda code could be to name the variables:

```python
>>> (lambda some_list: list(map(lambda n: n // 2,
...                             some_list)))([1,2,3,4,5,6,7,8,9,10])
[0, 1, 1, 2, 2, 3, 3, 4, 4, 5]
```

Admittedly, it's still difficult to read. By still taking advantage of a `lambda`, a regular function would go a long way to render this code more readable, spreading the logic over a few lines and function calls:

```python
>>> def div_items(some_list):
...     div_by_two = lambda n: n // 2
...     return map(div_by_two, some_list)
...
>>> list(div_items([1,2,3,4,5,6,7,8,9,10]))
[0, 1, 1, 2, 2, 3, 3, 4, 4, 5]
```

This is still not optimal but shows you a possible path to make code, and Python lambda functions in particular, more readable. In Alternatives to Lambdas, you'll learn to replace `map()` and `lambda` with list comprehensions or generator expressions. This will drastically improve the readability of the code.

### Python Classes

You can but should not write class methods as Python lambda functions. The following example is perfectly legal Python code but exhibits unconventional Python code relying on `lambda`. For example, instead of implementing `__str__` as a regular function, it uses a `lambda`. Similarly, `brand` and `year` are properties also implemented with lambda functions, instead of regular functions or decorators:

```python
class Car:
    """Car with methods as lambda functions."""
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    brand = property(lambda self: getattr(self, "_brand"),
                     lambda self, value: setattr(self, "_brand", value))

    year = property(lambda self: getattr(self, "_year"),
                    lambda self, value: setattr(self, "_year", value))

    __str__ = lambda self: f"{self.brand} {self.year}"  # 1: error E731

    honk = lambda self: print("Honk!")     # 2: error E731
```

Running a tool like `flake8`, a style guide enforcement tool, on a file `car.py` that contains this class will display the following errors for `__str__` and `honk`:

```
$ flake8 car.py
car.py:13:5: E731 do not assign a lambda expression, use a def
car.py:15:5: E731 do not assign a lambda expression, use a def
```

Although `flake8` doesn't point out an issue for the usage of the Python lambda functions in the properties, they are difficult to read and prone to error because of the usage of multiple strings like `"_brand"` and `"_year"`.

Proper implementation of `__str__` would be expected to be as follows:

```python
def __str__(self):
    return f"{self.brand} {self.year}"
```

`brand` would be written as follows:

```python
@property
def brand(self):
    return self._brand

@brand.setter
def brand(self, value):
    self._brand = value
```

As a general rule, in the context of code written in Python, prefer regular functions over lambda expressions. Nonetheless, there are cases that benefit from lambda syntax, as you will see in the next section.

## Appropriate Uses of Lambda Expressions

Lambdas in Python tend to be the subject of controversies. Some of the arguments against lambdas in Python are:

- Issues with readability
- The imposition of a functional way of thinking
- Heavy syntax with the `lambda` keyword

Despite the heated debates questioning the mere existence of this feature in Python, lambda functions have properties that sometimes provide value to the Python language and to developers.

The following examples illustrate scenarios where the use of lambda functions is not only suitable but encouraged in Python code.

### Classic Functional Constructs

Lambda functions are regularly used with the built-in functions `map()` and `filter()`, as well as `functools.reduce()`, but also as key functions in `sort()`, `sorted()`, `min()`, and `max()`:

```python
>>> list(map(lambda x: x.upper(), ["cat", "dog", "cow"]))
['CAT', 'DOG', 'COW']
>>> list(filter(lambda x: "o" in x, ["cat", "dog", "cow"]))
['dog', 'cow']
>>> from functools import reduce
>>> reduce(lambda acc, x: f"{acc} | {x}", ["cat", "dog", "cow"])
'cat | dog | cow'
```

You may have to read code resembling the examples above, albeit with more relevant data. For that reason, it's important to recognize those constructs. Nevertheless, those constructs have equivalent alternatives that are considered more Pythonic. In Alternatives to Lambdas, you'll learn how to convert higher-order functions and their accompanying lambdas into other more idiomatic forms.

### Key Functions

Key functions in Python are higher-order functions that take a parameter `key` as a named argument. `key` receives a function that can be a `lambda`. This function directly influences the algorithm driven by the key function itself. Here are some key functions:

- `sort()`: list method
- `sorted()`, `min()`, `max()`: built-in functions
- `nlargest()` and `nsmallest()`: in the Heap queue algorithm module `heapq`

Imagine that you want to sort a list of IDs represented as strings. Each ID is the concatenation of the string `id` and a number. Sorting this list with the built-in function `sorted()`, by default, uses a lexicographic order as the elements in the list are strings.

To influence the sorting execution, you can assign a lambda to the named argument `key`, such that the sorting will use the number associated with the ID:

```python
>>> ids = ["id1", "id2", "id30", "id3", "id22", "id100"]
>>> print(sorted(ids)) # Lexicographic sort
['id1', 'id100', 'id2', 'id22', 'id3', 'id30']
>>> sorted_ids = sorted(ids, key=lambda x: int(x[2:])) # Integer sort
>>> print(sorted_ids)
['id1', 'id2', 'id3', 'id22', 'id30', 'id100']
```

### UI Frameworks

UI frameworks like Tkinter, wxPython, or .NET Windows Forms with IronPython take advantage of lambda functions for mapping actions in response to UI events.

The naive Tkinter program below demonstrates the usage of a `lambda` assigned to the command of the Reverse button:

```python
import tkinter as tk
import sys

window = tk.Tk()
window.grid_columnconfigure(0, weight=1)
window.title("Lambda")
window.geometry("300x100")
label = tk.Label(window, text="Lambda Calculus")
label.grid(column=0, row=0)
button = tk.Button(
    window,
    text="Reverse",
    command=lambda: label.configure(text=label.cget("text")[::-1]),
)
button.grid(column=0, row=1)
window.mainloop()
```

Clicking the button Reverse fires an event that triggers the lambda function, changing the label from Lambda Calculus to suluclaC adbmaL:

Both wxPython and IronPython on the .NET platform share a similar approach for handling events. Note that `lambda` is one way to handle firing events, but a function may be used for the same purpose. It ends up being self-contained and less verbose to use a `lambda` when the amount of code needed is very short.

### Python Interpreter

When you're playing with Python code in the interactive interpreter, or REPL, lambda functions are often a blessing. It's easy to craft a quick one-liner function to explore some snippets of code that will never see the light of day outside of the interpreter. The lambdas written in the interpreter, for the sake of speedy discovery, are like scrap paper that you can throw away after use.

### Timing Code With timeit

In the same spirit as the experimentation in the Python interpreter, the module `timeit` provides functions to time small code fragments. `timeit.timeit()` in particular can be called directly, passing some Python code in a string. Here's an example:

```python
>>> from timeit import timeit
>>> timeit("factorial(999)", "from math import factorial", number=10)
0.0013087529951008037
```

When the statement is passed as a string, `timeit()` needs the full context. In the example above, this is provided by the second argument that sets up the environment needed by the main function to be timed. Not doing so would raise a `NameError` exception.

Another approach is to use a `lambda`:

```python
>>> from math import factorial
>>> timeit(lambda: factorial(999), number=10)
0.0012704220062005334
```

This solution is cleaner, more readable, and quicker to type in the interpreter. Although the execution time was slightly less for the `lambda` version, executing the functions again may show a slight advantage for the `string` version. The execution time of the `setup` is excluded from the overall execution time and shouldn't have any impact on the result.

### Monkey Patching

For testing, it's sometimes necessary to rely on repeatable results, even if during the normal execution of a given software, the corresponding results are expected to differ, or even be totally random.

Let's say you want to test a function that, at runtime, handles random values. But, during the testing execution, you need to assert against predictable values in a repeatable manner. The following example shows how, with a `lambda` function, monkey patching can help you:

```python
from contextlib import contextmanager
import secrets

def gen_token():
    """Generate a random token."""
    return f"TOKEN_{secrets.token_hex(8)}"

@contextmanager
def mock_token():
    """Context manager to monkey patch the secrets.token_hex
    function during testing.
    """
    default_token_hex = secrets.token_hex
    secrets.token_hex = lambda _: "feedfacecafebeef"
    yield
    secrets.token_hex = default_token_hex

def test_gen_token():
    """Test the random token."""
    with mock_token():
        assert gen_token() == f"TOKEN_{'feedfacecafebeef'}"

test_gen_token()
```

A context manager helps with insulating the operation of monkey patching a function from the standard library (`secrets`, in this example). The lambda function assigned to `secrets.token_hex()` substitutes the default behavior by returning a static value.

This allows testing any function depending on `token_hex()` in a predictable fashion. Prior to exiting from the context manager, the default behavior of `token_hex()` is reestablished to eliminate any unexpected side effects that would affect other areas of the testing that may depend on the default behavior of `token_hex()`.

Unit test frameworks like `unittest` and `pytest` take this concept to a higher level of sophistication.

With `pytest`, still using a `lambda` function, the same example becomes more elegant and concise:

```python
import secrets

def gen_token():
    return f"TOKEN_{secrets.token_hex(8)}"

def test_gen_token(monkeypatch):
    monkeypatch.setattr("secrets.token_hex", lambda _: "feedfacecafebeef")
    assert gen_token() == f"TOKEN_{'feedfacecafebeef'}"
```

With the pytest `monkeypatch` fixture, `secrets.token_hex()` is overwritten with a lambda that will return a deterministic value, `feedfacecafebeef`, allowing to validate the test. The pytest `monkeypatch` fixture allows you to control the scope of the override. In the example above, invoking `secrets.token_hex()` in subsequent tests, without using monkey patching, would execute the normal implementation of this function.

Executing the `pytest` test gives the following result:

```
$ pytest test_token.py -v
============================= test session starts ==============================
platform linux -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 --
...
test_token.py::test_gen_token PASSED                                     [100%]

============================== 1 passed in 0.02s ===============================
```

The test passes, which validates that `gen_token()` was exercised and that the results were the expected ones in the context of the test.

## Alternatives to Lambdas

While there are great reasons to use `lambda`, there are instances where its use is frowned upon. So what are the alternatives?

Higher-order functions like `map()`, `filter()`, and `functools.reduce()` can be converted to more elegant forms with slight twists of creativity, in particular with list comprehensions or generator expressions.

### Map

The built-in function `map()` takes a function as a first argument and applies it to each of the elements of its second argument, an iterable. Examples of iterables are strings, lists, and tuples.

`map()` returns an iterator corresponding to the transformed collection. As an example, if you wanted to transform a list of strings to a new list with each string capitalized, you could use `map()`, as follows:

```python
>>> list(map(lambda x: x.capitalize(), ["cat", "dog", "cow"]))
['Cat', 'Dog', 'Cow']
```

You need to invoke `list()` to convert the iterator returned by `map()` into an expanded list that can be displayed in the Python shell interpreter.

Using a list comprehension eliminates the need for defining and invoking the lambda function:

```python
>>> [x.capitalize() for x in ["cat", "dog", "cow"]]
['Cat', 'Dog', 'Cow']
```

The comprehension produces the same list as the `map()` version, but the transformation, `x.capitalize()`, now reads left to right without a `lambda` or a `list()` call around it.

### Filter

The built-in function `filter()`, another classic functional construct, can be converted into a list comprehension. It takes a predicate as a first argument and an iterable as a second argument. It builds an iterator containing all the elements of the initial collection that satisfies the predicate function. Here's an example that filters all the even numbers in a given list of integers:

```python
>>> even = lambda x: x%2 == 0
>>> list(filter(even, range(11)))
[0, 2, 4, 6, 8, 10]
```

Note that `filter()` returns an iterator, hence the need to invoke the built-in type `list` that constructs a list given an iterator.

The implementation leveraging the list comprehension construct gives the following:

```python
>>> [x for x in range(11) if x%2 == 0]
[0, 2, 4, 6, 8, 10]
```

The predicate moves into the `if` clause of the comprehension, so you no longer need to define `even()` or wrap the result in `list()`.

### Reduce

Since Python 3, `reduce()` has gone from a built-in function to a `functools` module function. As `map()` and `filter()`, its first two arguments are respectively a function and an iterable. It may also take an initializer as a third argument that is used as the initial value of the resulting accumulator. For each element of the iterable, `reduce()` applies the function and accumulates the result that is returned when the iterable is exhausted.

To apply `reduce()` to a list of pairs and calculate the sum of the first item of each pair, you could write this:

```python
>>> import functools
>>> pairs = [(1, "a"), (2, "b"), (3, "c")]
>>> functools.reduce(lambda acc, pair: acc + pair[0], pairs, 0)
6
```

A more idiomatic approach using a generator expression, as an argument to `sum()` in the example, is the following:

```python
>>> pairs = [(1, "a"), (2, "b"), (3, "c")]
>>> sum(x[0] for x in pairs)
6
```

A slightly different and possibly cleaner solution removes the need to explicitly access the first element of the pair and instead use unpacking:

```python
>>> pairs = [(1, "a"), (2, "b"), (3, "c")]
>>> sum(x for x, _ in pairs)
6
```

The use of underscore (`_`) is a Python convention indicating that you can ignore the second value of the pair.

`sum()` takes a unique argument, so the generator expression does not need to be in parentheses.

## Are Lambdas Pythonic or Not?

PEP 8, which is the style guide for Python code, reads:

> Always use a def statement instead of an assignment statement that binds a lambda expression directly to an identifier. (Source: peps.python.org)

This strongly discourages using lambda bound to an identifier, mainly where functions should be used and have more benefits. PEP 8 does not mention other usages of `lambda`. As you have seen in the previous sections, lambda functions may certainly have good uses, although they are limited.

A possible way to answer the question is that lambda functions are perfectly Pythonic if there is nothing more Pythonic available. I'm staying away from defining what "Pythonic" means, leaving you with the definition that best suits your mindset, as well as your personal or your team's coding style.

## Conclusion

You now know how to use Python `lambda` functions and can:

- Write Python lambdas and use anonymous functions
- Choose wisely between lambdas or normal Python functions
- Avoid excessive use of lambdas
- Use lambdas with higher-order functions or Python key functions

If you have a penchant for mathematics, you may have some fun exploring the fascinating world of lambda calculus.

Python lambdas are like salt. A pinch in your spam, ham, and eggs will enhance the flavors, but too much will spoil the dish.

Note: The Python programming language, named after Monty Python, prefers to use `spam`, `ham`, and `eggs` as metasyntactic variables, instead of the traditional `foo`, `bar`, and `baz`.

## Frequently Asked Questions

**What is a lambda function in Python?**

A lambda function is a small anonymous function that you write as a single expression with the `lambda` keyword. It takes any number of arguments, returns the value of its expression, and compiles to the same kind of function object as a function defined with `def`.

**When should you use a lambda instead of a regular function?**

A lambda fits when you need a short, throwaway function right where you use it, such as the `key` argument of `sorted()`, a callback for a Tkinter button, or a quick experiment in the REPL. As soon as the logic needs more than one expression, a name, a docstring, or type hints, a regular function is the better choice.

**Why does PEP 8 discourage assigning a lambda to a variable?**

Binding a lambda to a name with an assignment gives you a function that is still called `<lambda>` in tracebacks and that can't carry a docstring or annotations, while a `def` statement provides all of that for the same amount of code. PEP 8 therefore recommends `def` whenever a function gets a name.

**Can a Python lambda contain multiple statements or lines?**

No, a lambda body must be a single expression, so statements like `return`, `assert`, or `raise` cause a `SyntaxError`. You can spread that one expression across several lines inside parentheses, and you can use a conditional expression, but anything that needs a statement belongs in a regular function.

**Why do lambdas created in a loop all return the same value?**

A lambda that references the loop variable looks that variable up when it's called, not when it's defined, so after the loop ends every lambda sees the final value. Capturing the current value with a default argument, as in `lambda n=n: print(n)`, or creating the lambda in a helper function that takes the value as a parameter, binds it at definition time instead.

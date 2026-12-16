# Functional Programming in Python: When and How to Use It

> Source: https://realpython.com/python-functional-programming/
> Collected: 2026-12-16
> Published: 2026-10-11 (page shows "Updated Oct 11, 2026"; original publication date not shown)

By John Sturtz. Reading time estimate 34m. Intermediate.

Functional programming is a programming paradigm in which the primary method of computation is the evaluation of functions. But how does Python support functional programming?

In this tutorial, you'll learn:

- What the functional programming paradigm entails
- What it means to say that functions are first-class citizens in Python
- How to define anonymous functions with the lambda keyword
- How to implement functional code using map(), filter(), and reduce()

Functional programming typically plays a minor role in Python code, but it's still good to be familiar with it. You'll probably encounter it from time to time when reading code written by others. And you may even find situations where it's advantageous to use Python's functional programming capabilities in your own code.

## What Is Functional Programming?

A pure function is a function whose output value follows solely from its input values without any observable side effects. In functional programming, a program consists primarily of the evaluation of pure functions. Computation proceeds by nested or composed function calls without changes to state or mutable data.

The functional paradigm is popular because it offers several advantages over other programming paradigms. Functional code is:

- High level: You describe the result you want rather than explicitly specifying the steps required to get there. Single statements tend to be concise but pack a lot of punch.
- Transparent: The behavior of a pure function can be described by its inputs and outputs, without intermediary values. This eliminates the possibility of side effects and facilitates debugging.
- Parallelizable: Routines that don't cause side effects can more easily run in parallel with one another.

Many programming languages support some degree of functional programming. In some languages, virtually all code follows the functional paradigm. Haskell is one such example. Python, by contrast, does support functional programming but contains features of other programming models as well.

While it's true that an in-depth description of functional programming is somewhat complex, the goal here isn't to present a rigorous definition but to show you what you can do by way of functional programming in Python.

## How Well Does Python Support Functional Programming?

To support functional programming, it's beneficial if a function in a given programming language can do these two things:

1. Take another function as an argument
2. Return another function to its caller

Python plays nicely in both respects. Everything in Python is an object, and all objects in Python have more or less equal stature. Functions are no exception.

In Python, functions are first-class citizens. This means that functions have the same characteristics as values like strings and numbers. Anything you would expect to be able to do with a string or number, you can also do with a function.

For example, you can assign a function to a variable. You can then use that variable the same way you would use the function itself:

```python
>>> def func():
...     print("I am function func()!")
...
>>> func()
I am function func()!
>>> another_name = func
>>> another_name()
I am function func()!
```

The assignment `another_name = func` creates a new reference to `func()` named `another_name`. You can then call the function by either of the two names, `func` or `another_name`.

You can display a function to the console with `print()`, include it as an element in a composite data object like a list, or even use it as a dictionary key:

```python
>>> def func():
...     print("I am function func()!")
...
>>> print("cat", func, 42)
cat <function func at 0x7f81b4d29bf8> 42
>>> objects = ["cat", func, 42]
>>> objects[1]
<function func at 0x7f81b4d29bf8>
>>> objects[1]()
I am function func()!
>>> d = {"cat": 1, func: 2, 42: 3}
>>> d[func]
2
```

In this example, `func()` appears in all the same contexts as the values `"cat"` and `42`, and the interpreter handles it just fine.

Note: What you can or can't do with an object in Python depends to some extent on context. Some operations work for certain object types but not for others. For example, you can add two integer objects or concatenate two string objects with the plus operator (`+`), but the plus operator isn't defined for function objects.

For present purposes, what matters is that functions in Python satisfy the two criteria beneficial for functional programming listed above. You can pass a function to another function as an argument:

```python
>>> def inner():
...     print("I am function inner()!")
...
>>> def outer(function):
...     function()
...
>>> outer(inner)
I am function inner()!
```

Here's what's happening in the above example:

- The call passes `inner()` as an argument to `outer()`.
- Within `outer()`, Python binds `inner()` to the function parameter `function`.
- `outer()` can then call `inner()` directly with `function`.

This makes `outer()` a higher-order function—a function that takes another function as an argument or returns one. Keep in mind that you're passing the function object as an argument. If you would call the function object using parentheses, then you wouldn't pass the function object but instead its return value.

Note: Python provides a shortcut notation called a decorator to facilitate wrapping one function inside another.

When you pass a function to another function, the passed-in function is sometimes referred to as a callback because a call back to the inner function can modify the outer function's behavior.

A good example of this is the Python function `sorted()`. Ordinarily, if you pass a list of string values to `sorted()`, then it sorts them in lexical order:

```python
>>> animals = ["ferret", "vole", "dog", "gecko"]
>>> sorted(animals)
['dog', 'ferret', 'gecko', 'vole']
```

However, `sorted()` takes an optional `key` argument that specifies a callback function that can serve as the sorting key. So, for example, you can sort by string length instead:

```python
>>> animals = ["ferret", "vole", "dog", "gecko"]
>>> sorted(animals, key=len)
['dog', 'vole', 'gecko', 'ferret']
```

`sorted()` can also take an optional argument that specifies sorting in reverse order. But you could manage the same thing by defining your own callback function that reverses the sense of `len()`:

```python
>>> animals = ["ferret", "vole", "dog", "gecko"]
>>> sorted(animals, key=len, reverse=True)
['ferret', 'gecko', 'vole', 'dog']
>>> def reverse_len(s):
...     return -len(s)
...
>>> sorted(animals, key=reverse_len)
['ferret', 'gecko', 'vole', 'dog']
```

Just as you can pass a function to another function as an argument, a function can also specify another function as its return value:

```python
>>> def outer():
...     def inner():
...         print("I am function inner()!")
...     # Function outer() returns function inner()
...     return inner
...
>>> function = outer()
>>> function
<function outer.<locals>.inner at 0x7f18bc85faf0>
>>> function()
I am function inner()!
>>> outer()()
I am function inner()!
```

Here's what's going on in this example:

- Lines 2 to 3: `outer()` defines the local function `inner()`.
- Line 5: `outer()` passes `inner()` back as its return value.
- Line 8: You assign the return value from `outer()` to the variable `function`.

Following this, you can call `inner()` indirectly through `function`. You can also call it indirectly using the return value from `outer()` without intermediate assignment, as on line `outer()()`.

As you can see, Python has the pieces in place to support functional programming nicely. But before you jump into functional code, there's one more concept that will be helpful for you to explore: the `lambda` expression.

## Defining an Anonymous Function With lambda

Functional programming is all about calling functions and passing them around, so it naturally involves defining a lot of functions. You can always define a function in the usual way using the `def` keyword.

Sometimes, it's convenient to be able to define an anonymous function on the fly without having to give it a name. In Python, you can do this with a `lambda` expression.

Note: The term lambda comes from lambda calculus, a formal system of mathematical logic for expressing computation based on function abstraction and application.

The syntax of a `lambda` expression is as follows:

```
lambda <parameter_list>: <expression>
```

The following table summarizes the parts of a `lambda` expression:

| Component | Meaning |
| --- | --- |
| `lambda` | The keyword that introduces a `lambda` expression |
| `<parameter_list>` | An optional comma-separated list of parameter names |
| `:` | Punctuation that separates `<parameter_list>` from `<expression>` |
| `<expression>` | An expression usually involving the names in `<parameter_list>`, which represents the lambda function's return value |

The value of a `lambda` expression is a callable function, just like a function defined with the `def` keyword. It takes arguments, as specified by `<parameter_list>`, and returns a value, as indicated by `<expression>`.

Here's a quick first example:

```python
>>> lambda s: s[::-1]
<function <lambda> at 0x7fef8b452e18>
>>> callable(lambda s: s[::-1])
True
```

The statement on line 1 is just the `lambda` expression by itself. On line 2, the Python REPL displays the value of the expression, which is a function.

Note: The term lambda expression refers to the syntax used to define a lambda function. The term lambda function refers to the actual anonymous function object created by a lambda expression.

The built-in Python function `callable()` returns `True` if the argument passed to it appears to be callable and `False` otherwise. Lines 4 and 5 show that the value returned by the `lambda` expression is in fact callable, as a function should be.

In this case, the parameter list consists of the single parameter `s`. The subsequent expression `s[::-1]` is slicing syntax that returns the characters in `s` in reverse order. So this `lambda` expression defines a temporary, nameless function that takes a string argument and returns the argument string with the characters reversed.

The object created by a `lambda` expression is a first-class citizen, just like a standard function or any other object in Python. You can assign it to a variable and then call the function using that name:

```python
>>> reverse = lambda s: s[::-1]
>>> reverse("I am a string")
'gnirts a ma I'
```

This is functionally equivalent to defining `reverse()` with the `def` keyword:

```python
>>> def reverse(s):
...     return s[::-1]
...
>>> reverse("I am a string")
'gnirts a ma I'
>>> reverse = lambda s: s[::-1]
>>> reverse("I am a string")
'gnirts a ma I'
```

The calls on lines 4 and 8 behave in the exact same way.

Note: In general, you shouldn't give names to lambda functions. If you need a named function that you can refer to elsewhere, then you should define it with `def`.

However, it's not necessary to assign a variable to a `lambda` expression before calling it. You can also call the function defined by a `lambda` expression directly:

```python
>>> (lambda s: s[::-1])("I am a string")
'gnirts a ma I'
```

You wrapped the lambda expression into parentheses to clarify where it ends, then appended another set of parentheses and passed `"I am a string"` as an argument to your anonymous function. Python assigned the string argument to the parameter `s`, then your lambda function reversed the string and returned the result.

Here's another example that builds on the same concept but is more complex because it uses multiple arguments in the lambda expression:

```python
>>> (lambda x1, x2, x3: (x1 + x2 + x3) / 3)(9, 6, 6)
7.0
>>> (lambda x1, x2, x3: (x1 + x2 + x3) / 3)(1.4, 1.1, 0.5)
1.0
```

In this case, the parameters are `x1`, `x2`, and `x3`, and the expression is `(x1 + x2 + x3) / 3`. This is an anonymous `lambda` function to calculate the average of three numbers.

Note: Readability counts! As you can see, it's possible to build complex lambda expressions. However, it gets challenging to keep track of what they do. In the above example, you should instead define a function and give it a descriptive name, such as `average_of_three_numbers()`.

The true advantage of using lambda expressions shows when you use them for short and straightforward logic. Recall when you defined `reverse_len()` above to serve as a callback function to `sorted()`:

```python
>>> animals = ["ferret", "vole", "dog", "gecko"]
>>> def reverse_len(s):
...     return -len(s)
...
>>> sorted(animals, key=reverse_len)
['ferret', 'gecko', 'vole', 'dog']
```

Instead of defining `reverse_len`, you could write a short and straightforward `lambda` expression:

```python
>>> animals = ["ferret", "vole", "dog", "gecko"]
>>> sorted(animals, key=lambda s: -len(s))
['ferret', 'gecko', 'vole', 'dog']
```

A `lambda` expression will typically have a parameter list, but it's not required. You can define a `lambda` function without parameters. The return value is then not dependent on any input parameters:

```python
>>> forty_two_producer = lambda: 42
>>> forty_two_producer()
42
```

Note that you can only define fairly rudimentary functions with `lambda`. The return value from a `lambda` expression can only be one single expression. A `lambda` expression can't contain statements like assignment or `return`, nor can it contain control structures such as `for`, `while`, `if`, `else`, or `def`.

Note: While lambda expressions can't contain any conditional statements, they can contain conditional expressions:

```python
>>> (lambda x: "even" if x % 2 == 0 else "odd")(2)
'even'
>>> (lambda x: "even" if x % 2 == 0 else "odd")(3)
'odd'
```

Using conditional expressions allows you to build more complex logic into your lambda expressions, but in most cases, it'll be better to define a named function instead.

When defining a Python function with `def`, you can effectively return multiple values. If a `return` statement in a function contains several comma-separated values, then Python packs them and returns them as a tuple:

```python
>>> def power_tuple(x):
...     return x, x ** 2, x ** 3
...
>>> power_tuple(3)
(3, 9, 27)
>>> type(power_tuple(3))
<class 'tuple'>
```

This implicit tuple packing doesn't work with an anonymous `lambda` function:

```python
>>> (lambda x: x, x ** 2, x ** 3)(3)
<stdin>:1: SyntaxWarning: 'tuple' object is not callable;
perhaps you missed a comma?
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'x' is not defined
```

But you can explicitly return a tuple from a `lambda` function. You just have to denote the tuple with parentheses. You can also return a list or a dictionary from a `lambda` function:

```python
>>> (lambda x: (x, x ** 2, x ** 3))(3)
(3, 9, 27)
>>> (lambda x: [x, x ** 2, x ** 3])(3)
[3, 9, 27]
>>> (lambda x: {1: x, 2: x ** 2, 3: x ** 3})(3)
{1: 3, 2: 9, 3: 27}
```

A `lambda` expression has its own local namespace, so the parameter names don't conflict with identical names in the global namespace. A `lambda` expression can access variables in the global namespace, but it can't modify them.

There's one final oddity to be aware of. If you find a need to include a `lambda` expression in a formatted string literal, or f-string, then you'll need to enclose it in explicit parentheses:

```python
>>> print(f"- {lambda s: s[::-1]} -")
  File "<stdin>", line 1
    print(f"- {lambda s: s[::-1]} -")
               ^^^^^^^^^
SyntaxError: f-string: lambda expressions are not allowed
without parentheses
>>> print(f"- {(lambda s: s[::-1])} -")
- <function <lambda> at 0x7f97b775fa60> -
>>> print(f"- {(lambda s: s[::-1])('I am a string')} -")
- gnirts a ma I -
```

Now you know how to define an anonymous function with `lambda`. Next, it's time to delve into functional programming in Python. You'll see how `lambda` functions are particularly convenient when writing functional code.

Python offers two built-in functions, `map()` and `filter()`, that fit the functional programming paradigm. A third function, `reduce()`, is no longer part of the core language but is still available in a module called `functools`. Each of these three functions takes another function as one of its arguments.

## Applying a Function to an Iterable With map()

The first function on the docket is `map()`, which is a Python built-in function. With `map()`, you can apply a function to each element in an iterable in turn. The `map()` function will return an iterator that yields the results. This can allow for some very concise code because a `map()` statement can often take the place of an explicit loop.

### Calling map() With a Single Iterable

You can call `map()` with one iterable or with many iterables. You'll start by looking at the syntax for calling `map()` on a single iterable:

```
map(<f>, <iterable>)
```

`map(<f>, <iterable>)` returns an iterator that yields the results of applying function `<f>` to each element of `<iterable>`.

Here's an example. Suppose you've defined `reverse()`, which is a function that takes a string argument and returns its reverse using your old friend the `[::-1]` string slicing mechanism:

```python
>>> def reverse(s):
...     return s[::-1]
...
>>> reverse("I am a string")
'gnirts a ma I'
```

If you have a list of strings, then you can use `map()` to apply `reverse()` to each element of the list:

```python
>>> animals = ["cat", "dog", "hedgehog", "gecko"]
>>> map(reverse, animals)
<map object at 0x7fd3558cbef0>
```

But remember, `map()` doesn't return a list. It returns a map object, which is an iterator. To obtain the values from the iterator, you need to either iterate over it or use `list()`:

```python
>>> iterator = map(reverse, animals)
>>> for animal in iterator:
...     print(animal)
...
tac
god
gohegdeh
okceg
>>> iterator = map(reverse, animals)
>>> list(iterator)
['tac', 'god', 'gohegdeh', 'okceg']
```

Iterating over `iterator` yields the items from the original list, `animals`, with each string reversed by `reverse()`. In the second example, you collect all items that the iterator yields into a new list using `list()`.

In this example, `reverse()` is a fairly short function and one you might not need outside of this use with `map()`. Rather than cluttering up the code with a throwaway function, you could use an anonymous `lambda` function instead:

```python
>>> animals = ["cat", "dog", "hedgehog", "gecko"]
>>> iterator = map(lambda s: s[::-1], animals)
>>> list(iterator)
['tac', 'god', 'gohegdeh', 'okceg']
>>> # Combining it all into one line:
>>> list(map(lambda s: s[::-1], ["cat", "dog", "hedgehog", "gecko"]))
['tac', 'god', 'gohegdeh', 'okceg']
```

If the iterable contains items that aren't suitable for the specified function, then Python raises an exception:

```python
>>> list(map(lambda s: s[::-1], ["cat", "dog", 3.14159, "gecko"]))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    list(map(lambda s: s[::-1], ["cat", "dog", 3.14159, "gecko"]))
  File "<stdin>", line 1, in <lambda>
    list(map(lambda s: s[::-1], ["cat", "dog", 3.14159, "gecko"]))
                       ~^^^^^^
TypeError: 'float' object is not subscriptable
```

In this case, the `lambda` function expects a string argument, which it tries to slice. The third element in the list, `3.14159`, is a `float` object. Because it isn't sliceable, a `TypeError` occurs.

Here's a somewhat more real-world example. One of Python's built-in string methods, `str.join()`, concatenates strings from an iterable, separated by the string that you call it on:

```python
>>> "+".join(["cat", "dog", "hedgehog", "gecko"])
'cat+dog+hedgehog+gecko'
```

This works fine if the objects in the list are strings. If they aren't, then `str.join()` raises a `TypeError` exception:

```python
>>> "+".join([1, 2, 3, 4, 5])
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    "+".join([1, 2, 3, 4, 5])
    ~~~~~~~~^^^^^^^^^^^^^^^^^
TypeError: sequence item 0: expected str instance, int found
```

One way to remedy this is with a loop. Using a `for` loop, you can create a new list that contains string representations of the numbers in the original list. Then you can pass the new list to `.join()`:

```python
>>> number_strings = []
>>> for number in [1, 2, 3, 4, 5]:
...     number_strings.append(str(number))
...
>>> number_strings
['1', '2', '3', '4', '5']
>>> "+".join(number_strings)
'1+2+3+4+5'
```

However, because `map()` applies a function to each object of a list in turn, it can often eliminate the need for an explicit loop. In this case, you can use `map()` to apply `str()` to the elements in the list before joining them:

```python
>>> "+".join(map(str, [1, 2, 3, 4, 5]))
'1+2+3+4+5'
```

The call to `map(str, [1, 2, 3, 4, 5])` returns an iterator. This iterator, when consumed, yields the string representations of each element in the list `[1, 2, 3, 4, 5]`, resulting in `["1", "2", "3", "4", "5"]`.

The `"+".join()` method then takes this iterator and concatenates its elements with a `"+"` delimiter, producing the string `"1+2+3+4+5"`. It works and allows for less code without the need to write an explicit loop.

However, although `map()` accomplishes the desired effect in the example above, it would be more Pythonic to use a list comprehension instead of an explicit loop in a case like this.

### Calling map() With Multiple Iterables

There's another way that you can use `map()` when you're passing more than one iterable after the function argument:

```
map(<f>, <iterable₁>, <iterable₂>, ..., <iterableₙ>)
```

In this example, `map(<f>, <iterable1>, <iterable2>, ..., <iterablen>)` applies `<f>` to the elements in each `<iterablei>` in parallel and returns an iterator that yields the results.

The number of `<iterablei>` arguments specified to `map()` must match the number of arguments that `<f>` expects. `<f>` acts on the first item of each `<iterablei>`, and that result becomes the first item that the return iterator yields. Then, `<f>` acts on the second item in each `<iterablei>`, and that becomes the second yielded item, and so on.

A detailed example should help clarify:

```python
>>> def add_three(a, b, c):
...     return a + b + c
...
>>> list(map(add_three, [1, 2, 3], [10, 20, 30], [100, 200, 300]))
[111, 222, 333]
```

In this case, `add_three()` takes three arguments. Correspondingly, there are three iterable arguments to `map()`. In this case, all are lists:

1. `[1, 2, 3]`
2. `[10, 20, 30]`
3. `[100, 200, 300]`

The first item that `map()` yields is the result of applying `add_three()` to the first element in each list:

```python
>>> add_three(1, 10, 100)
111
```

The second item is the result of calculating `add_three(2, 20, 200)`, and the third item is the result of calculating `add_three(3, 30, 300)`.

The return value from `map()` is an iterator that yields the items `111`, `222`, and `333`. You again use `list()` to collect these items in a list.

Because `add_three()` is so short, you could readily replace it with a `lambda` function instead:

```python
>>> list(
...     map(
...         lambda a, b, c: a + b + c,
...         [1, 2, 3, 4],
...         [10, 20, 30, 40],
...         [100, 200, 300, 400],
...     )
... )
[111, 222, 333, 444]
```

In this example, you've added a fourth element to each iterable, which yields a fourth sum. Keep in mind that the length of the iterables isn't relevant for this approach to work. It's only important that you pass as many iterables as your function takes inputs.

This means that each list could have only one element or one thousand elements—this same approach still works. Try changing the number of elements in each list and running the code another time.

Note: Since Python 3.14, `map()` also accepts an optional keyword-only `strict` argument, just like `zip()` does. If you pass `strict=True`, then `map()` raises a `ValueError` when the iterables don't all have the same length, instead of stopping at the shortest one without warning.

Additionally, this example uses implicit line continuation inside parentheses. This isn't necessary, but it helps make the code easier to read.

## Selecting Elements From an Iterable With filter()

`filter()` allows you to select—or filter—items from an iterable based on evaluation of the given function. Its function signature is shown below:

```
filter(<f>, <iterable>)
```

`filter(<f>, <iterable>)` applies function `<f>` to each element of `<iterable>` and returns an iterator that yields all items for which `<f>` is truthy. Conversely, it filters out all items for which `<f>` is falsy.

In the following example, `greater_than_100(x)` is truthy if `x > 100`:

```python
>>> def greater_than_100(x):
...     return x > 100
...
>>> list(filter(greater_than_100, [1, 111, 2, 222, 3, 333]))
[111, 222, 333]
```

In this case, `greater_than_100()` is truthy for items `111`, `222`, and `333`, so these items remain, whereas `filter()` discards `1`, `2`, and `3`. As in previous examples, `greater_than_100()` is a short function, and you could replace it with a `lambda` expression instead:

```python
>>> list(filter(lambda x: x > 100, [1, 111, 2, 222, 3, 333]))
[111, 222, 333]
```

The next example features `range()`. `range(n)` produces an iterator that yields the integers from `0` to `n - 1`. The following example uses `filter()` to select only the even numbers from the list and filter out the odd numbers:

```python
>>> list(range(10))
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
>>> def is_even(x):
...     return x % 2 == 0
...
>>> list(filter(is_even, range(10)))
[0, 2, 4, 6, 8]
>>> list(filter(lambda x: x % 2 == 0, range(10)))
[0, 2, 4, 6, 8]
```

You can also use `filter()` with other data types, such as strings. In the next example, you want to filter a list of `animals` so that only uppercase values remain. You can do that using `filter()` and a built-in string method, either with a helper function or using a lambda expression:

```python
>>> animals = ["cat", "Cat", "CAT", "dog", "Dog", "DOG", "emu", "Emu", "EMU"]
>>> def all_caps(s):
...     return s.isupper()
...
>>> list(filter(all_caps, animals))
['CAT', 'DOG', 'EMU']
>>> list(filter(lambda s: s.isupper(), animals))
['CAT', 'DOG', 'EMU']
```

This works because the string method `.isupper()` returns `True` if all alphabetic characters in the string that you call it on are uppercase. If any of the characters aren't uppercase, then `.isupper()` returns `False`.

As mentioned, the function that you pass to `filter()` doesn't need to return `True` and `False` explicitly. It also works with functions that return truthy and falsy values:

```python
>>> animals_and_empty_strings = ["", "cat", "dog", "", ""]
>>> list(filter(lambda s: s, animals_and_empty_strings))
['cat', 'dog']
```

In this example, you used the lambda expression `lambda s: s` as the function argument. This anonymous function returns the string without any changes. Because empty strings (`""`) are falsy in Python, `filter()` only keeps the non-empty strings which you then use to create a new list, `["cat", "dog"]`.

## Reducing an Iterable to a Single Value With reduce()

`reduce()` applies a function to the items in an iterable two at a time, progressively combining them to produce a single result.

As you learned earlier, `reduce()` is no longer part of the core language but was once a built-in function. Apparently, Guido van Rossum—the creator of Python—rather disliked `reduce()` and advocated for its removal from the language entirely. Here's what he had to say about it:

> So now `reduce()`. This is actually the one I've always hated most, because, apart from a few examples involving `+` or `*`, almost every time I see a `reduce()` call with a non-trivial function argument, I need to grab pen and paper to diagram what's actually being fed into that function before I understand what the `reduce()` is supposed to do.
>
> So in my mind, the applicability of `reduce()` is pretty much limited to associative operators, and in all other cases it's better to write out the accumulation loop explicitly. (Source: artima.com)

Guido actually advocated for the elimination of all three functions, `reduce()`, `map()`, and `filter()`, as well as lambda expressions from Python. He supported using the more Pythonic list comprehensions and generator expressions instead.

Note: Comprehensions cover the functionality provided by these three functions and much more.

As you've seen, `map()` and `filter()` have remained in Python. `reduce()` is no longer a built-in function, but it's still available for import from a standard-library module called `functools`.

There are several ways to import `reduce()`, but the following approach is the most straightforward:

```python
from functools import reduce
```

When Python executes this line of code, the interpreter places `reduce()` into the global namespace and makes it available for use.

### Calling reduce() With Two Arguments

The most straightforward `reduce()` call takes one function and one iterable:

```
reduce(<f>, <iterable>)
```

In a call to `reduce(<f>, <iterable>)`, the function `<f>` must be a function that takes exactly two arguments. `reduce()` will then progressively combine the elements in `<iterable>` using `<f>`. To start, `reduce()` invokes `<f>` on the first two elements of `<iterable>`. That result is then combined with the third element, then that result with the fourth, and so on, until the list is exhausted. Then, `reduce()` returns the final result.

Guido was right when he said that the most straightforward applications of `reduce()` are those using associative operators—for example, the plus operator (`+`):

```python
>>> def f(x, y):
...     return x + y
...
>>> from functools import reduce
>>> reduce(f, [1, 2, 3, 4, 5])
15
```

This call to `reduce()` produces the result `15` from the list `[1, 2, 3, 4, 5]`.

This is a rather roundabout way of summing the numbers in the list. While this works fine, there's a more direct way. Python's built-in `sum()` function returns the sum of the numeric values in an iterable:

```python
>>> sum([1, 2, 3, 4, 5])
15
```

Remember that the binary plus operator also concatenates strings. So this same example will progressively concatenate the strings in a list as well:

```python
>>> reduce(f, ["cat", "dog", "hedgehog", "gecko"])
'catdoghedgehoggecko'
```

Again, there's a way to accomplish this that many would consider more typically Pythonic using `str.join()`:

```python
>>> "".join(["cat", "dog", "hedgehog", "gecko"])
'catdoghedgehoggecko'
```

Now consider an example using the binary multiplication operator (`*`). The factorial of the positive integer `n` is defined as the product of all integers from 1 to n.

You can implement a factorial function using `reduce()` and `range()` as shown below:

```python
>>> def multiply(x, y):
...     return x * y
...
>>> from functools import reduce
>>> def factorial_with_reduce(n):
...     return reduce(multiply, range(1, n + 1))
...
>>> factorial_with_reduce(4)  # 1 * 2 * 3 * 4
24
>>> factorial_with_reduce(6)  # 1 * 2 * 3 * 4 * 5 * 6
720
```

Once again, there's a more straightforward way to do this. You can use `factorial()` provided by the standard `math` module:

```python
>>> from math import factorial
>>> factorial(4)
24
>>> factorial(6)
720
```

As a final example, suppose you need to find the maximum value in a list. Python provides the built-in function `max()` to do this, but you could use `reduce()` as well:

```python
>>> max([23, 49, 6, 32])
49
>>> def greater(x, y):
...     return x if x > y else y
...
>>> from functools import reduce
>>> reduce(greater, [23, 49, 6, 32])
49
```

Notice that in each of the above examples, the function passed to `reduce()` is a one-line function. In each case, you could have used a `lambda` function instead:

```python
>>> from functools import reduce
>>> reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])
15
>>> reduce(lambda x, y: x + y, ["cat", "dog", "hedgehog", "gecko"])
'catdoghedgehoggecko'
>>> def factorial_with_reduce(n):
...     return reduce(lambda x, y: x * y, range(1, n + 1))
...
>>> factorial_with_reduce(4)
24
>>> factorial_with_reduce(6)
720
>>> reduce((lambda x, y: x if x > y else y), [23, 49, 6, 32])
49
```

This may be a convenient way to avoid placing an otherwise unneeded function into the namespace. On the other hand, it may be a little harder for someone reading the code to determine your intent when you use `lambda` instead of defining a separate function. As is often the case, it's a balance between readability and convenience.

### Calling reduce() With an Initial Value

There's another way to call `reduce()` that specifies an initial value for the reduction sequence:

```
reduce(<f>, <iterable>, <initializer>)
```

When present, `<initializer>` specifies an initial value for the combination. In the first call to `<f>`, the arguments are `<initializer>` and the first element of `<iterable>`. That result is then combined with the second element of `<iterable>`, and so on:

```python
>>> def f(x, y):
...     return x + y
...
>>> from functools import reduce
>>> reduce(f, [1, 2, 3, 4, 5], 100)  # (100 + 1 + 2 + 3 + 4 + 5)
115
>>> # Using lambda:
>>> reduce(lambda x, y: x + y, [1, 2, 3, 4, 5], 100)
115
```

Again, `reduce()` isn't the only way to make this calculation happen. You could also achieve the same result without `reduce()`:

```python
>>> sum([1, 2, 3, 4, 5], start=100)
115
```

As you've seen in the above examples, even in cases where you can accomplish a task using `reduce()`, it's often possible to find a more straightforward and Pythonic way to accomplish the same task without it. Maybe it's not so hard to understand why `reduce()` was removed from the core language after all.

`reduce()` as a Higher-Order Function

Despite the fact that `reduce()` isn't necessary to write your Python code, it's a remarkable function. The description at the beginning of this section states that `reduce()` combines elements to produce a single result.

But that result doesn't have to be a single value, like in the examples shown above. It can also be a composite object like a list or a tuple. For that reason, `reduce()` is a very generalized higher-order function from which you can implement many other functions.

For example, you can implement `map()` in terms of `reduce()`:

```python
>>> numbers = [1, 2, 3, 4, 5]
>>> list(map(str, numbers))
['1', '2', '3', '4', '5']
>>> from functools import reduce
>>> def custom_map(function, iterable):
...     return reduce(
...         lambda items, value: items + [function(value)],
...         iterable,
...         [],
...     )
...
>>> list(custom_map(str, numbers))
['1', '2', '3', '4', '5']
```

You can implement `filter()` using `reduce()` as well:

```python
>>> numbers = list(range(10))
>>> numbers
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
>>> def is_even(x):
...     return x % 2 == 0
...
>>> list(filter(is_even, numbers))
[0, 2, 4, 6, 8]
>>> from functools import reduce
>>> def custom_filter(function, iterable):
...     return reduce(
...         lambda items, value: items + [value] if function(value) else items,
...         iterable,
...         [],
...     )
...
>>> list(custom_filter(is_even, numbers))
[0, 2, 4, 6, 8]
```

In fact, you can express any operation on a sequence of objects as a reduction.

At this point, you've increased your knowledge about `reduce()` and know why the Python community decided to hide it away in the `functools` module. You also better understand how to use `reduce()` and where to import it from if you decide to experiment with it.

## Conclusion

Functional programming is a programming paradigm in which the primary method of computation is the evaluation of pure functions. Even though Python isn't primarily a functional language, you can still write Python following functional programming principles.

To do this, it's a good idea to be familiar with `lambda`, `map()`, `filter()`, and `reduce()`. They can help you write concise, high-level, parallelizable code. You may also see these functions used in code that others have written, so it's good to understand how they work.

In this tutorial, you learned:

- What functional programming is
- How functions in Python are first-class citizens, and how that makes them suitable for functional programming
- How to define a simple anonymous function with `lambda`
- How to implement functional code with `map()`, `filter()`, and `reduce()`

Incorporating functional programming concepts into your Python code may help you write more efficient, readable, and maintainable programs. Keep experimenting, and don't hesitate to combine functional programming with other paradigms to create robust and versatile applications.

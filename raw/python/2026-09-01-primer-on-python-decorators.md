# Primer on Python Decorators

> Source: https://realpython.com/primer-on-python-decorators/
> Collected: 2026-12-16
> Published: 2026-09-01 (page shows "Updated Sep 01, 2026"; original publication date not shown)

By Geir Arne Hjelle. Reading time estimate 53m. Intermediate.

Python decorators allow you to modify or extend the behavior of functions and methods without changing their actual code. When you use a Python decorator, you wrap a function with another function, which takes the original function as an argument and returns its modified version. This technique provides a simple way to implement higher-order functions in Python, enhancing code reusability and readability.

By the end of this tutorial, you'll understand that:

- Practical use cases for decorators include logging, enforcing access control, caching results, and measuring execution time.
- Custom decorators are written by defining a function that takes another function as an argument, defines a nested wrapper function, and returns the wrapper.
- Multiple decorators can be applied to a single function by stacking them before the function definition.
- The order of decorators impacts the final output since each decorator wraps the next, influencing the behavior of the decorated function.

## Python Functions

In order to understand decorators, you must first understand some finer points of how functions work. There are many aspects to functions, but in the context of decorators, a function returns a value based on the given arguments. Here's a basic example:

```python
>>> def add_one(number):
...     return number + 1
...
>>> add_one(2)
3
```

In general, functions in Python may also have side effects rather than just turning an input into an output. The `print()` function is an example of this: it returns `None` while having the side effect of outputting something to the console. However, to understand decorators, it's enough to think about functions as tools that turn given arguments into values.

### First-Class Objects

In functional programming, you work almost entirely with pure functions that don't have side effects. While not a purely functional language, Python supports many functional programming concepts, including treating functions as first-class objects.

This means that functions can be passed around and used as arguments, just like any other object like `str`, `int`, `float`, `list`, and so on. Consider the following three functions:

```python
def say_hello(name):
    return f"Hello {name}"

def be_awesome(name):
    return f"Yo {name}, together we're the awesomest!"

def greet_bob(greeter_func):
    return greeter_func("Bob")
```

Here, `say_hello()` and `be_awesome()` are regular functions that expect a name given as a string. The `greet_bob()` function, however, expects a function as its argument. You can, for example, pass it the `say_hello()` or the `be_awesome()` function.

```python
>>> greet_bob(say_hello)
'Hello Bob'
>>> greet_bob(be_awesome)
"Yo Bob, together we're the awesomest!"
```

Note that `greet_bob(say_hello)` refers to two functions, `greet_bob()` and `say_hello`, but in different ways. The `say_hello` function is named without parentheses. This means that only a reference to the function is passed. The function isn't executed. The `greet_bob()` function, on the other hand, is written with parentheses, so it will be called as usual.

This is an important distinction that's crucial for how functions work as first-class objects. A function name without parentheses is a reference to a function, while a function name with trailing parentheses calls the function and refers to its return value.

### Inner Functions

It's possible to define functions inside other functions. Such functions are called inner functions. Here's an example of a function with two inner functions:

```python
def parent():
    print("Printing from parent()")

    def first_child():
        print("Printing from first_child()")

    def second_child():
        print("Printing from second_child()")

    second_child()
    first_child()
```

What happens when you call the `parent()` function? The output will be as follows:

```python
>>> parent()
Printing from parent()
Printing from second_child()
Printing from first_child()
```

Note that the order in which the inner functions are defined does not matter. Like with any other functions, the printing only happens when the inner functions are executed.

Furthermore, the inner functions aren't defined until the parent function is called. They're locally scoped to `parent()`, meaning they only exist inside the `parent()` function as local variables. Try calling `first_child()`. You'll get an error:

```python
>>> first_child()
Traceback (most recent call last):
  ...
NameError: name 'first_child' is not defined
```

Whenever you call `parent()`, the inner functions `first_child()` and `second_child()` are also called. But because of their local scope, they aren't available outside of the `parent()` function.

### Functions as Return Values

Python also allows you to return functions from functions. In the following example, you rewrite `parent()` to return one of the inner functions:

```python
def parent(num):
    def first_child():
        return "Hi, I'm Elias"

    def second_child():
        return "Call me Ester"

    if num == 1:
        return first_child
    else:
        return second_child
```

Note that you're returning `first_child` without the parentheses. Recall that this means that you're returning a reference to the function `first_child`. In contrast, `first_child()` with parentheses refers to the result of evaluating the function.

```python
>>> first = parent(1)
>>> second = parent(2)

>>> first
<function parent.<locals>.first_child at 0x7f599f1e2e18>

>>> second
<function parent.<locals>.second_child at 0x7f599dad5268>
```

The somewhat cryptic output means that the `first` variable refers to the local `first_child()` function inside of `parent()`, while `second` points to `second_child()`.

You can now use `first` and `second` as if they're regular functions, even though you can't directly access the functions they point to:

```python
>>> first()
"Hi, I'm Elias"

>>> second()
'Call me Ester'
```

You recognize the return values of the inner functions that you defined inside of `parent()`.

Finally, note that in the earlier example, you executed the inner functions within the parent function—for example, `first_child()`. However, in this last example, you didn't add parentheses to the inner functions, such as `first_child`, upon returning. That way, you got a reference to each function that you could call in the future.

## Simple Decorators in Python

Now that you've seen that functions are just like any other object in Python, you're ready to move on and see the magical beast that is the Python decorator. You'll start with an example:

```python
def decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

def say_whee():
    print("Whee!")

say_whee = decorator(say_whee)
```

Here, you've defined two regular functions, `decorator()` and `say_whee()`, and one inner `wrapper()` function. Then you redefined `say_whee()` to apply `decorator()` to the original `say_whee()`.

What happens when you call `say_whee()`? Instead of running the file with the `-i` flag, you can also import the function manually:

```python
>>> from hello_decorator import say_whee
>>> say_whee()
Something is happening before the function is called.
Whee!
Something is happening after the function is called.
```

The so-called decoration happens at the following line:

```python
say_whee = decorator(say_whee)
```

In effect, the name `say_whee` now points to the `wrapper()` inner function. Remember that you return `wrapper` as a function when you call `decorator(say_whee)`:

```python
>>> say_whee
<function decorator.<locals>.wrapper at 0x7f3c5dfd42f0>
```

However, `wrapper()` has a reference to the original `say_whee()` as `func`, and it calls that function between the two calls to `print()`.

Put simply, a decorator wraps a function, modifying its behavior.

Before moving on, have a look at a second example. Because `wrapper()` is a regular Python function, the way a decorator modifies a function can change dynamically. So as not to disturb your neighbors, the following example will only run the decorated code during the day:

```python
from datetime import datetime

def not_during_the_night(func):
    def wrapper():
        if 7 <= datetime.now().hour < 22:
            func()
        else:
            pass  # Hush, the neighbors are asleep
    return wrapper

def say_whee():
    print("Whee!")

say_whee = not_during_the_night(say_whee)
```

If you try to call `say_whee()` after bedtime, nothing will happen:

```python
>>> from quiet_night import say_whee
>>> say_whee()
```

Here, `say_whee()` doesn't print any output. That's because the `if` test failed, so the wrapper didn't call `func()`, the original `say_whee()`.

### Adding Syntactic Sugar

Look back at the code you wrote in `hello_decorator.py`. The way you decorated `say_whee()` is a little clunky. First of all, you end up typing the name `say_whee` three times. Additionally, the decoration gets hidden away below the definition of the function.

Instead, Python allows you to use decorators in a simpler way with the `@` symbol, sometimes called the pie syntax. The following example does the exact same thing as the first decorator example:

```python
def decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@decorator
def say_whee():
    print("Whee!")
```

So, `@decorator` is just a shorter way of saying `say_whee = decorator(say_whee)`. It's how you apply a decorator to a function.

### Reusing Decorators

Recall that a decorator is just a regular Python function. All the usual tools for reusability are available. Now, you'll create a module where you store your decorators and that you can use in many other functions.

Create a file called `decorators.py` with the following content:

```python
def do_twice(func):
    def wrapper_do_twice():
        func()
        func()
    return wrapper_do_twice
```

The `do_twice()` decorator calls the decorated function twice. You can now use this new decorator in other files by doing a regular import:

```python
>>> from decorators import do_twice

>>> @do_twice
... def say_whee():
...     print("Whee!")
...
>>> say_whee()
Whee!
Whee!
```

There are two Whee! exclamations printed, confirming that `@do_twice` does what it says on the tin.

### Decorating Functions With Arguments

Say that you have a function that accepts some arguments. Can you still decorate it? Give it a try:

```python
>>> from decorators import do_twice

>>> @do_twice
... def greet(name):
...     print(f"Hello {name}")
...
```

You now apply `@do_twice` to `greet()`, which expects a name. Unfortunately, calling this function raises an error:

```python
>>> greet(name="World")
Traceback (most recent call last):
  ...
TypeError: do_twice.<locals>.wrapper_do_twice() got an unexpected keyword argument 'name'
```

The problem is that the inner function `wrapper_do_twice()` doesn't take any arguments, but you passed `name="World"` to it. You could fix this by letting `wrapper_do_twice()` accept one argument, but then it wouldn't work for the `say_whee()` function that you created earlier.

The solution is to use `*args` and `**kwargs` in the inner wrapper function. Then it'll accept an arbitrary number of positional and keyword arguments. Rewrite `decorators.py` as follows:

```python
def do_twice(func):
    def wrapper_do_twice(*args, **kwargs):
        func(*args, **kwargs)
        func(*args, **kwargs)
    return wrapper_do_twice
```

The `wrapper_do_twice()` inner function now accepts any number of arguments and passes them on to the function that it decorates. Now both your `say_whee()` and `greet()` examples work:

```python
>>> say_whee()
Whee!
Whee!

>>> greet("World")
Hello World
Hello World
```

You use the same decorator, `@do_twice`, to decorate two different functions. This hints at one of the powers of decorators. They add behavior that can apply to many different functions.

### Returning Values From Decorated Functions

What happens to the return value of decorated functions? Well, that's up to the decorator to decide. Say you decorate a simple function as follows:

```python
>>> from decorators import do_twice

>>> @do_twice
... def return_greeting(name):
...     print("Creating greeting")
...     return f"Hi {name}"
...
>>> hi_adam = return_greeting("Adam")
Creating greeting
Creating greeting
>>> print(hi_adam)
None
```

Oops, your decorator ate the return value from the function.

Because the `do_twice_wrapper()` doesn't explicitly return a value, the call `return_greeting("Adam")` ends up returning `None`.

To fix this, you need to make sure the wrapper function returns the return value of the decorated function. Change your `decorators.py` file:

```python
def do_twice(func):
    def wrapper_do_twice(*args, **kwargs):
        func(*args, **kwargs)
        return func(*args, **kwargs)
    return wrapper_do_twice
```

Now you return the return value of the last call of the decorated function:

```python
>>> return_greeting("Adam")
Creating greeting
Creating greeting
'Hi Adam'
```

### Finding Yourself

A great convenience when working with Python, especially in the interactive shell, is its powerful introspection ability. Introspection is the ability of an object to know about its own attributes at runtime. For instance, a function knows its own name and documentation:

```python
>>> print
<built-in function print>
>>> print.__name__
'print'
>>> help(print)
Help on built-in function print in module builtins:
print(...)
    <full help message>
```

When you inspect `print()`, you can see its name and documentation. The introspection works for functions that you define yourself as well:

```python
>>> say_whee
<function do_twice.<locals>.wrapper_do_twice at 0x7f43700e52f0>
>>> say_whee.__name__
'wrapper_do_twice'
>>> help(say_whee)
Help on function wrapper_do_twice in module decorators:
wrapper_do_twice(*args, **kwargs)
```

However, after being decorated, `say_whee()` has gotten very confused about its identity. It now reports being the `wrapper_do_twice()` inner function inside the `do_twice()` decorator. Although technically true, this isn't very useful information.

To fix this, decorators should use the `@functools.wraps` decorator, which will preserve information about the original function. Update `decorators.py` again:

```python
import functools

def do_twice(func):
    @functools.wraps(func)
    def wrapper_do_twice(*args, **kwargs):
        func(*args, **kwargs)
        return func(*args, **kwargs)
    return wrapper_do_twice
```

You don't need to change anything about the decorated `say_whee()` function, but you need to restart your REPL to see the effect:

```python
>>> say_whee
<function say_whee at 0x7ff79a60f2f0>
>>> say_whee.__name__
'say_whee'
>>> help(say_whee)
Help on function say_whee in module __main__:
say_whee()
```

Much better! Now `say_whee()` is still itself after decoration.

Note: The `@functools.wraps` decorator uses `functools.update_wrapper()` to update special attributes like `__name__` and `__doc__` that are used in the introspection.

## A Few Real World Examples

You'll now look at a few more useful examples of decorators. You'll notice that they'll mainly follow the same pattern that you've learned so far:

```python
import functools

def decorator(func):
    @functools.wraps(func)
    def wrapper_decorator(*args, **kwargs):
        # Do something before
        value = func(*args, **kwargs)
        # Do something after
        return value
    return wrapper_decorator
```

This formula is a good boilerplate template for building more complex decorators.

### Timing Functions

You'll start by creating a `@timer` decorator. It'll measure the time a function takes to execute and then print the duration to the console:

```python
import functools
import time

def timer(func):
    """Print the runtime of the decorated function"""
    @functools.wraps(func)
    def wrapper_timer(*args, **kwargs):
        start_time = time.perf_counter()
        value = func(*args, **kwargs)
        end_time = time.perf_counter()
        run_time = end_time - start_time
        print(f"Finished {func.__name__}() in {run_time:.4f} secs")
        return value
    return wrapper_timer
```

This decorator works by storing the time just before the function starts running and just after the function finishes. The runtime of the function is then the difference between the two. You use `time.perf_counter()`, which does a good job of measuring time intervals.

Add `waste_some_time()` as an example of a function that spends some time, so that you can test `@timer`:

```python
>>> @timer
... def waste_some_time(num_times):
...     for _ in range(num_times):
...         sum([number**2 for number in range(10_000)])
...
>>> waste_some_time(1)
Finished waste_some_time() in 0.0010 secs
>>> waste_some_time(999)
Finished waste_some_time() in 0.3260 secs
```

Note: The `@timer` decorator is great if you just want to get an idea about the runtime of your functions. If you want to do more precise measurements of code, then you should instead consider the `timeit` module in the standard library. It temporarily disables garbage collection and runs multiple trials to strip out noise from short function calls.

### Debugging Code

The following `@debug` decorator will print a function's arguments and its return value every time you call the function:

```python
import functools

def debug(func):
    """Print the function signature and return value"""
    @functools.wraps(func)
    def wrapper_debug(*args, **kwargs):
        args_repr = [repr(a) for a in args]
        kwargs_repr = [f"{k}={repr(v)}" for k, v in kwargs.items()]
        signature = ", ".join(args_repr + kwargs_repr)
        print(f"Calling {func.__name__}({signature})")
        value = func(*args, **kwargs)
        print(f"{func.__name__}() returned {repr(value)}")
        return value
    return wrapper_debug
```

The signature is created by joining the string representations of all the arguments.

It's time to see how the decorator works in practice by applying it to a simple function with one positional and one keyword argument:

```python
>>> @debug
... def make_greeting(name, age=None):
...     if age is None:
...         return f"Howdy {name}!"
...     else:
...         return f"Whoa {name}! {age} already, you're growing up!"
...
>>> make_greeting("Benjamin")
Calling make_greeting('Benjamin')
make_greeting() returned 'Howdy Benjamin!'
'Howdy Benjamin!'

>>> make_greeting("Juan", age=114)
Calling make_greeting('Juan', age=114)
make_greeting() returned "Whoa Juan! 114 already, you're growing up!"
"Whoa Juan! 114 already, you're growing up!"

>>> make_greeting(name="Maria", age=116)
Calling make_greeting(name='Maria', age=116)
make_greeting() returned "Whoa Maria! 116 already, you're growing up!"
"Whoa Maria! 116 already, you're growing up!"
```

The following example calculates an approximation of the mathematical constant e:

```python
import math
from decorators import debug

math.factorial = debug(math.factorial)

def approximate_e(terms=18):
    return sum(1 / math.factorial(n) for n in range(terms))
```

Here, you also apply a decorator to a function that has already been defined. In line 4, you decorate `factorial()` from the `math` standard library. You can't use the pie syntax, but you can still manually apply the decorator.

```python
>>> from calculate_e import approximate_e
>>> approximate_e(terms=5)
Calling factorial(0)
factorial() returned 1
Calling factorial(1)
factorial() returned 1
Calling factorial(2)
factorial() returned 2
Calling factorial(3)
factorial() returned 6
Calling factorial(4)
factorial() returned 24
2.7083333333333335
```

In this example, you get a decent approximation of the true value e ≈ 2.718281828, adding only five terms.

### Slowing Down Code

The `@slow_down` decorator will sleep one second before it calls the decorated function:

```python
import functools
import time

def slow_down(func):
    """Sleep 1 second before calling the function"""
    @functools.wraps(func)
    def wrapper_slow_down(*args, **kwargs):
        time.sleep(1)
        return func(*args, **kwargs)
    return wrapper_slow_down
```

In `@slow_down`, you call `time.sleep()` to have your code take a pause before calling the decorated function. To see how the `@slow_down` decorator works, you create a `countdown()` function:

```python
>>> @slow_down
... def countdown(from_number):
...     if from_number < 1:
...         print("Liftoff!")
...     else:
...         print(from_number)
...         countdown(from_number - 1)
...
>>> countdown(3)
3
2
1
Liftoff!
```

`countdown()` is a recursive function, a function calling itself.

### Registering Plugins

Decorators don't have to wrap the function that they're decorating. They can also simply register that a function exists and return it unwrapped. You can use this, for example, to create a lightweight plugin architecture:

```python
PLUGINS = dict()

def register(func):
    """Register a function as a plug-in"""
    PLUGINS[func.__name__] = func
    return func
```

The `@register` decorator only stores a reference to the decorated function in the global `PLUGINS` dictionary. Note that you don't have to write an inner function or use `@functools.wraps` in this example because you're returning the original function unmodified.

```python
>>> from decorators import register, PLUGINS
>>> @register
... def say_hello(name):
...     return f"Hello {name}"
...
>>> @register
... def be_awesome(name):
...     return f"Yo {name}, together we're the awesomest!"
...
>>> PLUGINS
{'say_hello': <function say_hello at 0x7f768eae6730>,
 'be_awesome': <function be_awesome at 0x7f768eae67b8>}
```

Python applies decorators when you define a function, so `say_hello()` and `be_awesome()` are immediately registered. You can then use `PLUGINS` to call these functions:

```python
>>> import random
>>> def randomly_greet(name):
...     greeter, greeter_func = random.choice(list(PLUGINS.items()))
...     print(f"Using {greeter!r}")
...     return greeter_func(name)
...
>>> randomly_greet("Alice")
Using 'say_hello'
'Hello Alice'
```

The main benefit of this simple plugin architecture is that you don't need to maintain a list of which plugins exist. That list is created when the plugins register themselves. This makes it trivial to add a new plugin: just define the function and decorate it with `@register`.

### Authenticating Users

The final example before moving on to some fancier decorators is commonly used when working with a web framework. In this example, you'll use Flask to set up a `/secret` web page that should only be visible to users that are logged in or otherwise authenticated:

```python
import functools
from flask import Flask, g, request, redirect, url_for

app = Flask(__name__)

def login_required(func):
    """Make sure user is logged in before proceeding"""
    @functools.wraps(func)
    def wrapper_login_required(*args, **kwargs):
        if g.user is None:
            return redirect(url_for("login", next=request.url))
        return func(*args, **kwargs)
    return wrapper_login_required

@app.route("/secret")
@login_required
def secret():
    ...
```

While this gives an idea about how to add authentication to your web framework, you should usually not write these types of decorators yourself. For Flask, you can use the Flask-Login extension instead.

## Fancy Decorators

In the second part of this tutorial, you'll explore more advanced features, including how to do the following:

- Add decorators to classes
- Add several decorators to one function
- Create decorators with arguments
- Create decorators that can optionally take arguments
- Define stateful decorators
- Define classes that act as decorators

### Decorating Classes

There are two different ways that you can use decorators on classes. The first one is very close to what you've already done with functions: you can decorate the methods of a class. This was one of the motivations for introducing decorators back in the day.

Some commonly used decorators are even built-ins in Python, including `@classmethod`, `@staticmethod`, and `@property`. The `@classmethod` and `@staticmethod` decorators are used to define methods inside a class namespace that aren't connected to a particular instance of that class. The `@property` decorator is used to customize getters and setters for class attributes. The following definition of a `Circle` class uses the `@classmethod`, `@staticmethod`, and `@property` decorators:

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        """Get value of radius"""
        return self._radius

    @radius.setter
    def radius(self, value):
        """Set radius, raise error if negative"""
        if value >= 0:
            self._radius = value
        else:
            raise ValueError("radius must be non-negative")

    @property
    def area(self):
        """Calculate area inside circle"""
        return self.pi() * self.radius**2

    def cylinder_volume(self, height):
        """Calculate volume of cylinder with circle as base"""
        return self.area * height

    @classmethod
    def unit_circle(cls):
        """Factory method creating a circle with radius 1"""
        return cls(1)

    @staticmethod
    def pi():
        """Value of π, could use math.pi instead though"""
        return 3.1415926535
```

Inside `Circle` you can see several different kinds of methods. Decorators are used to distinguish them:

- `.cylinder_volume()` is a regular method.
- `.radius` is a mutable property. It can be set to a different value. However, by defining a setter method, you do some error testing to make sure `.radius` isn't set to a nonsensical negative number. Properties are accessed as attributes without parentheses.
- `.area` is an immutable property. Properties without `.setter()` methods can't be changed. Even though it's defined as a method, it can be retrieved as an attribute without parentheses.
- `.unit_circle()` is a class method. It's not bound to one particular instance of `Circle`. Class methods are often used as factory methods that can create specific instances of the class.
- `.pi()` is a static method. It's not really dependent on the `Circle` class, except that it's part of its namespace. You can call static methods on either an instance or the class.

```python
>>> from circle import Circle
>>> c = Circle(5)
>>> c.radius
5
>>> c.area
78.5398163375
>>> c.radius = 2
>>> c.area
12.566370614
>>> c.area = 100
Traceback (most recent call last):
    ...
AttributeError: property 'area' of 'Circle' object has no setter
>>> c.cylinder_volume(height=4)
50.265482456
>>> c.radius = -1
Traceback (most recent call last):
    ...
ValueError: radius must be non-negative
>>> c = Circle.unit_circle()
>>> c.radius
1
>>> c.pi()
3.1415926535
>>> Circle.pi()
3.1415926535
```

Next, define a class where you decorate some of its methods using the `@debug` and `@timer` decorators from earlier:

```python
from decorators import debug, timer

class TimeWaster:
    @debug
    def __init__(self, max_num):
        self.max_num = max_num

    @timer
    def waste_time(self, num_times):
        for _ in range(num_times):
            sum([number**2 for number in range(self.max_num)])
```

```python
>>> from class_decorators import TimeWaster
>>> tw = TimeWaster(1000)
Calling __init__(<class_decorators.TimeWaster object at 0x7efccce03908>, 1000)
__init__() returned None
>>> tw.waste_time(999)
Finished waste_time() in 0.3376 secs
```

The other way to use decorators on classes is to decorate the whole class. This is, for example, done in the `dataclasses` module:

```python
>>> from dataclasses import dataclass
>>> @dataclass
... class PlayingCard:
...     rank: str
...     suit: str
...
```

The meaning of the syntax is similar to the function decorators. In the example above, you could've decorated the class by writing `PlayingCard = dataclass(PlayingCard)`.

A common use of class decorators is to be a simpler alternative to some use cases of metaclasses. In both cases, you're changing the definition of a class dynamically.

Writing a class decorator is very similar to writing a function decorator. The only difference is that the decorator will receive a class and not a function as an argument. In the following example, the `@timer` decorator is applied to a class:

```python
from decorators import timer

@timer
class TimeWaster:
    def __init__(self, max_num):
        self.max_num = max_num

    def waste_time(self, num_times):
        for _ in range(num_times):
            sum([i**2 for i in range(self.max_num)])
```

```python
>>> from class_decorators import TimeWaster
>>> tw = TimeWaster(1000)
Finished TimeWaster() in 0.0000 secs
>>> tw.waste_time(999)
```

Decorating a class doesn't decorate its methods. Recall that `@timer` is just shorthand for `TimeWaster = timer(TimeWaster)`. Here, `@timer` only measures the time that it takes to instantiate the class.

### Nesting Decorators

You can apply several decorators to a function at once by stacking them on top of each other:

```python
>>> from decorators import debug, do_twice
>>> @debug
... @do_twice
... def greet(name):
...     print(f"Hello {name}")
...
```

Think about this as the decorators being executed in the order they're listed. In other words, `@debug` calls `@do_twice`, which calls `greet()`, or `debug(do_twice(greet))`:

```python
>>> greet("Yadi")
Calling greet('Yadi')
Hello Yadi
Hello Yadi
greet() returned None
```

The greeting is printed twice because of `@do_twice`. However, the output from `@debug` is only shown once, since it's called before the `@do_twice` decorator. Observe the difference if you change the order of `@debug` and `@do_twice`:

```python
>>> @do_twice
... @debug
... def greet(name):
...     print(f"Hello {name}")
...
>>> greet("Yadi")
Calling greet('Yadi')
Hello Yadi
greet() returned None
Calling greet('Yadi')
Hello Yadi
greet() returned None
```

Here, `@do_twice` is applied to `@debug` as well. You can see that both calls to `greet()` are annotated with debugging information.

### Defining Decorators With Arguments

Sometimes, it's useful to pass arguments to your decorators. For instance, `@do_twice` could be extended to a `@repeat(num_times)` decorator. The number of times to execute the decorated function could then be given as an argument.

```python
>>> @repeat(num_times=4)
... def greet(name):
...     print(f"Hello {name}")
...
>>> greet("World")
Hello World
Hello World
Hello World
Hello World
```

So far, the name written after the `@` has referred to a function object that can be called with another function. To be consistent, you then need `repeat(num_times=4)` to return a function object that can act as a decorator. In general, you want something like the following:

```python
def repeat(num_times):
    def decorator_repeat(func):
        ...  # Create and return a wrapper function
    return decorator_repeat
```

Typically, the decorator creates and returns an inner wrapper function, so writing the example out in full will give you an inner function within an inner function:

```python
import functools

def repeat(num_times):
    def decorator_repeat(func):
        @functools.wraps(func)
        def wrapper_repeat(*args, **kwargs):
            for _ in range(num_times):
                value = func(*args, **kwargs)
            return value
        return wrapper_repeat
    return decorator_repeat
```

There are a few subtle things happening in the `repeat()` function:

- Defining `decorator_repeat()` as an inner function means that `repeat()` will refer to a function object, `decorator_repeat`. Earlier, you used decorators like `@do_twice` without parentheses. Now, you need to add parentheses when setting up the decorator, as in `@repeat()`. This is necessary in order to add arguments.
- The `num_times` argument is seemingly not used in `repeat()` itself. But by passing `num_times`, a closure is created where the value of `num_times` is stored until `wrapper_repeat()` uses it later.

```python
>>> @repeat(num_times=4)
... def greet(name):
...     print(f"Hello {name}")
...
>>> greet("World")
Hello World
Hello World
Hello World
Hello World
```

### Creating Decorators With Optional Arguments

With a little bit of care, you can also define decorators that can be used both with and without arguments. Since the function to decorate is only passed in directly if the decorator is called without arguments, the function must be an optional argument. This means that the decorator arguments must all be specified by keyword. You can enforce this with the special asterisk (`*`) syntax, which means that all the following parameters are keyword-only:

```python
def name(_func=None, *, key1=value1, key2=value2, ...):
    def decorator_name(func):
        ...  # Create and return a wrapper function.

    if _func is None:
        return decorator_name
    else:
        return decorator_name(_func)
```

Here, the `_func` argument acts as a marker, noting whether the decorator has been called with arguments or not:

- If you've called `@name` without arguments, then the decorated function will be passed in as `_func`. If you've called it with arguments, then `_func` will be `None`, and some of the keyword arguments may have been changed from their default values. The asterisk in the argument list means that you can't call the remaining arguments as positional arguments.
- If `_func` is not None, you called the decorator without arguments. Apply the decorator to the function immediately.
- If `_func` is None, you called the decorator with arguments. Return a decorator function that takes a function as an argument and returns a wrapper function.

Using this boilerplate on the `@repeat` decorator:

```python
import functools

def repeat(_func=None, *, num_times=2):
    def decorator_repeat(func):
        @functools.wraps(func)
        def wrapper_repeat(*args, **kwargs):
            for _ in range(num_times):
                value = func(*args, **kwargs)
            return value
        return wrapper_repeat

    if _func is None:
        return decorator_repeat
    else:
        return decorator_repeat(_func)
```

```python
>>> @repeat
... def say_whee():
...     print("Whee!")
...
>>> @repeat(num_times=3)
... def greet(name):
...     print(f"Hello {name}")
...
>>> say_whee()
Whee!
Whee!
>>> greet("Penny")
Hello Penny
Hello Penny
Hello Penny
```

Recall that the default value of `num_times` is `2`, so using `@repeat` without any arguments is equivalent to using `@do_twice`.

### Tracking State in Decorators

Sometimes, it's useful to have a decorator that can keep track of state. As an example, you'll create a decorator that counts the number of times a function is called.

In the next section, you'll see how to use classes to keep state. But in simple cases, you can also get away with using function attributes:

```python
import functools

def count_calls(func):
    @functools.wraps(func)
    def wrapper_count_calls(*args, **kwargs):
        wrapper_count_calls.num_calls += 1
        print(f"Call {wrapper_count_calls.num_calls} of {func.__name__}()")
        return func(*args, **kwargs)
    wrapper_count_calls.num_calls = 0
    return wrapper_count_calls
```

The state—the number of calls to the function—is stored in the function attribute `.num_calls` on the wrapper function:

```python
>>> @count_calls
... def say_whee():
...     print("Whee!")
...
>>> say_whee()
Call 1 of say_whee()
Whee!
>>> say_whee()
Call 2 of say_whee()
Whee!
>>> say_whee.num_calls
2
```

### Using Classes as Decorators

The typical way to maintain state in Python is by using classes. Recall that the decorator syntax `@decorator` is just a quicker way of saying `func = decorator(func)`. Therefore, if `decorator` is a class, it needs to take `func` as an argument in its `.__init__()` initializer. Furthermore, the class instance needs to be callable so that it can stand in for the decorated function.

For a class instance to be callable, you implement the special `.__call__()` method:

```python
>>> class Counter:
...     def __init__(self, start=0):
...         self.count = start
...     def __call__(self):
...         self.count += 1
...         print(f"Current count is {self.count}")
...
>>> counter = Counter()
>>> counter()
Current count is 1
>>> counter()
Current count is 2
>>> counter.count
2
```

Each time you call `counter()`, the state changes as the count increases. Therefore, a typical implementation of a decorator class should implement `.__init__()` and `.__call__()`:

```python
import functools

class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.num_calls = 0

    def __call__(self, *args, **kwargs):
        self.num_calls += 1
        print(f"Call {self.num_calls} of {self.func.__name__}()")
        return self.func(*args, **kwargs)
```

The `.__init__()` method must store a reference to the function, and it can do any other necessary initialization. The `.__call__()` method will be called instead of the decorated function. It does essentially the same thing as the `wrapper()` function in the earlier examples. Note that you need to use the `functools.update_wrapper()` function instead of `@functools.wraps`.

```python
>>> from decorators import CountCalls
>>> @CountCalls
... def say_whee():
...     print("Whee!")
...
>>> say_whee()
Call 1 of say_whee()
Whee!
>>> say_whee()
Call 2 of say_whee()
Whee!
>>> say_whee.num_calls
2
```

## More Real-World Examples

### Slowing Down Code, Revisited

As noted earlier, the previous implementation of `@slow_down` always sleeps for one second. Now you know how to add parameters to decorators, so you can rewrite `@slow_down` using an optional `rate` argument that controls how long it sleeps:

```python
import functools
import time

def slow_down(_func=None, *, rate=1):
    """Sleep given amount of seconds before calling the function"""
    def decorator_slow_down(func):
        @functools.wraps(func)
        def wrapper_slow_down(*args, **kwargs):
            time.sleep(rate)
            return func(*args, **kwargs)
        return wrapper_slow_down

    if _func is None:
        return decorator_slow_down
    else:
        return decorator_slow_down(_func)
```

Using `@slow_down(rate=2)`, the same recursive `countdown()` function now sleeps two seconds between each count.

### Creating Singletons

A singleton is a class with only one instance. There are several singletons in Python that you use frequently, including `None`, `True`, and `False`. The fact that `None` is a singleton allows you to compare for `None` using the `is` keyword:

```python
if _func is None:
    return decorator_name
else:
    return decorator_name(_func)
```

Using `is` returns `True` only for objects that are the exact same instance. The following `@singleton` decorator turns a class into a singleton by storing the first instance of the class as an attribute. Later attempts at creating an instance simply return the stored instance:

```python
import functools

def singleton(cls):
    """Make a class a Singleton class (only one instance)"""
    @functools.wraps(cls)
    def wrapper_singleton(*args, **kwargs):
        if wrapper_singleton.instance is None:
            wrapper_singleton.instance = cls(*args, **kwargs)
        return wrapper_singleton.instance
    wrapper_singleton.instance = None
    return wrapper_singleton
```

```python
>>> from decorators import singleton
>>> @singleton
... class TheOne:
...     pass
...
>>> first_one = TheOne()
>>> another_one = TheOne()
>>> id(first_one)
140094218762310
>>> id(another_one)
140094218762310
>>> first_one is another_one
True
```

Singleton classes aren't really used as often in Python as in other languages. The effect of a singleton is usually better implemented as a global variable inside a module.

### Caching Return Values

Decorators can provide a nice mechanism for caching and memoization. As an example, look at a recursive definition of the Fibonacci sequence:

```python
>>> from decorators import count_calls
>>> @count_calls
... def fibonacci(num):
...     if num < 2:
...         return num
...     return fibonacci(num - 1) + fibonacci(num - 2)
...
```

While this implementation is straightforward, its runtime performance is terrible:

```python
>>> fibonacci(10)
<Lots of output from count_calls>
55
>>> fibonacci.num_calls
177
```

To calculate the tenth Fibonacci number, you should only need to calculate the preceding Fibonacci numbers, but this implementation somehow needs a whopping 177 calculations. It gets worse quickly: 21,891 calculations are needed for `fibonacci(20)` and almost 2.7 million calculations for the thirtieth number. This is because the code keeps recalculating Fibonacci numbers that are already known.

The usual solution is to implement Fibonacci numbers using a `for` loop and a lookup table. However, caching the calculations will also do the trick:

```python
import functools

def cache(func):
    """Keep a cache of previous function calls"""
    @functools.wraps(func)
    def wrapper_cache(*args, **kwargs):
        cache_key = args + tuple(kwargs.items())
        if cache_key not in wrapper_cache.cache:
            wrapper_cache.cache[cache_key] = func(*args, **kwargs)
        return wrapper_cache.cache[cache_key]
    wrapper_cache.cache = {}
    return wrapper_cache
```

```python
>>> from decorators import cache, count_calls
>>> @cache
... @count_calls
... def fibonacci(num):
...     if num < 2:
...         return num
...     return fibonacci(num - 1) + fibonacci(num - 2)
...
>>> fibonacci(10)
Call 1 of fibonacci()
...
Call 11 of fibonacci()
55
>>> fibonacci(8)
21
```

Note that in the call to `fibonacci(8)`, no new calculations were needed since the eighth Fibonacci number had already been calculated for `fibonacci(10)`.

In the standard library, a Least Recently Used (LRU) cache is available as `@functools.lru_cache`. Additionally, you can use a regular cache with `@functools.cache`. You should use these instead of writing your own cache decorator.

```python
>>> import functools
>>> @functools.lru_cache(maxsize=4)
... def fibonacci(num):
...     if num < 2:
...         value = num
...     else:
...         value = fibonacci(num - 1) + fibonacci(num - 2)
...     print(f"Calculated fibonacci({num}) = {value}")
...     return value
...
>>> fibonacci(10)
Calculated fibonacci(1) = 1
Calculated fibonacci(0) = 0
Calculated fibonacci(2) = 1
Calculated fibonacci(3) = 2
Calculated fibonacci(4) = 3
Calculated fibonacci(5) = 5
Calculated fibonacci(6) = 8
Calculated fibonacci(7) = 13
Calculated fibonacci(8) = 21
Calculated fibonacci(9) = 34
Calculated fibonacci(10) = 55
55
>>> fibonacci(8)
21
>>> fibonacci(5)
Calculated fibonacci(1) = 1
Calculated fibonacci(0) = 0
Calculated fibonacci(2) = 1
Calculated fibonacci(3) = 2
Calculated fibonacci(4) = 3
Calculated fibonacci(5) = 5
5
>>> fibonacci(8)
Calculated fibonacci(6) = 8
Calculated fibonacci(7) = 13
Calculated fibonacci(8) = 21
21
>>> fibonacci(5)
5
>>> fibonacci.cache_info()
CacheInfo(hits=17, misses=20, maxsize=4, currsize=4)
```

The `maxsize` parameter specifies how many recent calls are cached. The default value is 128, but you can specify `maxsize=None` to cache all function calls. Using `@functools.cache` has the same effect as `maxsize=None`. However, be aware that this can cause memory problems if you're caching many large objects.

### Adding Information About Units

The following example simply adds `unit` as a function attribute:

```python
def set_unit(unit):
    """Register a unit on a function"""
    def decorator_set_unit(func):
        func.unit = unit
        return func
    return decorator_set_unit
```

```python
>>> import math
>>> from decorators import set_unit
>>> @set_unit("cm^3")
... def volume(radius, height):
...     return math.pi * radius**2 * height
...
>>> volume(3, 5)
141.3716694115407
>>> volume.unit
'cm^3'
```

Note that you could've achieved something similar using function annotations. However, since annotations are used for type hints, it's a bit clunky to combine such units as annotations with static type checking.

With the `pint` library installed, you can convert the volume to cubic inches or gallons:

```python
>>> import pint
>>> ureg = pint.UnitRegistry()
>>> vol = volume(3, 5) * ureg(volume.unit)
>>> vol
<Quantity(141.371669, 'centimeter ** 3')>
>>> vol.to("cubic inches")
<Quantity(8.62702858, 'inch ** 3')>
>>> vol.to("gallons").m  # Magnitude
0.0373464440537444
```

You can also modify the decorator to return a `pint` Quantity directly:

```python
import functools
import pint

def use_unit(unit):
    """Have a function return a Quantity with given unit"""
    use_unit.ureg = pint.UnitRegistry()
    def decorator_use_unit(func):
        @functools.wraps(func)
        def wrapper_use_unit(*args, **kwargs):
            value = func(*args, **kwargs)
            return value * use_unit.ureg(unit)
        return wrapper_use_unit
    return decorator_use_unit
```

```python
>>> from decorators import use_unit
>>> @use_unit("meters per second")
... def average_speed(distance, duration):
...     return distance / duration
...
>>> bolt = average_speed(100, 9.58)
>>> bolt
<Quantity(10.4384134, 'meter / second')>
>>> bolt.to("km per hour")
<Quantity(37.5782881, 'kilometer / hour')>
>>> bolt.to("mph").m  # Magnitude
23.350065679064745
```

When Usain Bolt ran 100 meters in 9.58 seconds at the 2009 world championships, he had an average speed of 10.4 meters per second. This translates to about 37.6 kilometers per hour and 23.4 miles per hour.

### Validating JSON

Take a quick look at the following Flask route handler:

```python
@app.route("/grade", methods=["POST"])
def update_grade():
    json_data = request.get_json()
    if "student_id" not in json_data:
        abort(400)
    # Update database
    return "success!"
```

Here you ensure that the key `student_id` is part of the request. Although this validation works, it doesn't really belong in the function itself. Additionally, there may be other routes that use the same validation. So, to keep it DRY, you can abstract out any unnecessary logic with a decorator:

```python
import functools
from flask import abort, request

def validate_json(*expected_args):
    def decorator_validate_json(func):
        @functools.wraps(func)
        def wrapper_validate_json(*args, **kwargs):
            json_object = request.get_json()
            for expected_arg in expected_args:
                if expected_arg not in json_object:
                    abort(400)
            return func(*args, **kwargs)
        return wrapper_validate_json
    return decorator_validate_json
```

The decorator takes a variable-length list as an argument so that you can pass in as many string arguments as necessary, each representing a key used to validate the JSON data. The route handler can then focus on its real job:

```python
@app.route("/grade", methods=["POST"])
@validate_json("student_id")
def update_grade():
    json_data = request.get_json()
    # Update database.
    return "success!"
```

## Conclusion

This has been quite a journey! You started this tutorial by looking closer at functions, and particularly how you can define them inside other functions and pass them around just like any other Python object. Then you learned about decorators and how to write them such that:

- They can be reused.
- They can decorate functions with arguments and return values.
- They can use `@functools.wraps` to look more like the decorated function.

In the second part of the tutorial, you saw more advanced decorators and learned how to:

- Decorate classes
- Nest decorators
- Add arguments to decorators
- Keep state within decorators
- Use classes as decorators

You saw that, to define a decorator, you typically define a function returning a wrapper function. The wrapper function uses `*args` and `**kwargs` to pass on arguments to the decorated function. If you want your decorator to also take arguments, then you need to nest the wrapper function inside another function. In this case, you usually end up with three `return` statements.

## Frequently Asked Questions

**What are Python decorators and how do they work?**

Python decorators are functions that modify the behavior of other functions or classes. You use them to wrap another function, allowing you to add functionality to existing code without modifying it directly.

**What are some practical use cases for decorators in Python?**

You can use decorators to log function calls, measure execution time, enforce access control and authentication, or cache results. They're a powerful way to separate concerns and enhance code reusability.

**How do you write custom decorators in Python?**

To write a custom decorator, you define a function that takes a function as an argument, defines a wrapper function inside it, and returns this wrapper. The wrapper function usually calls the original function and can modify its behavior.

**How do you apply multiple decorators to a single function in Python?**

You can apply multiple decorators to a function by stacking them above the function definition. The decorators will be applied from the bottom up, meaning the topmost decorator will wrap all the others.

**Does order of decorators matter in Python?**

Yes, the order of decorators matters. Decorators are applied from the innermost to the outermost, so the behavior of a function can change depending on how you order them.

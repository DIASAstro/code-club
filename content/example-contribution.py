"""
Example Contribution
====================
A minimal example of how you can create a ``.py`` file such as this to make contributions to code club.

We use Python files, which are automatically ran, and converted to documentation pages on this website.

Installing packages, and using uv
---------------------------------

When working on your code club example, you may need to install Python packages.
You may be familiar with using virtual environments to manage packages in Python.
There are many tools for this, conda, pyenv, etc.
In this project, we use `uv`_.

.. _`uv`: https://docs.astral.sh/uv/

.. code-block:: shell
    :caption: Running Python files with `uv`

    uv run python <path-to-file.py>

    # e.g.
    uv run python content/example-contribution.py

.. code-block:: shell
    :caption: Adding required packages with `uv`

    uv add <package-name>

    # e.g.
    uv add sunpy

This example
------------

In this example we show a sample contribtuion on the topic: Dataclasses.
We use a Python package called `Sphinx-Gallery`_ to automatically convert Python files into pages on the website.
Please feel free to read the `source code`_ for this page to better understand how it was created.
Additionally, you can read `here`_ for further information on writing scripts for Sphinx-Gallery.

.. _`Sphinx-Gallery`: https://sphinx-gallery.github.io/stable/index.html
.. _`source code`: https://github.com/DIASAstro/code-club/tree/main/docs/content/example-contribution.py
.. _`here`: https://sphinx-gallery.github.io/stable/syntax.html
"""

# %%
# Dataclasses
# -----------
# Dataclasses in Python are a simpler way to create classes, reducing a lot of the boilerplate required to build a traditional class.
#
# Why do they exist
# ^^^^^^^^^^^^^^^^^
# Traditional Python classes require explicit method definitions for some common operations.
import datetime as dt


class Event:

    # Every class needs a constructor
    def __init__(self, name, date, quality_flag):
        self.name = name
        self.date = date
        self.quality_flag = quality_flag

    # To print a class in a readable format, it needs a __repr__ (representation) method
    def __repr__(self):
        return f"Event(name={self.name}, date={self.date}, quality_flag={self.quality_flag})"

    # To equate two instances of a class, they need an __eq__ (equals to) method
    def __eq__(self, other):
        if not isinstance(other, Event):
            return NotImplemented

        return (self.name, self.date, self.quality_flag) == (
            other.name,
            other.date,
            other.quality_flag,
        )

# %%

my_event = Event("Cool Event", dt.date(2011, 1, 1), False)
print(my_event)

# %%

other_event = Event("Cool Event", dt.date(2011, 1, 1), False)

print(other_event == my_event)

# %%
# A lot of the above code seems pretty intuitive, and if you write multiple classes, this can feel pretty repetitive.
# Dataclasses allow you to reduce this:
from dataclasses import dataclass

@dataclass # dataclass is a decorator, which wrapps a class.
class Event:
    name: str
    date: dt.datetime
    quality_flag: bool

# %%
# This dataclass decorator generates __init__, __repr__ and __eq__ automatically
# from type annotations. Eliminating 15+ lines, and making it easier to read.
my_event = Event("Cool Event", dt.date(2011, 1, 1), False)
print(my_event)

# %%

other_event = Event("Not Cool Event", dt.date(2011, 1, 2), False)

print(other_event == my_event)

# %%
# Frozen classes
# ^^^^^^^^^^^^^^
# Parameters of the dataclass decorator can be set to change the behaviour.
# Perhaps most interesting, is the ``frozen`` parameter.
from dataclasses import FrozenInstanceError

@dataclass(repr=False, frozen=True)
class Event:
    name: str
    date: dt.datetime
    quality_flag: bool


my_frozen_event = Event("Cool (in the pun way) Event", dt.date(2011, 1, 1), False)

try:
    my_frozen_event.quality_flag = True

except FrozenInstanceError as e:
    print(e)

# %%
# Default Values
# ^^^^^^^^^^^^^^
# Dataclasses also support a quick way to set default values.
# Though like in a regular constructor, parameters wihtout defaults must appear before those with defaults.
@dataclass
class Server:
    host: str
    port: int = 8080 # A parameter with a default value
    protocol: str = "http"


server1 = Server("localhost")
print(server1)

server2 = Server("api.example.com", 443, "https")
print(server2)

# %%
# Post-init
# ^^^^^^^^^
# Dataclasses also introduce the ``__post_init__`` method, to run code after creating it. This can be used to set internal ids, check that inputs are correct, etc.
@dataclass
class BankTransaction:
    old_balance: float
    new_balance: float
    amount_out: float
    amount_in: float

    def __post_init__(self):
        if self.new_balance != self.old_balance - self.amount_out + self.amount_in:
            raise ValueError("Discrepancy in balance change!")


transaction = BankTransaction(5, 4, 1, 0)
print(transaction)

try:
    transaction = BankTransaction(5, 4, 1, 1)
    print(transaction)

except ValueError as e:
    print(e)

# %%
# Sometimes you might want a parameter which depends on other parameters.
from dataclasses import field

@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)
    perimeter: float = field(init=False)
 
    def __post_init__(self):
        self.area = self.width * self.height
        self.perimeter = 2 * (self.width + self.height)
 
rect = Rectangle(5, 3)
print(f"Area: {rect.area}, Perimeter: {rect.perimeter}")

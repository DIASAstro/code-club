Open Topics
===========

The below are all topics yet to be covered in code club. If you want to suggest further topics, please make an `issue`_.

.. _`issue`: https://github.com/ResearchAxolotl/software-in-research/issues/new/choose

.. grid:: 3
    :gutter: 1

    .. grid-item-card::  Contributing code to existing codebases
        :link: contributing-code
        :link-type: ref
        :link-new-tab:

    .. grid-item-card::  Code Review
        :link: code-review
        :link-type: ref
        :link-new-tab:

    .. grid-item-card::  Standards
        :link: standards
        :link-type: ref
        :link-new-tab:

.. _contributing-code:

Contributing code to existing codebases
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Contributing to large existing projects or packages can be daunting.
Particularly so if they are open source, and any development is public for others to see.
This topic should guide researchers how they can get involved and collaborate.

*Learning outcomes:*

- How to go from problem identification, to Github issue creation, to engagement with the community and a solution, to pull request.
  What does this process look like?
- What is the difference between a fork of a repository vs. the upstream repository.
- Identifying and following project standards: README and licence files, any community contributing guidelines.

A code club on this topic may include:

- A showcase of a select issue and merged pull request from a well known package in the field.
  e.g. `astropy`_, `sunpy`_, `plasmapy`_.


.. _code-review:

Code Review
^^^^^^^^^^^

Code review is an important process in your own code, when working collaboratively, and when using new code for the first time.
Reviewing code is a skill which will improve with practice.
However, it can be intimidating to jump into trying to understand a large chunk of code if you didn't write it yourself.

*Learning outcomes:*

- What should I look for when reviewing?
- What are common standards in code styling?
  Line lengths, whitespace, variable names, etc.
- How does code review help the person who wrote the code?
  How does it help the reviewer?

A code club on this topic may include:

- Asking members to bring some code they have written, and getting them to swap and review each other's work.
- A showcase of the reviews on a merged pull request from a well known package in the field.
  e.g. `astropy`_, `sunpy`_, `plasmapy`_.
  
.. _`astropy`: https://github.com/astropy/astropy
.. _`sunpy`: https://github.com/sunpy/sunpy
.. _`plasmapy`: https://github.com/PlasmaPy/PlasmaPy


.. _standards:

Standards
^^^^^^^^^

In research, the quality of our code is vital to enable the understanding and reproducibility of our work.
The scope of standards in programming is broad and ranges from small notes in inline comments, to vast documentation websites.

However, it is not always clear how strict we need to be with our projects.
For instance, the standards required for a publication differ for what goes into a Python package, and both differ again from a larger-scale pipeline.

*Questions to guide your research:*

- What is PEP 8, why is the styling of my code important?
- How can I make my code projects cite-able?
- What tools exist to make it easier to reproduce my work?
- What are modern journal requirements for code supporting a publication?

A code club on this topic may include the showcase of examples of code repositories for a package, a publication, and a pipeline, and compare the differences.

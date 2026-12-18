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

    .. grid-item-card::  Source Control
        :link: source-control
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


.. _source-control:

Source Control
^^^^^^^^^^^^^^

Source control is a foundational practice for tracking how your code changes over time, collaborating safely with others and sharing work openly without losing history.
In scientific research, software reliability directly affects whether results can be reproduced, audited and trusted. Especially where code is used in operational environments. Furthermore, clean source control ensures that code can be easily updated and upgraded.

*Questions to guide your research:*

- Why version control (such as Git) beats syncing folders on OneDrive or emailing archives.
- How collaborative workflows handle branching, merging and resolving conflicts.
- How source control supports open-source sharing, citation/dissemination and reviewable comments.

A code club on this topic may include:

- A before and after comparison showing how a shared cloud storage workflow breaks down (duplicate files, unclear edits, lost history) versus a simple Git branch-and-merge.

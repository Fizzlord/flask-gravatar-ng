================
 Flask Gravatar
================

.. image:: https://github.com/Fizzlord/flask-gravatar-ng/actions/workflows/tests.yml/badge.svg
        :target: https://github.com/Fizzlord/flask-gravatar-ng/actions

.. image:: https://img.shields.io/pypi/v/flask-gravatar-ng.svg
        :target: https://pypi.org/project/flask-gravatar-ng/

.. image:: https://img.shields.io/pypi/pyversions/flask-gravatar-ng.svg
        :target: https://pypi.org/project/flask-gravatar-ng/

.. image:: https://img.shields.io/github/license/Fizzlord/flask-gravatar-ng.svg
        :target: https://github.com/Fizzlord/flask-gravatar-ng/blob/master/LICENSE

.. note::

   This is a maintained fork of `Flask-Gravatar
   <https://github.com/zzzsochi/Flask-Gravatar>`_ by Alexander Zelenyak,
   updated to work with Flask 3.x and Python 3.9 - 3.14.
   The original project has not been updated since 2018.
   The import name is unchanged: ``from flask_gravatar import Gravatar``.

Installation
============

.. code-block:: console

   pip install flask-gravatar-ng

About
=====

This is a small and simple integration of `gravatar`_ into `flask`_.

.. _flask: https://flask.palletsprojects.com
.. _gravatar: https://gravatar.com

Documentation
=============

Initialize with your Flask application and default parameters: ::

    gravatar = Gravatar(app,
                        size=100,
                        rating='g',
                        default='retro',
                        force_default=False,
                        use_ssl=False,
                        base_url=None)

Then in your template: ::

    {{ 'user@example.com' | gravatar }}

Bigger and adult: ::

    {{ 'user@example.com' | gravatar(size=200, rating='x') }}

Parameters
----------

All parameters are described in the `gravatar documentation`_.

.. _gravatar documentation: https://docs.gravatar.com/

Testing
=======

Install the test dependencies and run the suite: ::

    pip install -e ".[tests]"
    python -m pytest

Changelog and license
=====================

See `CHANGES.rst <https://github.com/Fizzlord/flask-gravatar-ng/blob/master/CHANGES.rst>`_.
Released under the Revised BSD License; see ``LICENSE``.
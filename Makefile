.PHONY: install run test

install:
\tpip install -e .

run:
\tpython -m ars.cli --q "$(q)"

test:
\tpytest -q

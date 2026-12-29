.PHONY: test
# Run the tests of the program
test:
	python3 -m unittest discover --start-directory tests --top-level-directory .

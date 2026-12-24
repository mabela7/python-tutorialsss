# Python Tutorials

A practical, beginner-friendly Python course made of **20 separate runnable files**.

## How to use

1. Open a tutorial file.
2. Read the explanation at the top.
3. Run it with `python filename.py`.
4. Change the examples and complete the experiments and checks at the bottom.
5. Learn **two concepts at a time**. Work through the files in order.

## Tutorials

| # | File | Two main ideas |
|---|---|---|
| 01 | [Variables and types](tutorials/01_variables_and_types.py) | Variables; basic data types |
| 02 | [Numbers and operators](tutorials/02_numbers_and_operators.py) | Arithmetic; comparisons |
| 03 | [Strings and formatting](tutorials/03_strings_and_formatting.py) | String operations; f-strings |
| 04 | [Input and conversion](tutorials/04_input_and_conversion.py) | User input; type conversion |
| 05 | [Conditions](tutorials/05_conditions.py) | if/elif/else; logical operators |
| 06 | [Loops](tutorials/06_loops.py) | for loops; while and loop control |
| 07 | [Lists](tutorials/07_lists.py) | Indexing/slicing; modifying and iterating |
| 08 | [Tuples and sets](tutorials/08_tuples_and_sets.py) | Immutable tuples; unique-value sets |
| 09 | [Dictionaries](tutorials/09_dictionaries.py) | Key-value pairs; lookup and iteration |
| 10 | [Functions](tutorials/10_functions.py) | Defining/calling; parameters and returns |
| 11 | [Scope and mutability](tutorials/11_scope_and_mutability.py) | Local/global scope; mutable/immutable values |
| 12 | [Errors and debugging](tutorials/12_errors_and_debugging.py) | Error types; try/except |
| 13 | [File handling](tutorials/13_file_handling.py) | Reading/writing; context managers |
| 14 | [JSON](tutorials/14_json.py) | Serialization; parsing |
| 15 | [Modules](tutorials/15_modules.py) | Imports; your own modules |
| 16 | [NumPy arrays](tutorials/16_numpy_arrays.py) | Array shape/indexing; vectorized math |
| 17 | [Matplotlib 2D](tutorials/17_matplotlib_2d.py) | Line plots; labels and image export |
| 18 | [Matplotlib 3D](tutorials/18_matplotlib_3d.py) | 3D axes; curves and surfaces |
| 19 | [Image to array](tutorials/19_image_to_array.py) | Pixels as arrays; reconstructing images |
| 20 | [Mini data report](tutorials/20_mini_data_report.py) | Dataset summaries; visualization and export |

## Dependencies

The early tutorials use only the Python standard library. Install the scientific packages when you reach those lessons:

```bash
python -m pip install numpy matplotlib pillow
```

Some mobile/headless environments do not have a graphical display. In that case, use the saved PNG files (for example, `distance_plot.png`) instead of relying on a plot window.

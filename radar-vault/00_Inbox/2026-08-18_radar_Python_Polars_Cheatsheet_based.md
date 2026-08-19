---
type: rss-capture
created: 2026-08-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://opensource.posit.co/resources/cheatsheets/polars/
published: "Tue, 18 Aug 2026 13:38:23 +0000"
---

# Python Polars Cheatsheet (based on our O'Reilly book)

> Nguồn: https://opensource.posit.co/resources/cheatsheets/polars/ · 📅 Tue, 18 Aug 2026 13:38:23 +0000

Resources Great Tables plotnine 
 | Python 
 
 Python Polars: The Definitive Cheatsheet 
 Quick reference guide for transforming, analyzing, and visualizing data with Python Polars 
 
 
 Jeroen Janssens , Thijs Nieuwdorp 
 
 
 
 
 
 
 
 
 Download PDF 
 
 Polars is a library for transforming, analyzing, and visualizing data with a fast
and expressive DataFrame API.
It was first released by Ritchie Vink in 2020. 
 Install Polars with all of its optional dependencies from the terminal: 
 uv pip install "polars[all]" 
 
 Import Polars in Python, and confirm which versions of Polars and its
dependencies you have installed: 
 import polars as pl pl . show_versions () 
 
 Polars queries typically read data, transform it, and write the result back out.
A complete query is often a single chain of method calls: 
 fruit = pl . read_csv ( "fruit.csv" ) fruit . filter ( ( pl . col ( "weight" ) > 1000 ) & pl . col ( "is_round" ) ) . write_parquet ( "fruit.parquet" ) 
 
 Throughout this cheatsheet, df is a DataFrame , lf is a LazyFrame , o is a
second DataFrame to combine with df , and e stands for any expression.
So e.abs() means “call .abs() on an expression”, as in pl.col("x").abs() . 
 Data Structures # 
 Polars stores all of its data in either a Series or a DataFrame. 
 Structure Description 
 Series One-dimensional. Holds a sequence of values of the same data type. 
 DataFrame Two-dimensional. Has rows and columns. One or more Series, all of the same length. 
 LazyFrame Resembles a DataFrame but holds no data. A blueprint for generating a DataFrame. 
 Unlike pandas, Polars DataFrames do not have a row index, and the API favors
immutability and method chaining over in-place modifications. 
 Create a Series by passing a name and a sequence of values: 
 series = pl . Series ( "sales" , [ 150.00 , 300.00 , 250.00 ]) 
 
 
 Create a DataFrame from a dictionary of columns, where each value is a Series
or a plain Python sequence.
You can also use any of the pl.read_*() functions to create one from a file: 
 df = pl . DataFrame ({ "sales" : series , "id" : [ 41 , 42 , 43 ] }) 
 
 
 Because there is no row index, add one explicitly as a column when you need it: 
 df . with_row_index ( "id" ) 
 
 
 Turn a DataFrame into a LazyFrame.
Alternatively, start from a LazyFrame directly with any of the pl.scan_*() functions: 
 lf = df . lazy () 
 
 
 Eager and Lazy APIs # 
 The eager API executes immediately, whereas the lazy API builds an optimized query
plan first.
The optimizer automatically applies predicate pushdown (filtering as early as
possible) and projection pushdown (dropping columns that are never used). 
 You move between the two representations with .lazy() and .collect() : .lazy() turns a DataFrame into a LazyFrame, and .collect() executes a LazyFrame and gives
you a DataFrame back. 
 Turn a DataFrame into a LazyFrame, and execute a LazyFrame to get a DataFrame: 
 lf = df . lazy () df = lf . collect () 
 
 
 Use the streaming engine to process data out-of-core, so that datasets larger
than memory can still be handled: 
 lf . collect ( engine = "streaming" ) 
 
 
 Print the optimized query plan as text, or visualize it as a graph, to see what
the optimizer decided to do: 
 lf . explain () lf . show_graph () 
 
 
 Execute the query and return per-node timings, which tells you where the time
actually goes: 
 lf . profile () 
 
 
 Data Types # 
 Polars implements most of the Apache Arrow memory specification, which is an
efficient columnar format for flat and hierarchical data. 
 Group Type Notes 
 Numeric Decimal 128 bits, precision, scale 
 Float32 Ranges ±3.4×10³⁸ 
 Float64 Ranges ±1.8×10³⁰⁸ 
 Int8 Ranges ±128 
 Int16 Ranges ±32,768 
 Int32 Ranges ±2.1×10⁹ 
 Int64 Ranges ±9.2×10¹⁸ 
 Int128 Ranges ±3.4×10³⁸ 
 UInt8 Ranges 0–255 
 UInt16 Ranges 0–65,535 
 UInt32 Ranges 0–4.3×10⁹ 
 UInt64 Ranges 0–1.8×10¹⁹ 
 Temporal Date Days since Unix epoch 
 Datetime Microseconds since epoch 
 Duration Time duration / delta 
 Time Time of day 
 Nested Array Fixed-length sequence 
 List Variable-length sequence 
 Struct Multiple fields with names 
 String String UTF-8 text, variable length 
 Categorical Dict of Strings 
 Enum Fixed dict of Strings 
 Other Boolean True / False 
 Binary Raw bytes 
 Null Represents Null / None 
 Inspecting Types # 
 Get a dictionary of column names and data types, or just the list of data types: 
 df . schema df . dtypes 
 
 
 Print one row per column, including data types, which is useful for wide
DataFrames where printing the DataFrame itself is unreadable: 
 df . glimpse () 
 
 
 Compute per-column summary statistics, including the number of nulls: 
 df . describe () 
 
 
 Report the in-memory size of the DataFrame in the unit you ask for: 
 df . estimated_size ( "mb" ) 
 
 
 Casting # 
 Cast a column to another data type.
By default the cast is strict, so a value that does not fit raises an error: 
 df . select ( pl . col ( "id" ) . cast ( pl . UInt64 )) 
 
 
 Pass strict=False to cast without raising.
Values that overflow the target type become nulls instead: 
 df . select ( pl . col ( "id" ) . cast ( pl . Int8 , strict = False )) 
 
 
 Reading and Writing Data # 
 Polars has four families of input and output functions, and which one you want
depends on whether you are working eagerly or lazily: 
 read_*() reads data into a DataFrame. 
 scan_*() creates a LazyFrame, deferring the actual reading until you collect. 
 write_*() writes a DataFrame to disk or to cloud storage. 
 sink_*() streams data to disk or to cloud storage without holding it all in
memory. 
 Not every format supports all four operations: 
 Format read scan write sink 
 Avro ✓ ✓ 
 Clipboard ✓ ✓ 
 CSV ✓ ✓ ✓ ✓ 
 Database ✓ ✓ 
 Delta Lake ✓ ✓ ✓ ✓ 
 Excel / ODS ✓ ✓ 
 Iceberg ✓ ✓ ✓ 
 IPC / Feather ✓ ✓ ✓ ✓ 
 JSON ✓ ✓ 
 NDJSON ✓ ✓ ✓ ✓ 
 Parquet ✓ ✓ ✓ ✓ 
 PyArrow Dataset ✓ 
 Keyword arguments that many of these functions accept include schema_overrides , n_rows , row_index_name , storage_options , and compression . 
 Scan files in cloud storage by passing a URI with a glob pattern, and use storage_options to supply credentials and region settings: 
 pl . scan_parquet ( "s3://bucket/*.parquet" , storage_options = { "aws_region" : "us-east-2" } ) 
 
 
 Stream a query straight to a partitioned Parquet dataset, writing one directory
per distinct value of the key column: 
 lf . sink_parquet ( pl . PartitionBy ( "out/" , key = "x" )) 
 
 
 Transforming Data # 
 Selecting Columns # 
 Keep columns based on their name, data type, or position. 
 Select columns by name: 
 df . select ( "a" , "b" ) 
 
 
 Select the result of an expression, so that you can transform columns on their
way out: 
 df . select ( pl . col ( "x" ) * 2 ) 
 
 
 Give the result of an expression a name by using a keyword argument, which
produces a new column: 
 df . select ( doubled = pl . col ( "x" ) * 2 ) 
 
 
 Select columns whose names match a regular expression.
The pattern must start with ^ and end with $ : 
 df . select ( pl . col ( "^.*_color$" )) 
 
 
 Select every column: 
 df . select ( pl . all ()) 
 
 
 Use column selectors for more flexibility.
They can be combined using the set operators | , & , - , ^ , and ~ . 
 Import the selectors module, then select columns by data type or by name
pattern.
See also cs.string() , cs.contains() , and cs.first() : 
 import polars.selectors as cs df . select ( cs . numeric ()) df . select ( cs . starts_with ( "val" )) 
 
 
 Drop columns instead of keeping them.
Pass strict=False so that names which do not exist are ignored rather than
raising an error: 
 df . drop ( "a" , "y" , strict = False ) 
 
 
 Creating Columns # 
 New columns are added to the right of the existing ones. 
 Add a new column computed from an expression, naming it with a keyword
argument: 
 df . with_columns ( new = pl . col ( "a" ) + 1 ) 
 
 
 Replace an existing column by producing an expression with the same name.
Here, nulls in column a are replaced with zeros: 
 df . with_columns ( pl . col ( "a" ) . fill_null ( 0 )) 
 
 
 Add a column with the same literal value in every row: 
 df . with_columns ( ones = pl . lit ( 1 )) 
 
 
 Add a column of row indices.
Use offset to start counting somewhere other than zero: 
 df . with_row_index ( name = "id" , offset = 1 ) 
 
 
 Filtering Rows # 
 Keep rows according to the values in one or more columns or expressions. 
 Filter on an existing boolean column by passing its name: 
 df . filter ( "valid" ) 
 
 
 Filter with a single expression: 
 df . filter ( pl . col ( "x" ) > 5 ) 
 
 
 Pass multiple expressions to combine them with a logical AND.
You can also write the AND explicitly with & , in which case each comparison
needs its own parentheses: 
 df . filter ( pl . col ( "valid" ), pl . col ( "x" ) > 5 ) df . filter ( pl . col ( "valid" ) & ( pl . col ( "x" ) > 5 )) 
 
 
 Use | for a logical OR: 
 df . filter ( pl . col ( "valid" ) | ( pl . col ( "x" ) > 5 )) 
 
 
 Filter with keyword-argument constraints, which is shorthand for testing
equality and combining the results with AND: 
 df . filter ( valid = True , x = 5 ) 
 
 
 Keep only rows without any missing values, or restrict the check to specific
columns: 
 df . drop_nulls () df . drop_nulls ( "x" ) 
 
 
 Remove duplicate rows.
Use subset to decide which columns define a duplicate, and keep to choose
which of the duplicates survives: 
 df . unique ( subset = [ "x" ], keep = "first" ) 
 
 
 Slicing and Sampling Rows # 
 Keep rows based on their position. 
 Keep the first rows, or the last rows.
Both default to five: 
 df . head () df . tail ( 10 ) 
 
 
 Keep a contiguous slice by giving an offset and a length.
This keeps the third row through the seventh: 
 df . slice ( 2 , 5 ) 
 
 
 Keep every n th row: 
 df . gather_every ( 2 ) 
 
 
 Take a random sample of rows.
Use with_replacement=True to allow the same row to be drawn more than once,
or fraction to sample a proportion instead of a fixed number: 
 df . sample ( 10 ) df . sample ( 10 , with_replacement = True ) df . sample ( fraction = 0.2 ) 
 
 
 Sorting Rows # 
 Reorder rows according to the values in one or more columns or expressions. 
 Sort by a single column, ascending by default, or by multiple columns in
sequence: 
 df . sort ( "x" ) df . sort ( "x" , "y" ) 
 
 
 Move nulls to the end rather than the beginning: 
 df . sort ( "x" , nulls_last = True ) 
 
 
 Reverse the order.
When sorting by several columns, pass a list of booleans to set the direction
per column: 
 df . sort ( "x" , descending = True ) df . sort ( "x" , "y" , descending = [ False , True ]) 
 
 
 Sort by the result of an expression rather than by a column, such as a computed
ratio or the length of a list: 
 df . sort ( pl . col ( "x" ) / pl . col ( "y" )) df . sort ( pl . col ( "l" ) . list . len ()) 
 
 
 Keep only the k largest or smallest rows according to a column, which is
cheaper than sorting everything and then slicing: 
 df . top_k ( 5 , by = "score" ) df . bottom_k ( 5 , by = "score" ) 
 
 
 Reshaping # 
 Go from wide to long and back again. 
 Make a DataFrame longer by turning the values of one or more columns into rows,
keeping index columns as identifiers: 
 df . unpivot ( on = [ "c" ], index = "id" ) 
 
 
 Make a DataFrame wider by turning the values of a column into new columns.
If the combination of on and index is not unique, supply an aggregate_function to decide how to combine the collisions: 
 df . pivot ( on = "c" , index = "id" , values = "x" ) df . pivot ( on = "c" , index = "id" , values = "x" , aggregate_function = "sum" ) 
 
 
 Expand a list column so that each element gets its own row, repeating the other
columns: 
 df . explode ( "l" ) 
 
 
 Expand a struct column so that each field becomes its own column: 
 df . unnest ( "s" ) 
 
 
 Swap rows and columns.
Use include_header=True to keep the original column names as a column: 
 df . transpose ( include_header = True ) 
 
 
 Split a DataFrame into a list of smaller DataFrames, one per distinct value of
the given column: 
 df . partition_by ( "group" ) 
 
 
 Summarizing and Aggregating # 
 Split. Apply. Combine. 
 Split a DataFrame into groups by one or more columns.
This gives you a GroupBy object that you then aggregate: 
 dfg = df . group_by ( "x" ) dfg = df . group_by ( "x" , "y" ) 
 
 
 Apply a ready-made summary to every group.
Count the rows per group, take the first rows of each group, or compute the
mean of every column per group: 
 dfg . len () dfg . head ( 2 ) dfg . mean () 
 
 
 Apply your own function to each group when no built-in aggregation fits: 
 dfg . map_groups ( ... ) 
 
 
 Use agg() for full control over the aggregation.
Passing an expression without an aggregating method collects the values into a
list, and naming the result with a keyword argument gives the new column a
sensible name: 
 dfg . agg ( ... ) dfg . agg ( pl . col ( "y" )) dfg . agg ( avg = pl . col ( "y" ) . mean ()) 
 
 
 Use a window expression with over() to add an aggregation as a new column on
the original DataFrame, without collapsing the rows: 
 df . with_columns ( avg = pl . col ( "y" ) . mean () . over ( "x" )) 
 
 
 Group by a time value or an index instead of by a category. group_by_dynamic() creates windows of a fixed duration, and group_by adds
a regular grouping on top: 
 df . group_by_dynamic ( "timestamp" , every = "1h" , group_by = "store" ) 
 
 
 Use rolling() for a window that moves with every row rather than in fixed
steps.
This computes a seven-day rolling sum of sales per store: 
 df . rolling ( index_column = "date" , period = "7d" , group_by = "store" ) . agg ( pl . col ( "sales" ) . sum () ) 
 
 
 Create the rows that are missing from a regular time series, so that every
interval is represented: 
 df . upsample ( time_column = "date" , every = "1d" , group_by = "store" , maintain_order = True ) 
 
 
 Aggregate across columns rather than down them.
The horizontal functions combine several columns within each row: 
 df . select ( pl . sum_horizontal ( cs . numeric ())) df . select ( pl . any_horizontal ( cs . boolean ())) 
 
 
 Joining and Concatenating # 
 Combine multiple DataFrames into one. 
 Join two DataFrames on a shared key.
The default is an inner join, which keeps only the rows that match on both
sides: 
 df . join ( o , on = "key" ) 
 
 
 Use how to choose a different join strategy.
A left join keeps every row of df : 
 df . join ( o , on = "key" , how = "left" ) 
 
 
 When the key has a different name in each DataFrame, name both sides
explicitly: 
 df . join ( o , left_on = "a" , right_on = "b" ) 
 
 
 A full outer join keeps all rows from both sides.
Add coalesce=True to merge the two key columns into one: 
 df . join ( o , on = "key" , how = "full" , coalesce = True ) 
 
 
 Filtering joins return columns from df only, and use o purely as a filter.
A semi join keeps the rows of df that have a match, and an anti join keeps
the rows that do not: 
 df . join ( o , on = "key" , how = "semi" ) df . join ( o , on = "key" , how = "anti" ) 
 
 
 A cross j

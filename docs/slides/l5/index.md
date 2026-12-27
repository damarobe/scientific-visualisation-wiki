# Lecture 5 slide edition

[Return to chapter](../../lectures/l5.md). Select a transcription to inspect or open a figure at full resolution. OCR and graphical notation require comparison with the source image.

## Slide 1 {#slide-1}

<a href="001.webp"><img loading="lazy" src="001.webp" width="1152" alt="Lecture 5, slide 1: Visualization of Big Data"></a>

<details><summary>PDF text</summary><pre class="source">Visualization of Big Data

           Scientific Visualization

               Robertas Damaševičius,
             robertas.damasevicius@ktu.lt</pre></details>

## Slide 2 {#slide-2}

<a href="002.webp"><img loading="lazy" src="002.webp" width="1152" alt="Lecture 5, slide 2: • Data sets that are"></a>

<details><summary>PDF text</summary><pre class="source">• Data sets that are
    • too large or
    • complex
• to be processed by traditional data-
 processing applications
• “Does not fit in a memory”
    • Size beyond the ability of commonly
     used tools to capture, curate, manage,
    and process data within a tolerable
     elapsed time
• Exact definition depends upon
  capabilities of users and their tools</pre></details>

## Slide 3 {#slide-3}

<a href="003.webp"><img loading="lazy" src="003.webp" width="1152" alt="Lecture 5, slide 3: Main"></a>

<details><summary>PDF text</summary><pre class="source">Main
characteristics: 4Vs

• Volume
     • Quantity (scale) of data
• Variety
     • type and nature of data: text,
      images, audio, video, …
• Velocity
     • Speed at which the data is
      generated and processed
     • often available in real-time.
     • produced more continually.
• Veracity
     • Data quality and data value.</pre></details>

## Slide 4 {#slide-4}

<a href="004.webp"><img loading="lazy" src="004.webp" width="1152" alt="Lecture 5, slide 4: What is Big Data"></a>

<details><summary>PDF text</summary><pre class="source">What is Big Data
Visualization?




• Transforms high-volume, high-velocity,
  and complex datasets into graphical
  formats to reveal patterns, trends, and
  anomalies
• Presentats big data a graphical format
  that makes it easy to understand and
  interpret, enabling decision makers to
  explore datasets
• A defining feature of Big Data
  visualization is scale.
     • vast amounts of data that would
      take years for a human to read, let
      alone understand.</pre></details>

## Slide 5 {#slide-5}

<a href="005.webp"><img loading="lazy" src="005.webp" width="1152" alt="Lecture 5, slide 5: Characteristics of big data"></a>

<details><summary>PDF text</summary><pre class="source">Characteristics of big data
for visualization: 4Ds


• High-Dimensionality: dimensionality reduction or
  multivariate plots to summarize complex
  relationships.
• High-Density: avoid overplotting and reveal
  underlying patterns in dense regions.
• High-Diversity: heterogeneous data types (e.g., text,
  images, numerical values) and multiple data formats.
• High-Dynamics: streaming data arriving in real-time
  which requires animation to chow changes</pre></details>

## Slide 6 {#slide-6}

<a href="006.webp"><img loading="lazy" src="006.webp" width="1152" alt="Lecture 5, slide 6: Human Limitations in Big Data"></a>

<details><summary>PDF text</summary><pre class="source">Human Limitations in Big Data
  Visualization



Short-term Memory Limitations
• Humans can retain 7±2 items in short-term memory (Miller, 1956).

Information Saturation
• Information fatigue when figure has &gt; 500-1000 individual data points.
• When &gt; 10 colors are used, misclassification can exceed 30%.

Spatial Resolution
• Human eye can distinguish up to 300 ppi at 10-12 inches.
• Data points impossible to separate when plotted &lt; 0.5 mm apart.

Pattern Recognition Time
• Recognizing patterns in visualizations with 3+ dimensions can take 2-3
  times longer than analyzing a 2D chart.</pre></details>

## Slide 7 {#slide-7}

<a href="007.webp"><img loading="lazy" src="007.webp" width="1152" alt="Lecture 5, slide 7: Technological Limitations"></a>

<details><summary>PDF text</summary><pre class="source">Technological Limitations
 in Big Data Visualization




1. Display Resolution
• Resolution (e.g., 1920x1080 for Full HD, 3840x2160 for 4K)
   limits number of distinct data points that can be rendered.

2. Processing Power
• Requires significant GPU and CPU resources. Most personal
  computers cannot handle without lagging or crashing.

3. Screen Size and Interaction
• Physical size of monitors limits the amount of information
  that can be displayed without cluttering the interface.

4. Software Constraints
•  Visualization tools are not optimized for massive datasets,
  leading to performance bottlenecks.</pre></details>

## Slide 8 {#slide-8}

<a href="008.webp"><img loading="lazy" src="008.webp" width="1152" alt="Lecture 5, slide 8: Dense Data"></a>

<details><summary>PDF text</summary><pre class="source">Dense Data




High Concentration of Data Points:
• Data points are closely packed in certain regions, leading
  to high-density clusters.
Complex Relationships:
• Dense datasets are challenging to extract insights without
  advanced techniques.
Non-Uniform Distribution:
• Dense datasets often contain regions of high density
  coexisting with sparse regions, complicating traditional
  analytical approaches.</pre></details>

## Slide 9 {#slide-9}

<a href="009.webp"><img loading="lazy" src="009.webp" width="1152" alt="Lecture 5, slide 9: Handling Dense Data"></a>

<details><summary>PDF text</summary><pre class="source">Handling Dense Data




• Overplotting in Visualizations: Dense datasets
  lead to overlapping data points in scatter plots,
  making patterns hard to discern.
• Storage and Computation: Dense datasets
  require efficient storage and processing techniques
  to handle their size and complexity.
• Noise and Redundancy: High data density make
   it harder to distinguish meaningful patterns from
  irrelevant information.</pre></details>

## Slide 10 {#slide-10}

<a href="010.webp"><img loading="lazy" src="010.webp" width="1152" alt="Lecture 5, slide 10: High-Diversity"></a>

<details><summary>PDF text</summary><pre class="source">High-Diversity

• Definition: variety of data types, formats, and structures
  within a dataset.
• Relevance:
     •  Structured (e.g., databases), semi-structured (e.g.,
      JSON, XML), and unstructured data (e.g., images,
       text, video).
     • Complexity of big data analytics and visualization.
• Challenges:
     • Combining and visualizing heterogeneous data types
        (e.g., numerical data alongside text or images).
• Solutions:
     •  Hybrid visualizations (e.g., combining bar charts with
       text annotations or image thumbnails).</pre></details>

## Slide 11 {#slide-11}

<a href="011.webp"><img loading="lazy" src="011.webp" width="1152" alt="Lecture 5, slide 11: High-Dynamics"></a>

<details><summary>PDF text</summary><pre class="source">High-Dynamics



• Temporal and evolving nature of big data, where data
  points change over time or are continuously generated.
• Challenges:
     •  Real-time visualization of continuously incoming
       data.
     •  Capturing trends and patterns that evolve over time.
• Solutions:
     •  Streaming visualizations that update dynamically
         (e.g., live dashboards, temporal heatmaps).
     •  Animation-based techniques to show rapid changes
      over time.</pre></details>

## Slide 12 {#slide-12}

<a href="012.webp"><img loading="lazy" src="012.webp" width="1152" alt="Lecture 5, slide 12: Computing Model of Big Data"></a>

<details><summary>PDF text</summary><pre class="source">Computing Model of Big Data




                           (n is very large)                                                             Aggregation

                                   Mean
                          Data



                                                Parity
             Computer
              Program



    Query a few
    data items        Approximation of</pre></details>

## Slide 13 {#slide-13}

<a href="013.webp"><img loading="lazy" src="013.webp" width="1152" alt="Lecture 5, slide 13: STEPS OF BIG DATA PROCESSING"></a>

<details><summary>OCR · check against figure</summary><pre class="source">STEPS OF BIG DATA PROCESSING

| Dat coteton

= Eh A

* Cleansing

* Accuracy

* Transformation

+ Scalability

+ Descriptive Analytics

* Clarity

+ Completeness

* Deduplication

+ Redundancy

+ Predictive Analytics

+ Interactivity

+ Real-time Data

* Normalization

+ Data Retrieval

+ Prescriptive Analytics —

* Relevance

7

D&gt; GD

GD Gi»</pre></details>

## Slide 14 {#slide-14}

<a href="014.webp"><img loading="lazy" src="014.webp" width="1152" alt="Lecture 5, slide 14: • Stage 1: select variables"></a>

<details><summary>PDF text</summary><pre class="source">• Stage 1: select variables
  (columns) to project onto the
  screen
• Data often filtered at this
  stage</pre></details>

## Slide 15 {#slide-15}

<a href="015.webp"><img loading="lazy" src="015.webp" width="1152" alt="Lecture 5, slide 15: • Stage 2: Aggregate data into a fixed set of binsVisualization"></a>

<details><summary>PDF text</summary><pre class="source">• Stage 2: Aggregate data into a fixed set of binsVisualization
                                            • • Each bin yields one or more scalars (total count,
                                mean, std.dev., etc.)workflow</pre></details>

## Slide 16 {#slide-16}

<a href="016.webp"><img loading="lazy" src="016.webp" width="1152" alt="Lecture 5, slide 16: • Stage 3: Transform data using one or more transferVisualization"></a>

<details><summary>PDF text</summary><pre class="source">• Stage 3: Transform data using one or more transferVisualization
                                        functions, culminating in a function that yields a
                                            visible imageworkflow</pre></details>

## Slide 17 {#slide-17}

<a href="017.webp"><img loading="lazy" src="017.webp" width="1152" alt="Lecture 5, slide 17: LOD (Level of Detail)"></a>

<details><summary>PDF text</summary><pre class="source">LOD (Level of Detail)





Zooming
• Dynamically adjusts the amount
  of data shown based on zoom
  level or user interaction.
• Example: Geospatial tools like
  Google Maps display aggregated
  data at higher zoom levels.</pre></details>

## Slide 18 {#slide-18}

<a href="018.webp"><img loading="lazy" src="018.webp" width="1152" alt="Lecture 5, slide 18: Random Sampling for"></a>

<details><summary>PDF text</summary><pre class="source">Random Sampling for
 Big Data Visualization



Selecting a representative subset of data points
from large datasets to reduce complexity

Advantages:
• Eliminates overplotting and visual clutter
• Lowers computational load, enabling faster
  rendering and interaction.
• Retains key patterns and distributions
•  Facilitates exploratory analysis by focusing on a
  manageable data portion.




                                                                                        18</pre></details>

## Slide 19 {#slide-19}

<a href="019.webp"><img loading="lazy" src="019.webp" width="1152" alt="Lecture 5, slide 19: Clustering for Visualization"></a>

<details><summary>PDF text</summary><pre class="source">Clustering for Visualization


Simplification:
• Group similar data points into representative clusters, reducing the
  number of individual elements to visualize.
• Helps represent billions of data points as a limited number of
  clusters, each with distinct characteristics.
Pattern Discovery:
• Highlight hidden patterns and structures in the data.
• Identify trends, anomalies, or group-specific behaviors.
Improved Interpretability:
• Visualizing clusters instead of raw data makes complex datasets
  easier to comprehend.
• Each cluster can be summarized and visualized using centroids,
  densities, or representative samples.</pre></details>

## Slide 20 {#slide-20}

<a href="020.webp"><img loading="lazy" src="020.webp" width="1152" alt="Lecture 5, slide 20: Data squashing"></a>

<details><summary>PDF text</summary><pre class="source">Data squashing


Data squashing: construction of artificial smaller
dataset with similar statistical characteristics

Steps:
• 1. data are binned,
• 2. statistics are computed on each bin, e.g.
 mean, variance/covariance.
• 3. statistics are used to generate a new sample
  in each bin to construct a reduced dataset with
  similar statistical properties</pre></details>

## Slide 21 {#slide-21}

<a href="021.webp"><img loading="lazy" src="021.webp" width="1152" alt="Lecture 5, slide 21: Data Binning"></a>

<details><summary>PDF text</summary><pre class="source">Data Binning



• Groups data into predefined intervals or &quot;bins,&quot;
collapsing and condensing for meaningful visualization.
• Makes big data easier to interpret by reducing detail.
• Collapses billions of data points into intuitive groupings.
Applications:
• Time Aggregation: Group data by broader time intervals
(e.g., year instead of month).
• Box Plots: Use bins to summarize large datasets.
Benefits:
• Highlights trends/patterns without overwhelming detail.
• Retains key insights while reducing clutter.</pre></details>

## Slide 22 {#slide-22}

<a href="022.webp"><img loading="lazy" src="022.webp" width="1152" alt="Lecture 5, slide 22: Hexagonal Binning"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Hexagonal Binning

© Groups nearby points into

Raw scatter

hexagonal bins.

Hexagonal bins

Density

10°

© Each hexagon aggregates the

number of observations inside it.

10?

© Color intensity or shading

represents density.

yo

=&gt;

-1

Aggregate

into bins ~1

© Reduces overplotting while

10°

preserving spatial patterns.

-2

-2

© Useful for very large 2D scatter

datasets.

-3

-2

-3

1

2

10°

-3

-1

x

0

1

a

3

-3

-2

-1

x

0

Why hexagons?

» less directional bias than squares

Hexbin plots reveal hotspots and structure in dense point clouds.

» compact neighborhood structure</pre></details>

## Slide 23 {#slide-23}

<a href="023.webp"><img loading="lazy" src="023.webp" width="1152" alt="Lecture 5, slide 23: Data Squashing: Example"></a>

<details><summary>PDF text</summary><pre class="source">Data Squashing: Example



1.Original Dataset
    •1 million points
2.Squashed Dataset
    •Data squashed into 10, 100 and 1000 bins
     for each feature, reducing the dataset size.
   •Each point represents the mean of data
    points within a specific bin.
   •Squashed dataset preserves structure and
     statistical properties patterns while reducing
    computational complexity.
•Python: https://github.com/BioStatMatt/zucchini</pre></details>

## Slide 24 {#slide-24}

<a href="024.webp"><img loading="lazy" src="024.webp" width="1152" alt="Lecture 5, slide 24: Summary statistics"></a>

<details><summary>PDF text</summary><pre class="source">Summary statistics



Summarization:
• Condense data into a compact representation,
  summarizing mean, spread, and outliers.
Comparison:
• Compare distributions across multiple groups or
  categories for understanding big data patterns.
Outlier Detection:
• Highlighting outliers in big data applications.
Scalability:
• Interpretable even when representing very large
  datasets, making them suitable for visualizing.</pre></details>

## Slide 25 {#slide-25}

<a href="025.webp"><img loading="lazy" src="025.webp" width="1152" alt="Lecture 5, slide 25: Jiterring"></a>

<details><summary>PDF text</summary><pre class="source">Jiterring


• Jittering adds random noise to the x
  and/or y coordinates of data points.
• Displacement is small to retain general
  structure and trends but large enough
  to separate overlapping points.
• Jittering makes hidden data visible and
  allows to see true density or frequency
  of values.
• Jittering preserves overall trends and
  relationships in the data</pre></details>

## Slide 26 {#slide-26}

<a href="026.webp"><img loading="lazy" src="026.webp" width="1152" alt="Lecture 5, slide 26: Overplotting"></a>

<details><summary>PDF text</summary><pre class="source">Overplotting
    problem



• For a scatterplot, the order
  in which points are drawn is
  important
• The same distribution can
  look entirely different
  depending on plotting order
• Last data plotted overplots</pre></details>

## Slide 27 {#slide-27}

<a href="027.webp"><img loading="lazy" src="027.webp" width="1152" alt="Lecture 5, slide 27: Solution: Adding"></a>

<details><summary>PDF text</summary><pre class="source">Solution: Adding
  Transparency



• E.g. for alpha = 0.1, up to 10
  points can overlap before
  saturating the available
  brightness
• Now the order of plotting
  matters less
• After 10 points, first-plotted
  data still lost
• For 10, 20, or 2000 points
  overlapping will look identical</pre></details>

## Slide 28 {#slide-28}

<a href="028.webp"><img loading="lazy" src="028.webp" width="1152" alt="Lecture 5, slide 28: Density plot"></a>

<details><summary>PDF text</summary><pre class="source">Density plot



• Can use heatmap instead
  of scatter plot
• Avoids saturation by
  auto-ranging on bins
• Result independent of
  data size
• Two merged normal
  distributions look
  different at different
  binning</pre></details>

## Slide 29 {#slide-29}

<a href="029.webp"><img loading="lazy" src="029.webp" width="1152" alt="Lecture 5, slide 29: Scatter Plot"></a>

<details><summary>PDF text</summary><pre class="source">Scatter Plot
    Matrix


• Pairwise scatter plots of
  attributes on a single
  view, with multiple
  scatter plots arranged
  in matrix format
• Benefits for big data:
     • …
     • …
     • …</pre></details>

## Slide 30 {#slide-30}

<a href="030.webp"><img loading="lazy" src="030.webp" width="1152" alt="Lecture 5, slide 30: Pixmaps"></a>

<details><summary>PDF text</summary><pre class="source">Pixmaps



• Divide high-dim space into
  multiple subpanels according to
  dimensions.
• Each pane corresponds to one
  dimension.
• Circular pixmaps: pixels radially
  distributed from the center
  according to the correlation
  between data item
• Columnar pixmaps: arranged
  row-by-row or column-by-column
  based on a certain attribute.</pre></details>

## Slide 31 {#slide-31}

<a href="031.webp"><img loading="lazy" src="031.webp" width="1152" alt="Lecture 5, slide 31: Hierarchical Multiresolution Visualization"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Hierarchical Multiresolution Visualization

Organizes large datasets into

6 Overview

(2) Intermediate level

3] Fine detail

Level 3 — individual items

nested levels or groups.

Level 1 - coarse groups

Level 2 - subgroups

Documents

Shows an overview first, then

Papers

Documents

Media

reveals more detail as users

Drafts Final References

zoom or drill down.

2022 © 2023

‘Zoom

x 2001

ystem

in

a

in

Supports scalable exploration

Peer te

Tua

by combining overview and

| Papers

==

ae

il

Land

detail.

Alternative hierarchical representations

Useful for file systems,

taxonomies, geographic

All data

ta} Circle packing

CB) Radial hierarchy

33

regions, and multiscale

Media

networks.

Nested groups

Documents \\/

Tree structure

shown as circles,

shown radially,

with size encoding

with multiple

2-0

Core idea

quantity.

System

levels from center

2-0

@

to leaves.

Coarse summary at high level &gt;

ew

progressively finer detail at lower levels.

© oe</pre></details>

## Slide 32 {#slide-32}

<a href="032.webp"><img loading="lazy" src="032.webp" width="1152" alt="Lecture 5, slide 32: Sliding Windows"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Sliding Windows

Big Data Streaming Visualization

Window 3

@ Sliding windows process

Window 1

Window 2

Window 4

continuous data streams

using a fixed-size window

that moves forward over

eee

time.

Consecutive windows

t¢————_ &gt;&lt;&gt;!

Time

overlap, so each new

H

Window size

Step size

window reuses part of the

(e.g., 8 points)

(e.g., 4 points)

previous data.

\

Rolling average / anomaly score

Useful for rolling averages,

Window size = fixed interval

1.2

anomaly detection, trend

1.0

monitoring, and real-time

Step size = smaller than

window size

08

dashboards.

0.6

cotta taal

Overlap = shared data

Time

Key parameters: window

between windows

size and step size (stride).

| @ | Unlike tumbling windows, sliding windows overlap.</pre></details>

## Slide 33 {#slide-33}

<a href="033.webp"><img loading="lazy" src="033.webp" width="1152" alt="Lecture 5, slide 33: Space-Time Cube for dynamic geospatial data"></a>

<details><summary>PDF text</summary><pre class="source">Space-Time Cube for dynamic geospatial data



Data points represent measurements over space and time.
1.Spatial Dimensions (X, Y):
     • Represent the geographic or spatial location of data
      points.
2.Temporal Dimension (Z):
     • Represents time
3.Bins:
     • Aggregate data within specific spatial and temporal
       intervals.
4.Time Slices:
     • Data at a specific point in time.</pre></details>

## Slide 34 {#slide-34}

<a href="034.webp"><img loading="lazy" src="034.webp" width="1152" alt="Lecture 5, slide 34: Create Space Time Cube By Aggregating Points"></a>

<details><summary>PDF text</summary><pre class="source">Create Space Time Cube By Aggregating Points



Key Steps
• Input Data Points:
      • Collect individual spatial and temporal data points
• Aggregate Data:
      • Group data points into spatial bins for each time slice
      • Summarize within each bin
• Construct the Cube:
      • Stack temporal layers of aggregated data over spatial
       grid
Purpose
• Visualize changes in patterns over time and space.
•  Identify trends or anomalies in spatiotemporal data</pre></details>

## Slide 35 {#slide-35}

<a href="035.webp"><img loading="lazy" src="035.webp" width="1152" alt="Lecture 5, slide 35: Dask Arrays and DataFrames"></a>

<details><summary>PDF text</summary><pre class="source">Dask Arrays and DataFrames





• Dask: parallel computing framework for
  handling large datasets.
• Dask Arrays can handle data larger than
  memory by dividing data into manageable
  chunks and computing lazily (on-demand).
• Dask DataFrames extend pandas DataFrames
  to large datasets, splitting data across
  partitions while maintaining pandas API.</pre></details>

## Slide 36 {#slide-36}

<a href="036.webp"><img loading="lazy" src="036.webp" width="1152" alt="Lecture 5, slide 36: Big Data Visualization with Datashader"></a>

<details><summary>PDF text</summary><pre class="source">Big Data Visualization with Datashader

• Python library for visualizing massive datasets.
• Uses rasterization to project data onto a grid and
  aggregate points into clear visual representations.

• Stages to map from raw data into viewable images.
     • Projection – each record is projected into bins
     • Aggregation – reductions are computed for each bin,
     compressing large dataset into a much smaller
      aggregate array.
     • Transformation – aggregates are further processed,
      eventually creating an image.</pre></details>

## Slide 37 {#slide-37}

<a href="037.webp"><img loading="lazy" src="037.webp" width="1152" alt="Lecture 5, slide 37: Datashader: Example"></a>

<details><summary>PDF text</summary><pre class="source">Datashader: Example


•Example Use Case: visualizing over one billion
data points interactively.
    •Set up the environment with tools like Coiled.
    •Create distributed cluster and load data from
   S3 bucket.
    •Plot with Datashader &amp; Dask for efficient
    computation.</pre></details>

## Slide 38 {#slide-38}

<a href="038.webp"><img loading="lazy" src="038.webp" width="1152" alt="Lecture 5, slide 38: HoloViews"></a>

<details><summary>OCR · check against figure</summary><pre class="source">HoloViews

Interactive Visualization with HoloViews

e

Data structures that both contain

and visualize data.

1.5, bi 1.5

4: 0.75

Visualizations controlled via widgets

or via custom events in Python.

1s

_

|+

Annotations associated with each

De

15

4

element:

os

woe

© Type - declare the sort of data you

have before it can be visualized.

~

Dimensions — specify the abstract

space in which the data resides,

as

i

allowing axis labeling and indexing.

Group/Label — declare a meaningful

Hl

f-

aed

1s

7s

category and human-readable

description of the element, allowing

°

plot labeling.

Type

Dimensions

Group/Label

°

Declare a meaningful category and

Declare the sort of data you have

Specify the abstract space in which

before it can be visualized.

the data resides, allowing axis labeling

human-readable description of the element,

and indexing.

allowing plot labeling.

hv.Points(data,

)

hv.Points(data, kdims=[&quot;x&quot;, &quot;y&quot;])

hv.Points(data, kdins:

ost

label=&quot;Parameter Sweep&quot;, group=&quot;Simulation&quot;)

Native PDF text:
Holoviews</pre></details>

## Slide 39 {#slide-39}

<a href="039.webp"><img loading="lazy" src="039.webp" width="1152" alt="Lecture 5, slide 39: mmary: Process of Big"></a>

<details><summary>OCR · check against figure</summary><pre class="source">mmary: Process of Big

Visua

zation

Data Abstraction

Data Reduction

@ Raw Data

(Aggregate / Project)

(Subsample / Filter)

(4) Summary Visualization

.

a

=

on

eo .

Jes

one

»

a?

prs

Has

oe

‘

fe

ts

ory

Ane

7]

Aare

oN

on

ate

Aggregate

Project

‘Subsample

ind |

1. Data

2. Data abstraction

3. Data reduction

4. Summary visualization

Large collection of raw

Summarize data using

Minimize data using

Display the reduced and

data points.

aggregation or projection

subsampling or filtering to

abstracted data as an

into a lower-dimensional

focus on relevant data.

informative visualization.

representation.

Native PDF text:
Summary: process of big data visualization</pre></details>

## Slide 40 {#slide-40}

<a href="040.webp"><img loading="lazy" src="040.webp" width="1152" alt="Lecture 5, slide 40: Homework"></a>

<details><summary>PDF text</summary><pre class="source">Homework


Read papers:
• Cook et al. Data Visualization and Statistical Graphics in Big Data Analysis,
  https://www.annualreviews.org/content/journals/10.1146/annurev-statistics-041715-033420
• L. T. Mohammed, et al., &quot;Big Data Visualization: A Survey,“
  https://ieeexplore.ieee.org/abstract/document/9799819
Read educational tutorials and answer self-checking quiz on Moodle:
• Visualization of big data
• Level-of-Detail Visualization
• Overplotting: challenges and solutions
• Data squashing</pre></details>


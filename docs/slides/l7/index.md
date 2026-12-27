# Lecture 7 slide edition

[Return to chapter](../../lectures/l7.md). Select a transcription to inspect or open a figure at full resolution. OCR and graphical notation require comparison with the source image.

## Slide 1 {#slide-1}

<a href="001.webp"><img loading="lazy" src="001.webp" width="1152" alt="Lecture 7, slide 1: ®@ @"></a>

<details><summary>OCR · check against figure</summary><pre class="source">®@ @

Visualization of

Multivariate &amp;

Time Series Data

Native PDF text:
Visualization of
  Multivariate &amp;
Time Series Data</pre></details>

## Slide 2 {#slide-2}

<a href="002.webp"><img loading="lazy" src="002.webp" width="1152" alt="Lecture 7, slide 2: • Observations are made on more than one"></a>

<details><summary>PDF text</summary><pre class="source">• Observations are made on more than one
                                    variable
                                        • Multiple measurements (sources, sensors)
                                        • Multiple measured variables (features,
                                      characteristics)
                                            • Columns: d inputs / features / attributes
What is                            • Rows: N instances / observations /
                                measurements / examples
Multivariate
Data?                                            1      1            1                                        X   X   X                                                       1      2            d
                                          2      2            2 
                             X   X   X                                                      1      2            d                                                                             X =
                                                                                                         
                                                                                                    N
                                 X                                                N   X                                                                                                 N                                                       1                                                              2                                                                         d                                        X                                                          </pre></details>

## Slide 3 {#slide-3}

<a href="003.webp"><img loading="lazy" src="003.webp" width="1152" alt="Lecture 7, slide 3: High-Dimensional Data"></a>

<details><summary>PDF text</summary><pre class="source">High-Dimensional Data

Consists of numerous variables (dimensions) for each
observation.
1.Dimensionality Overload:
     • Human perception is limited to 2D or 3D space, making it
        difficult to visualize datasets with more than 3 variables.
     • Hides relationships or patterns in combined interaction of
       variables, which may not be evident in lower dimensions.
2.Overplotting:
     • With many data points and dimensions, visualizations
     become cluttered, reducing interpretability and obscuring
       patterns.
3.Computational Complexity:
     • Processing and visualizing is resource-intensive, especially
       for large-scale datasets.
4.Interpretability:
     • Challenging to communicate insights from complex multi-
      dimensional plots to non-technical audiences.</pre></details>

## Slide 4 {#slide-4}

<a href="004.webp"><img loading="lazy" src="004.webp" width="1152" alt="Lecture 7, slide 4: DATA matrix"></a>

<details><summary>PDF text</summary><pre class="source">DATA matrix
                                  • p variables for each of n samples
                                                                 p variables                               (observations)

                             Rectangular matrixTwo forms        •                                       • n rows and p columns                                                                                                                                                                                                                           samples
                               nof data
                       ASSOCIATION matrix
                                                                 p variablesmatrix                  • Distance, similarity or
                                  dissimilarity
                                  • Between every pair of variables
                             or every pair of samples                                                                                                                                                                                                                                                                                         variables    Lower
                               p                                  • Symmetric square matrix                           Triangle
                                       • n-by-n - between samples
                                       • p-by-p - between variables





                                                                                                                                     4</pre></details>

## Slide 5 {#slide-5}

<a href="005.webp"><img loading="lazy" src="005.webp" width="1152" alt="Lecture 7, slide 5: Visualizing data in"></a>

<details><summary>PDF text</summary><pre class="source">Visualizing data in
  Two Dimensions (2-D)

• Check out potential
  relationships or correlations
 among different data
  attributes using a pair-wise
  correlation matrix and
  depict it as a heatmap.
• Colors vary based on the
  strength of the correlation
• Easy to spot attributes
  having strong correlations</pre></details>

## Slide 6 {#slide-6}

<a href="006.webp"><img loading="lazy" src="006.webp" width="1152" alt="Lecture 7, slide 6: • Finding a suitable mapping of high-dimensional"></a>

<details><summary>PDF text</summary><pre class="source">• Finding a suitable mapping of high-dimensional
                                          multivariate data into a 2D form is never easy
                                               • Depends on the nature of datasets to be
Mapping                         visualized – there are no universal solutions!                                               • Association of data attributes to multiple visual
                                           variables (position, color, form) requires caution
                                        to avoid overwhelming the observer’s viewing
                                                   ability.</pre></details>

## Slide 7 {#slide-7}

<a href="007.webp"><img loading="lazy" src="007.webp" width="1152" alt="Lecture 7, slide 7: • Geometric projection"></a>

<details><summary>PDF text</summary><pre class="source">• Geometric projection
                                             • Data slicing
                                             • Projection to a smaller
                                number of dimensionsVisualization
                                        • Good for detecting outliers and correlation
                          among different dimensions,Techniques
                                        • All data attributes are treated equally, but all
                                dimensions may not be perceived equally (some
                          may be redundant or not informative)
                                        • Main problem is visual cluttering and
                                   overlapping, which overwhelms the user’s
                                  perception capabilities due to high
                                   dimensionality or large size of the data</pre></details>

## Slide 8 {#slide-8}

<a href="008.webp"><img loading="lazy" src="008.webp" width="1152" alt="Lecture 7, slide 8: • Slice the data into parts according to one or more"></a>

<details><summary>PDF text</summary><pre class="source">• Slice the data into parts according to one or more
                                      data dimensions, visualize each data slice separately,
                                 and then arrange individual plots into a grid.
                                               • Columns, rows, or individual panels in the grid are
                                        labeled by the values of the data dimensions that
                                        define the data slices.
                                               • Each panel should use the same axis ranges andMultiple-
                                           scalings to avoid misinterpretation
                                               • Always arrange the panels in a meaningful andplots
                                             logical order.</pre></details>

## Slide 9 {#slide-9}

<a href="009.webp"><img loading="lazy" src="009.webp" width="1152" alt="Lecture 7, slide 9: Scatterplot Matrix"></a>

<details><summary>PDF text</summary><pre class="source">Scatterplot Matrix



• Scatter plots for each pair of
  variables arranged on a grid
• Observe relationship patterns
  between pairs of attributes
  from the matrix
• Important patterns in higher
  dimensions may be lost
• Represent each possible pair
  of variables in their own 2-D
  scatterplot</pre></details>

## Slide 10 {#slide-10}

<a href="010.webp"><img loading="lazy" src="010.webp" width="1152" alt="Lecture 7, slide 10: Give each variable its own display"></a>

<details><summary>PDF text</summary><pre class="source">Give each variable its own display





                                                              1Multiple
                     A B C D E
                                                              2  Views     1 4 1 8 3 5
                   2 6 3 4 2 1
                                                              3
                   3 5 7 2 4 3
                   4 2 6 3 1 5

                                                              4

                                              A B C D E</pre></details>

## Slide 11 {#slide-11}

<a href="011.webp"><img loading="lazy" src="011.webp" width="1152" alt="Lecture 7, slide 11: Colors"></a>

<details><summary>PDF text</summary><pre class="source">Colors

                                           • Different colors and shades of bubbles might be used to
                                  convey additional variables
                                           • Four types of color (shade) usage
                                                • solid (opaque) colors - good when the amount of
                                      bubbles is not big and there are no overlapping
                                                • semi-transparent colors - allows easily to see every
                                             single bubble
                                                • transparent bubble with different border colors for
                                            different categories – allows to discriminate between
                                      groups
                                                • transparent bubbles with the dots at their centers - to
                                          accurately determine an exact position of the bubble</pre></details>

## Slide 12 {#slide-12}

<a href="012.webp"><img loading="lazy" src="012.webp" width="1152" alt="Lecture 7, slide 12: • Multiple variables could be expressed on the"></a>

<details><summary>PDF text</summary><pre class="source">• Multiple variables could be expressed on the
                                    bubble charts by using embedded pie charts
                                         instead of the circles.
Bubbles
representing
multiple
variables</pre></details>

## Slide 13 {#slide-13}

<a href="013.webp"><img loading="lazy" src="013.webp" width="1152" alt="Lecture 7, slide 13: • Representing N-dimensional attributes of"></a>

<details><summary>PDF text</summary><pre class="source">• Representing N-dimensional attributes of
                                  multidimensional data in the form of N parallel axes,Parallel
                                each of which is mapped to an attribute dimension.
Coordinates</pre></details>

## Slide 14 {#slide-14}

<a href="014.webp"><img loading="lazy" src="014.webp" width="1152" alt="Lecture 7, slide 14: e Extension of parallel coordinates for categorical data"></a>

<details><summary>OCR · check against figure</summary><pre class="source">e Extension of parallel coordinates for categorical data

Each axis represents

one categorical variable

© Shows how groups split and merge across dimensions

© Best for proportions, frequencies, and category interactions

Quality Class

Sugar Level

Region

Wine Type

Parallel

Low

30%

Re

Sets

Multidimensional

Medium

45%

v

a

Categorical Data

|

n

ri

|

|

White

55%

Categories are shown

Ribbon width indicates

as stacked blocks

( Useful for exploring

the number of observations

relationships among multiple

categorical attributes

Example: how wine samples move across type, quality, sugar level, and region.</pre></details>

## Slide 15 {#slide-15}

<a href="015.webp"><img loading="lazy" src="015.webp" width="1152" alt="Lecture 7, slide 15: Andrews Curves for a Multivariate Dataset"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Andrews Curves for a Multivariate Dataset

==

Cluster 1

Mapping to a Function

=

Cluster 2

—

Cluster 3

oy og

=

Andrews

=

fo)

+ x, sin(t) +

Cluster 4

i

Curves

‘Ne

Y;

\\

x3 cos(t) + x4 sin(2t) +

\

dp

Vp

th

Xs cos(2t) +++

4

Y

Fb) g

W\

Multivariate Data

ZN

SE

\S

SS

Key Ideas

as Functions

-1

\

s

Each observation becomes

a continuous curve.

-2

D

Variables act as Fourier-like

coefficients.

3

Similar observations produce

-&quot;

—n/2

n/2

similar shapes

Useful for spotting clusters

and outliers.

A multivariate observation

Becomes a function (a curve)

Andrews

i

x

X

Xs

x4

Xs

transformation

0

08

12

05

1.0

0.3

—&gt;

n/2

0

x/2</pre></details>

## Slide 16 {#slide-16}

<a href="016.webp"><img loading="lazy" src="016.webp" width="1152" alt="Lecture 7, slide 16: Visualizing data in Two"></a>

<details><summary>PDF text</summary><pre class="source">Visualizing data in Two
Dimensions (2-D)

    • Visualizing two attributes?
    • One way is to leverage separate
     plots (subplots) or facets for one
     of the categorical dimensions.
    • Use histograms or density plots.
    • Use stacked bars or multiple
     bars for the different attributes in
    a single plot.</pre></details>

## Slide 17 {#slide-17}

<a href="017.webp"><img loading="lazy" src="017.webp" width="1152" alt="Lecture 7, slide 17: Visualizing data in Two"></a>

<details><summary>PDF text</summary><pre class="source">Visualizing data in Two
  Dimensions (2-D)


• Scatter plots and joint
  plots are good ways to
  check for patterns,
  relationships but also see
                                                • The scatter plot is depicted on the left side and  individual distributions
                                       the joint plot on the right in the above figure.  for the attributes.
                                                • You can check out correlations, relationships as
                                          well as individual distributions in the joint plot.</pre></details>

## Slide 18 {#slide-18}

<a href="018.webp"><img loading="lazy" src="018.webp" width="1152" alt="Lecture 7, slide 18: • Visualizing data in 3D space is the straightforward"></a>

<details><summary>PDF text</summary><pre class="source">• Visualizing data in 3D space is the straightforward
                                      way, but problems arise with displaying it in 2D
                                                   • Overplotting – some data is hidden
                                                   • Hard to compare two points along the same
                                                 axis
                                               • A feasible solution is to project points onto pairs of
                                       axes in a two-dimensional scatterplot + use color
3D data</pre></details>

## Slide 19 {#slide-19}

<a href="019.webp"><img loading="lazy" src="019.webp" width="1152" alt="Lecture 7, slide 19: Visualizing data in 3-D"></a>

<details><summary>PDF text</summary><pre class="source">Visualizing data in 3-D

• Bubble plot
• Use regular 2-D axes and introduce the
  notion of size as the third dimension
• Size of markersindicate the quantity of
  the third dimension
• See Examples8.m
• Change variables and explore
  relationships</pre></details>

## Slide 20 {#slide-20}

<a href="020.webp"><img loading="lazy" src="020.webp" width="1152" alt="Lecture 7, slide 20: Visualizing data in 3-D"></a>

<details><summary>PDF text</summary><pre class="source">Visualizing data in 3-D



• Use grouped box
  plots for representing
  mixed attributes with
 more than one
  categorical variable in
  a similar way.</pre></details>

## Slide 21 {#slide-21}

<a href="021.webp"><img loading="lazy" src="021.webp" width="1152" alt="Lecture 7, slide 21: • Spatial 3D plus 1D variable"></a>

<details><summary>PDF text</summary><pre class="source">• Spatial 3D plus 1D variable
                                               • Spatial 3D plus 1D time
                                               • Spatial 2D + visual variables (color, size, shape)
                                               • 3D data plot plus time - animation
                                               • And even 5D (3D spatial, 1D, and 1D time)4D and
higher                                               • Visual representations:
                                                   • Complex glyphsdimensions
                                                             • E.g. star glyphs, faces, embedded
                                                           visualization, …
                                                   • Multiple views of different dimensions
                                                             • E.g. scatter plot matrix
                                                   • Non-orthogonal axes
                                                             • E.g. Parallel coords, star coords, …</pre></details>

## Slide 22 {#slide-22}

<a href="022.webp"><img loading="lazy" src="022.webp" width="1152" alt="Lecture 7, slide 22: Visualizing data in"></a>

<details><summary>PDF text</summary><pre class="source">Visualizing data in
Four Dimensions (4-D)



• Bubble chart
• Use 2-D scatter plot
  with color (hue) and
  data point size as
  additional data
  dimensions.</pre></details>

## Slide 23 {#slide-23}

<a href="023.webp"><img loading="lazy" src="023.webp" width="1152" alt="Lecture 7, slide 23: • A variation of Scatter Plot where data points are"></a>

<details><summary>PDF text</summary><pre class="source">• A variation of Scatter Plot where data points are
                                       replaced by circles of different sizes and colors
                                               • Main advantage is ability to represent additional
                                          variable (dimension) encoded by the size of bubble
                                               • Bubbles could represent quantitative, qualitative
                                  and multiple variables of the dataset

Bubble Chart</pre></details>

## Slide 24 {#slide-24}

<a href="024.webp"><img loading="lazy" src="024.webp" width="1152" alt="Lecture 7, slide 24: Visualize in five-"></a>

<details><summary>PDF text</summary><pre class="source">Visualize in five-
  dimensions (5-D)


• To visualize data in five
  dimensions, use color,
  size and facets
  (subplots).</pre></details>

## Slide 25 {#slide-25}

<a href="025.webp"><img loading="lazy" src="025.webp" width="1152" alt="Lecture 7, slide 25: Visualize six-"></a>

<details><summary>PDF text</summary><pre class="source">Visualize six-
  dimensions (6-D)


• To visualize data in six
  dimensions, we can
 add in an additional
  facet on the y-
  axis along with a facet
 on the x-axis, and color
 and size</pre></details>

## Slide 26 {#slide-26}

<a href="026.webp"><img loading="lazy" src="026.webp" width="1152" alt="Lecture 7, slide 26: Parallel"></a>

<details><summary>PDF text</summary><pre class="source">Parallel
    Coordinates
   (4D and more)

            (0,1,-1,2)=
                                                  • Forget about Cartesian orthogonal axes
  x            y              z       w
                                                  • All axes are arranged sequentially in parallel





0           0           0          0</pre></details>

## Slide 27 {#slide-27}

<a href="027.webp"><img loading="lazy" src="027.webp" width="1152" alt="Lecture 7, slide 27: Star Plots"></a>

<details><summary>PDF text</summary><pre class="source">Star Plots


               Var 1                             • Space out many variables (dimensions) at
                                    equal angles around a circle
Var 5                           Var 2
                                               • Each “spoke” encodes a variable’s value

                     Value



      Var 4             Var 3</pre></details>

## Slide 28 {#slide-28}

<a href="028.webp"><img loading="lazy" src="028.webp" width="1152" alt="Lecture 7, slide 28: Beyond 10 dimensions?"></a>

<details><summary>PDF text</summary><pre class="source">Beyond 10 dimensions?
                                           •   Reduce dimensionality of the data
                                                   •   Multi-dimensional scaling
Scaling up                              •   Principal Component Analysis (PCA)
                                           •    Visualize aggregating (statistical) featuresfurther
                                         of the dimensions, instead of the data
                                                   •  Means
                                                   •  Ranks</pre></details>

## Slide 29 {#slide-29}

<a href="029.webp"><img loading="lazy" src="029.webp" width="1152" alt="Lecture 7, slide 29: Data Reduction Techniques"></a>

<details><summary>PDF text</summary><pre class="source">Data Reduction Techniques


• Reduce size or dimensionality of data while preserving its essential characteristics.
• Dimensionality Reduction:
    • Techniques like Principal Component Analysis (PCA), t-SNE, and UMAP are used
      to reduce high-dimensional data into 2D or 3D representations.
    • Make data more interpretable while maintaining relationships between data
      points.
• Data Aggregation:
    • Combines multiple data points into summary statistics (e.g., averages, medians).
    • Helps visualize trends and patterns instead of individual data points
    • Useful for histograms, heatmaps, or time-series plots.</pre></details>

## Slide 30 {#slide-30}

<a href="030.webp"><img loading="lazy" src="030.webp" width="1152" alt="Lecture 7, slide 30: Principal"></a>

<details><summary>PDF text</summary><pre class="source">Principal
  Component
     Analysis


• Transforms the data to a new
  coordinate system such that
• the greatest variance by some
  scalar projection of the data
  comes to lie on the first
  coordinate (called the first
  principal component),
• the second greatest variance on
  the second coordinate,
• and so on.</pre></details>

## Slide 31 {#slide-31}

<a href="031.webp"><img loading="lazy" src="031.webp" width="1152" alt="Lecture 7, slide 31: Visualize multi-dim data in low-dim PC space"></a>

<details><summary>PDF text</summary><pre class="source">Visualize multi-dim data in low-dim PC space




1.Scatter Plots:
     •  First PC is plotted on the x-axis and second PC on the y-
        axis, showing dataset&#x27;s structure and variability in 2D.
          • Clusters can indicate groupings within the data.
          • Spread shows how much clusters are different

2.Biplots:
     • Biplots combine scatter plot of the PCs with vectors
      representing the contributions of the original variables.
     • Length and direction of vectors show how strongly and
       in which direction each variable influences the PCs.</pre></details>

## Slide 32 {#slide-32}

<a href="032.webp"><img loading="lazy" src="032.webp" width="1152" alt="Lecture 7, slide 32: 250k+ Visualizing"></a>

<details><summary>PDF text</summary><pre class="source">250k+ Visualizing
 Massive Time Series

                                                                                            10k series
  High-quality design patterns for millions of samples, thousands
  of series, streaming telemetry, and long historical records.

                                                                                         sub-second



      Downsample                  Aggregate
                                                                                                               real time
     Preserve extremes               Stream

          Interact





   Professional slide deck for data visualization teaching


Visualizing massive time series                                                                                                                                                           1</pre></details>

## Slide 33 {#slide-33}

<a href="033.webp"><img loading="lazy" src="033.webp" width="1152" alt="Lecture 7, slide 33: The core challenge"></a>

<details><summary>PDF text</summary><pre class="source">The core challenge

Time series become “massive” when the data exceed display resolution, memory, interaction speed, or human attention.


  Too many samples    1       Too little attention   2
  A single line chart may            Viewers need trends,
   contain more points than          extrema, periodicity,
   screen pixels, so drawing all        anomalies, and
   samples adds visual noise        comparisons — not every
   without adding readable          raw sample simultaneously.
    detail.



  Design objective                           ✓
   Create a representation that is visually compact,
   computationally responsive, and statistically faithful to the
   task.





 Visualizing massive time series                                                                                                                                                           2</pre></details>

## Slide 34 {#slide-34}

<a href="034.webp"><img loading="lazy" src="034.webp" width="1152" alt="Lecture 7, slide 34: What makes time series massive?"></a>

<details><summary>PDF text</summary><pre class="source">What makes time series massive?

Scale appears in several dimensions at once.

  Long duration                   L       High frequency                 F      Many entities              N
   Years of second-level telemetry or          Sub-second industrial signals, finance      Thousands of devices, patients, users,
  decades of climate observations.              ticks, or wearable sensor streams.          households, stations, or model runs.





  Streaming velocity           S        Multivariate signals       M       Uncertainty ensembles     U
  Data arrive continuously and must be       Each time point may contain tens or         Forecasts and simulations may
  summarized before storage or             hundreds of channels.                   produce hundreds of plausible
   rendering.                                                                                       trajectories.





 Visualizing massive time series                                                                                                                                                           3</pre></details>

## Slide 35 {#slide-35}

<a href="035.webp"><img loading="lazy" src="035.webp" width="1152" alt="Lecture 7, slide 35: Design goals for massive time-series visualization"></a>

<details><summary>PDF text</summary><pre class="source">Design goals for massive time-series visualization

A scalable visualization must be useful before it is beautiful.


   Preserve shape                Preserve extremes             Preserve density

    trends, seasonality, regime changes           spikes, troughs, rare events            how often values occur





   Preserve uncertainty            Preserve context               Preserve interaction

    bands, ranges, ensembles                  overview, time location, scale                fast zooming, filtering, brushing





     Good time-series reduction is task-aware: forecasting, monitoring, diagnosis, comparison, and explanation require
                                                       different summaries.



 Visualizing massive time series                                                                                                                                                           4</pre></details>

## Slide 36 {#slide-36}

<a href="036.webp"><img loading="lazy" src="036.webp" width="1152" alt="Lecture 7, slide 36: Downsampling without lying"></a>

<details><summary>PDF text</summary><pre class="source">Downsampling without lying

The common mistake is to keep fewer points, but accidentally delete the important points.


 Naive subsampling is fast, but may miss narrow
 spikes or short outages.
 Mean aggregation smooths noise, but can erase rare
 high-impact events.
 Pixel-aware min–max, largest-triangle, or extrema-
 preserving summaries retain visual shape at screen
 resolution.



   Real-world example: industrial IoT
   A turbine vibration trace may look normal after average
    downsampling, while min–max bands preserve short bursts
    that signal mechanical faults.





 Visualizing massive time series                                                                                                                                                           5</pre></details>

## Slide 37 {#slide-37}

<a href="037.webp"><img loading="lazy" src="037.webp" width="1152" alt="Lecture 7, slide 37: Multiresolution time-series summaries"></a>

<details><summary>PDF text</summary><pre class="source">Multiresolution time-series summaries

Store multiple summaries so the chart can render instantly at any zoom level.


 Precompute summaries at powers of two, fixed
 windows, or meaningful calendar intervals.
 Use coarse summaries for overview and fetch higher-
 resolution data only when the user zooms in.
 This is the time-series equivalent of map tiles:
 overview first, details on demand.




   Real-world example: observability platforms
   Cloud monitoring dashboards rely on rollups and query
    resolution controls because raw telemetry from thousands
    of services is too large for direct plotting.





 Visualizing massive time series                                                                                                                                                           6</pre></details>

## Slide 38 {#slide-38}

<a href="038.webp"><img loading="lazy" src="038.webp" width="1152" alt="Lecture 7, slide 38: Extrema-preserving envelopes"></a>

<details><summary>PDF text</summary><pre class="source">Extrema-preserving envelopes

If the display has one horizontal pixel column, that column should preserve the range of values inside it.

  Problem                           !       Solution          ✓
   Averages and medians are      Show min–max ribbons,
   compact, but can hide            percentile bands, or event
   outages, clinical events,          overlays alongside the
   network bursts, or transient       central trend.
   sensor failures.




  Real-world example: medical monitoring
   Minute-level averages of ECG-derived metrics or oxygen
   saturation can hide short-lived but clinically meaningful
   episodes.





 Visualizing massive time series                                                                                                                                                           7</pre></details>

## Slide 39 {#slide-39}

<a href="039.webp"><img loading="lazy" src="039.webp" width="1152" alt="Lecture 7, slide 39: Density and raster representations"></a>

<details><summary>PDF text</summary><pre class="source">Density and raster representations

When individual lines are unreadable, encode how often values occur.

 •  Replace overdrawn traces with 2D histograms,
   value-density plots, ridgelines, or time × feature
   heatmaps.
 •  Use density views when the task is to find
   recurring patterns, regimes, or concentration of
   behavior.
 •  Use perceptually ordered color scales and clear
   legends; density without scale is decoration.


   Real-world example: energy demand
    Smart-meter data for thousands of households can be
   summarized by day × hour heatmaps to reveal workday
    cycles, evening peaks, and seasonal structure.





 Visualizing massive time series                                                                                                                                                           8</pre></details>

## Slide 40 {#slide-40}

<a href="040.webp"><img loading="lazy" src="040.webp" width="1152" alt="Lecture 7, slide 40: Calendar, cyclic, and seasonal structure"></a>

<details><summary>PDF text</summary><pre class="source">Calendar, cyclic, and seasonal structure

Long histories are often easier to read after aligning by natural time cycles.


 Calendar heatmaps compress months or years into
 day-of-week and week-of-year structure.
 Cycle plots reveal repeated daily, weekly, seasonal,
 or annual patterns.
 Aligning by season or period often reveals anomalies
 that disappear in a simple chronological line chart.



    Real-world example: web traffic and education analytics         Design caution
    Calendar heatmaps expose weekends, holidays, exam            Calendar encodings require clear labels and consistent
    periods, campaign launches, or missing-data gaps more           color scales; otherwise viewers may confuse seasonality
    clearly than a single long line.                                    with absolute magnitude.





 Visualizing massive time series                                                                                                                                                           9</pre></details>

## Slide 41 {#slide-41}

<a href="041.webp"><img loading="lazy" src="041.webp" width="1152" alt="Lecture 7, slide 41: Many series: from spaghetti to structure"></a>

<details><summary>PDF text</summary><pre class="source">Many series: from spaghetti to structure

The problem is not just long time — it is also many simultaneous trajectories.


 •  Hundreds of lines become a visual hairball even
   when each individual series is short.
 •  Use quantile bands, cluster means, representative
   medoids, small multiples, or interactive
    highlighting.
 •  Keep access to individual lines for investigation,
    but do not force all of them into the initial view.



   Real-world example: smart buildings
     Electricity, humidity, temperature, and occupancy traces
    from hundreds of rooms are clearer as cluster profiles plus
    selectable individual traces.





 Visualizing massive time series                                                                                                                                                          10</pre></details>

## Slide 42 {#slide-42}

<a href="042.webp"><img loading="lazy" src="042.webp" width="1152" alt="Lecture 7, slide 42: Streaming time series"></a>

<details><summary>PDF text</summary><pre class="source">Streaming time series

Streaming visualization is a reduction problem because the full future and sometimes the full past are unavailable.

   Sliding windows     1         Incremental summaries  2
  Keep recent data visible         Update sketches, counts,
   while summarizing older          quantiles, baselines, and
   history.                      anomaly scores online.





  Real-world example: cybersecurity monitoring
   Network telemetry streams must highlight emerging spikes,
   baseline shifts, and suspicious sequences without rendering
   every packet event.





 Visualizing massive time series                                                                                                                                                          11</pre></details>

## Slide 43 {#slide-43}

<a href="043.webp"><img loading="lazy" src="043.webp" width="1152" alt="Lecture 7, slide 43: Anomaly-aware visualization"></a>

<details><summary>PDF text</summary><pre class="source">Anomaly-aware visualization

Rare events are often the reason the visualization exists.


 •  Use event overlays, spike markers, threshold
    bands, or severity labels to keep rare events visible.
 •  Avoid random sampling if anomalies are rare; use
     stratified or importance sampling instead.
 •  Summaries should distinguish between “typical
    behavior” and “critical exception”.



   Real-world example: finance
    Market microstructure visualizations must preserve flash
    crashes, price jumps, and liquidity gaps that averages would
   smooth away.





 Visualizing massive time series                                                                                                                                                          12</pre></details>

## Slide 44 {#slide-44}

<a href="044.webp"><img loading="lazy" src="044.webp" width="1152" alt="Lecture 7, slide 44: Uncertainty and ensemble time series"></a>

<details><summary>PDF text</summary><pre class="source">Uncertainty and ensemble time series

Massive simulations and forecasts often produce hundreds of plausible futures.



 Avoid showing every ensemble member as an
 unreadable bundle of lines.
 Use quantile ribbons, prediction intervals, fan charts,
 density bands, or selected representative trajectories.
 Separate central tendency from spread and tail risk.




   Real-world example: weather and climate
    Forecast ensembles, hydrological projections, and climate
    simulations need uncertainty bands because the spread is
    part of the result, not noise.





 Visualizing massive time series                                                                                                                                                          13</pre></details>

## Slide 45 {#slide-45}

<a href="045.webp"><img loading="lazy" src="045.webp" width="1152" alt="Lecture 7, slide 45: Interactive patterns for massive time series"></a>

<details><summary>PDF text</summary><pre class="source">Interactive patterns for massive time series

Interaction should reduce visual load, not add complexity.

  Overview + detail                  Brush + link                      Semantic zoom
  Overview timeline controls the               Selecting a time interval updates           The representation changes with
  zoomed view.                         maps, histograms, and tables.           zoom level: years → months → days →
                                                                                           records.




  Progressive rendering              Search and annotation               Details on demand
  Show approximate result first, then        Jump to events, deployments, failures,        Tooltips, local statistics, provenance,
   refine visibly.                                or policy changes.                       raw sample access.





 Visualizing massive time series                                                                                                                                                          14</pre></details>

## Slide 46 {#slide-46}

<a href="046.webp"><img loading="lazy" src="046.webp" width="1152" alt="Lecture 7, slide 46: Visualization strategy selection: match the method to the bottleneck"></a>

<details><summary>PDF text</summary><pre class="source">Visualization strategy selection: match the method to the bottleneck

Choose the visualization technique according to the dominant scalability problem.





    A transparent chart states what has been reduced, why it was reduced, and what information remains available on demand.




 Visualizing massive time series                                                                                                                                                          16</pre></details>

## Slide 47 {#slide-47}

<a href="047.webp"><img loading="lazy" src="047.webp" width="1152" alt="Lecture 7, slide 47: —&lt;—=="></a>

<details><summary>OCR · check against figure</summary><pre class="source">—&lt;—==

Anti-patterns and fixes

Typical mistakes when plotting massive time series.

Plot every raw point

eh Use summaries or rasterization

CS

Plotting every raw point in massive

Plot an aggregated summary (e.g., median)

time series causes overplotting.

with a min-max or density band.

10

10

&gt;

oO

10

-10

Jan

Feb

Mar

Jan

Feb

Mar

Apr

Apr

Average everything

&quot;) Use quantiles and overlays

Cee

A single mean line can hide important

Add quantile bands (e.g., 10-90% and 25-75%),

variation, regimes, and rare events.

overlays, and event markers to preserve variation.

20

&gt;

20

10

10

Jan

Feb

Mar

Apr

Jan

Feb

Mar

Apr</pre></details>

## Slide 48 {#slide-48}

<a href="048.webp"><img loading="lazy" src="048.webp" width="1152" alt="Lecture 7, slide 48: Anti-patterns and fixes"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Anti-patterns and fixes

Typical mistakes when plotting massive time series.

Hide all uncertainty

=p Show uncertainty explicitly

Asingle line makes forecasts,

Use prediction intervals, ensemble

simulations, and risk look

density, or fan charts to communicate

more certain than they are.

spread and tail risk.

30

30

20

meats

--

oes

20

10

==

10

20

40

60

80

20

40

60

80

Use one color per series

weep Use a clear visual hierarchy

Ricarohi

Many colors make patterns hard to

Cluster, summarize, and highlight

see and do not scale to large

selections or facets with a restrained

numbers of series.

color palette.

20

20

ZS

LY

10

A

aps

ZS

10

eF

SSE

Ss

=

wz

Mon

Tue

Wed

Thu

Fri

Mon

Tue

Wed

Thu

Fri</pre></details>

## Slide 49 {#slide-49}

<a href="049.webp"><img loading="lazy" src="049.webp" width="1152" alt="Lecture 7, slide 49: Anti-patterns and fixes"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Anti-patterns and fixes

Typical mistakes when plotting massive time series.

Ey Provide multiscale interaction

CX Avoid ) No zoom hierarchy

Use overview + detail and multiresolution

A single view forces either too

much detail or too much aggregation.

storage so users can smoothly zoom

from years to days to records.

10

&gt;

2019

2020

2021

2022

2023

(0)

|

-10

2019

2020

2021

2022

2023

Apri

Aprs

Apr 15

‘Apr 22

Apr 29

cz?

Slow interactivity

Instead Use precomputed summaries

Recomputing from raw data

Move aggregation server-side and cache

for every interaction leads

precomputed tiles for fast, responsive

to lag and timeouts.

interaction.

&gt;

a

!

wee

=

-

@

Lome

a

o

Precompute

Cache tiles

Fast, interactive

Loading...

&amp; aggregate

visualization</pre></details>

## Slide 50 {#slide-50}

<a href="050.webp"><img loading="lazy" src="050.webp" width="1152" alt="Lecture 7, slide 50: Homework – Next meeting January 11th"></a>

<details><summary>PDF text</summary><pre class="source">Homework – Next meeting January 11th

• Read educational tutorials and answer quiz questions (Moodle)
    • Visualization of multidimensional data
    • Visualization of massive time series
    • Uncertainty visualization</pre></details>


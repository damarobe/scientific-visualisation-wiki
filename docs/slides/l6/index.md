# Lecture 6 slide edition

[Return to chapter](../../lectures/l6.md). Select a transcription to inspect or open a figure at full resolution. OCR and graphical notation require comparison with the source image.

## Slide 1 {#slide-1}

<a href="001.webp"><img loading="lazy" src="001.webp" width="1152" alt="Lecture 6, slide 1: Animation in"></a>

<details><summary>PDF text</summary><pre class="source">Animation in
Scientific Visualization


Scientific Visualization

R. Damaševičius,
robertas.damasevicius@ktu.lt</pre></details>

## Slide 2 {#slide-2}

<a href="002.webp"><img loading="lazy" src="002.webp" width="1152" alt="Lecture 6, slide 2: Role of animation in"></a>

<details><summary>PDF text</summary><pre class="source">Role of animation in
scientific visualization


• Animation enhance understanding, especially
  when illustrating dynamic processes, as motion is
  depicted more visually explicitly
• For small data,
     • animation is the least effective form for
       analysis
     • both static depictions of trends are faster
      than animation, and
     • the small multiples display is more accurate.
• For big data,
     • animation is an effective solution</pre></details>

## Slide 3 {#slide-3}

<a href="003.webp"><img loading="lazy" src="003.webp" width="1152" alt="Lecture 6, slide 3: Cognitive Foundations"></a>

<details><summary>PDF text</summary><pre class="source">Cognitive Foundations



 •Perceptual Processing of Motion: easier to detect
and follow changes when they are animated rather than
 presented as static steps.
 •Spatial and Temporal Integration: allow to perceive
 continuous evolution of data.
 •Attentional Guidance: directs attention toward
changes and important transitions, making it easier to
 identify patterns or anomalies in complex data.
 •Narrative Understanding: aiding comprehension by
 presenting data as a sequence of events rather than
 isolated points.
 •Limitations and Overload: risks overwhelming the
 viewer if the motion is too complex or too fast.</pre></details>

## Slide 4 {#slide-4}

<a href="004.webp"><img loading="lazy" src="004.webp" width="1152" alt="Lecture 6, slide 4: Limits of understanding"></a>

<details><summary>PDF text</summary><pre class="source">Limits of understanding




• Animated charts are great for storytelling
• But not very effective when it comes to
  exploring data.
• There are too many data points to follow and
 we cannot tend to more than one data point
  at a time
• Animation needs to be run over and over to
 make sense.
• Alternative: A series of small graphs can serve
  the same purpose of showing change from
  one position to another.</pre></details>

## Slide 5 {#slide-5}

<a href="005.webp"><img loading="lazy" src="005.webp" width="1152" alt="Lecture 6, slide 5: Effect of animation"></a>

<details><summary>PDF text</summary><pre class="source">Effect of animation



• Present the viewer a series of static images in rapid
  succession.
• When consecutive images with changes are displayed
  at a sufficiently high rate, viewer perceives discrete
  images as an animation in which its parts are moving
• Effect of animation: from 5 fps
• Fluid animation: 24-30 fps (frames per second)
• Responsive user interfaces have 60 fps
• Modern display refresh rate: 120 fps
• Rapid change hinders understanding, as human visual
 memory has limits</pre></details>

## Slide 6 {#slide-6}

<a href="006.webp"><img loading="lazy" src="006.webp" width="1152" alt="Lecture 6, slide 6: When Animation Enhances"></a>

<details><summary>PDF text</summary><pre class="source">When Animation Enhances
 Understanding of Dynamic Data





• Temporal Evolution: Helps viewers grasp ongoing
  changes, trends, and processes over time.
• Transitional States: Reveals brief, intermediate
  stages that static images might miss.
• Complex Phenomena: Makes it easier to follow
  intricate, high-dimensional data.
• Narrative Clarity: Creates a storytelling flow that
  guides viewers through sequences of events.
• Increased Engagement: Captures attention and
  encourages understanding the visualized process.</pre></details>

## Slide 7 {#slide-7}

<a href="007.webp"><img loading="lazy" src="007.webp" width="1152" alt="Lecture 6, slide 7: Animated vs. Static Data"></a>

<details><summary>PDF text</summary><pre class="source">Animated vs. Static Data
Representations


Animated Representations:
•  Showcase change over time in a continuous flow
•  Highlight transitional states or rare events effectively
•  Increase viewer engagement and retention
• May require repeated viewing to understand


Static Representations:
•  Present data points simultaneously, aiding direct
  comparison
•  Reduce cognitive load by avoiding temporal
   reconstruction
• More efficient for in-depth, detailed analysis
• May feel less engaging</pre></details>

## Slide 8 {#slide-8}

<a href="008.webp"><img loading="lazy" src="008.webp" width="1152" alt="Lecture 6, slide 8: Scientific animation"></a>

<details><summary>PDF text</summary><pre class="source">Scientific animation
 techniques

Scrolling:
• Continuously shifts the viewed region of the data
• Reveals patterns over time
Looping:
• Repeats a sequence to highlight cyclical trends
• Useful for detecting seasonal or periodic behaviors
Zooming:
• Smoothly transit between macro and micro scales
• Preserves context while allowing detailed inspection
Transitions:
• Morph from one chart type or dataset to another</pre></details>

## Slide 9 {#slide-9}

<a href="009.webp"><img loading="lazy" src="009.webp" width="1152" alt="Lecture 6, slide 9: Data Morphing"></a>

<details><summary>PDF text</summary><pre class="source">Data Morphing


Gradual Transitions:
• Smoothly transform one dataset or visual state into another
• Maintain continuity and context
Improved Comprehension:
• Track how variables shift as datasets evolve over time
Intuitive Narratives:
• Help perceive trends, correlations, and patterns more
  clearly
Practical Example – Scatter Plots:
• Gradually reposition points when parameters change
• Show how individual data points relate to their new
  conditions, reinforcing patterns and relationships.</pre></details>

## Slide 10 {#slide-10}

<a href="010.webp"><img loading="lazy" src="010.webp" width="1152" alt="Lecture 6, slide 10: Shadows in Animated Visualizations"></a>

<details><summary>PDF text</summary><pre class="source">Shadows in Animated Visualizations


           • Adding Context Over Time:
                 •  Traces of previous data states help to understand
                evolution rather than only current snapshot.
           • Tracking Movement and Changes:
                •  By showing past positions of moving elements, we
               can infer direction, speed, and patterns.
           • Comparing Past and Present States:
                 •  See how data shifts over time, highlighting
                  trajectories and transitions.
           • Enhancing Narrative Flow:
                 •  Continuous story of change, which is especially
                valuable in dynamic or complex datasets.
           • Balancing Visibility:
                 •  Keep shadows faint and temporary to avoid visual
                  clutter while still providing useful context.</pre></details>

## Slide 11 {#slide-11}

<a href="011.webp"><img loading="lazy" src="011.webp" width="1152" alt="Lecture 6, slide 11: Zooming and Panning"></a>

<details><summary>PDF text</summary><pre class="source">Zooming and Panning


• Zoom and pan to navigate a
  chart that contains many time
  series points.
• Can be done using mouse
 commands or touch gestures,
  or scrollbar</pre></details>

## Slide 12 {#slide-12}

<a href="012.webp"><img loading="lazy" src="012.webp" width="1152" alt="Lecture 6, slide 12: Rotating"></a>

<details><summary>PDF text</summary><pre class="source">Rotating

Enhanced Spatial Understanding:
• Rotating 3D models or surfaces provides
  multiple viewpoints, revealing details that might
  remain hidden from a single angle.
Depth and Structure Clarity:
• Viewing the data from different perspectives
  makes it easier to interpret depth, slopes, and
  spatial relationships.
Visualizing Complex Geometries:
• Complex shapes, molecular structures, or terrain
  models become more intuitive as the viewer
  sees all sides.
Improved Pattern Recognition:
• Rotating visuals helps identify symmetries,
  asymmetries, and subtle features that might not
  stand out in a static image.</pre></details>

## Slide 13 {#slide-13}

<a href="013.webp"><img loading="lazy" src="013.webp" width="1152" alt="Lecture 6, slide 13: Best Practices for Designing"></a>

<details><summary>PDF text</summary><pre class="source">Best Practices for Designing
Effective Animations


  Clear Purpose:
  • Define the key message or story your animation should
   convey before starting.
  Appropriate Complexity:
  • Balance detail and simplicity; avoid overcrowding the
   scene with unnecessary elements.
  Controlled Speed and Timing:
  • Use pacing that supports comprehension, not just
    aesthetics; ensure transitions aren’t too fast.
  Visual Cues:
  • Add highlights, annotations, or reference points to guide
    attention during critical moments.
 User Interactivity (When Possible):
  • Allow users to pause, rewind, or zoom to support deeper
    analysis of complex data.</pre></details>

## Slide 14 {#slide-14}

<a href="014.webp"><img loading="lazy" src="014.webp" width="1152" alt="Lecture 6, slide 14: Tools for Creating Scientific"></a>

<details><summary>PDF text</summary><pre class="source">Tools for Creating Scientific
Animations



Python:
• Matplotlib: Animated plots for time-series and data transitions.
• Plotly: Interactive, browser-based animations for complex data
  explorations.
R Packages:
• gganimate: Smooth transitions and temporal storytelling.
Web-based Visualization (JavaScript):
• D3.js: Customizable visualizations and animations integrated
  into web pages or dashboards.
Commercial and Open-Source Software:
• MATLAB: Built-in functions for animation with minimal coding.</pre></details>

## Slide 15 {#slide-15}

<a href="015.webp"><img loading="lazy" src="015.webp" width="1152" alt="Lecture 6, slide 15: Matplotlib in Python"></a>

<details><summary>PDF text</summary><pre class="source">Matplotlib in Python


matplotlib.animation Module:
     • Transforms sequences of static plots into dynamic
      visual narratives
     • Automates frame-by-frame updates, no need to
     manually stitch images together
FuncAnimation as a Core Tool:
     • Update function that modifies plot elements (e.g.,
      line positions, marker coordinates) for each frame
     • Control playback speed, number of frames, and
     stopping conditions
Capabilities:
     • Combine animations with interactive widgets to
     allow viewers to control playback and explore data
      at their own pace</pre></details>

## Slide 16 {#slide-16}

<a href="016.webp"><img loading="lazy" src="016.webp" width="1152" alt="Lecture 6, slide 16: animatplot in Python"></a>

<details><summary>PDF text</summary><pre class="source">animatplot in Python


Modular Animation:
• Uses “blocks” to represent animated
 elements (e.g., lines, scatterplots)
Blocks:
• Define how each element changes over
  time
Interactivity and Control:
• Built-in playback controls: pause,
  rewind, jump to frames
Exploratory Analysis:
• Visually track evolving phenomena over
  time</pre></details>

## Slide 17 {#slide-17}

<a href="017.webp"><img loading="lazy" src="017.webp" width="1152" alt="Lecture 6, slide 17: gganimate in R"></a>

<details><summary>PDF text</summary><pre class="source">gganimate in R


Simple Transition to Animation:
• Start with a static ggplot and add a few lines of
  code to define transitions
• Animate data across time or other variables
Customization and Flexibility:
• Adjust transition length, and frame rates for
  desired pacing and narrative flow
Exploratory Data Analysis:
• Reveal time-based patterns, trends, or shifts
  not easily seen in static plots
Output Formats and Sharing:
• Easily export animations as GIFs or video files</pre></details>

## Slide 18 {#slide-18}

<a href="018.webp"><img loading="lazy" src="018.webp" width="1152" alt="Lecture 6, slide 18: Plotly Express — Interactive Animated Charts"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Plotly Express — Interactive Animated Charts

Fast, expressive, browser-based animation for exploratory data visualization.

1) Animated scatter and bubble charts

‘+ Animate data across time using

@®

frames.

Life Expectancy v. Per Capita GOP, 1950~2016

e

* Easily create animated scatter

oo?

ee

and bubble charts with Plotly Express.

are

o*

eae

Ss @

e Interactive controls

-@.-..-

* Built-in play/pause buttons,

&gt;

ul

a time slider, and hover tooltips.

+ Explore the data interactively

e

in your browser.

om

ve

see

Country tracking and storytelling

GOP per Capita

* Follow individual entities over time

-”

with a highlighted tral

+ Compare trajectories to discover

1

igre som 1902

on

patterns and tell data-driven stories

Easy web sharing

e

* Outputs are browser-based and

work seamlessly in notebooks

Og.

950 1960 1970 1980 1990 2000 2010 2020

and dashboards.

Play

Pause

* Share interactive visualizations

with a link — no special software required,</pre></details>

## Slide 19 {#slide-19}

<a href="019.webp"><img loading="lazy" src="019.webp" width="1152" alt="Lecture 6, slide 19: D3.js — Custom Data-Driven Animation"></a>

<details><summary>OCR · check against figure</summary><pre class="source">D3.js — Custom Data-Driven Animation

(=== Turn data into interactive, animated visualizations on the web.

Custom transitions

1)

Scatter plot

Smooth interpolation between

chart states and layouts.

e?

Pick a chart:

O Time/Magnitude

Magnitude/Depth

e

—&gt; e0° ©

Magnitude +

to

Data-driven binding

Visual elements update

1

e %e

automatically when data changes.

1

met

ee

=

—

e a

ee

=

e

a

ee weet eo ®

e8e

Interactive controls

eo

Buttons, radio selectors, sliders,

+

be hd

oe

ite

hover states, and event-driven

ss

&lt;=

ees coe =

ee

—=

Tes.

animation.

i

@ Time / Magnitude

—

so

D Play

Year: 2021

abr

ay

‘oar

Magnitude / Depth

Time &gt;

How it works (D3,js)

Annotate key events

Flexible storytelling

\

1. Bind data

2.Enter /update

3. Transition

4, Respond to events

Combine animation, annotation,

e

43. selectAl(

&gt;

5

Joint

&gt;

transition()

onclick’,

)

and custom layouts for explanatory

°

e

a

data(data)

acte(

)

‘auration(750)

‘on(&quot;nouscever”

narratives.

Native PDF text:
D3.js — Custom Data-Driven Animation</pre></details>

## Slide 20 {#slide-20}

<a href="020.webp"><img loading="lazy" src="020.webp" width="1152" alt="Lecture 6, slide 20: HoloViews and hvPlot — Multidimensional Animation"></a>

<details><summary>OCR · check against figure</summary><pre class="source">HoloViews and hvPlot — Multidimensional Animation

High-level, interactive visualization for time-varying and multidimensional data.

High-level plotting

Example: Animated environmental data

e

all

Build interactive visualizations quickly

z

from pandas, xarray, and Dask data.

“0

Multidimensional exploration

0

Navigate variables across time, space,

and categories using sliders and widgets.

10

Linked interactivity

a

Combine plots, selections, and dynamic

views for exploratory analysis.

108

28

308

oe

4800

Time: 2001-07-01 CE @

I

“o

Scalable workflows

Works well with large datasets and

Use the time slider to animate the data across frames.

dashboard tools such as Panel and Bokeh.

1. Load data

2. bvplot / HoloViews

ad

3.Add widgets

4. Explore interactively

Typical workflow — [Bead data from files,

Create interactive plots

¥

=

Link dimensions to

Animate, select, and analyze

pandas, xarray, or Dask,

&gt; &lt;P

with a high-level API.

sliders and controls,

ok

across multiple dimensions.

Native PDF text:
HoloViews and hvPlot — Multidimensional Animation</pre></details>

## Slide 21 {#slide-21}

<a href="021.webp"><img loading="lazy" src="021.webp" width="1152" alt="Lecture 6, slide 21: PyVista — Animated 3D Scientific Data"></a>

<details><summary>OCR · check against figure</summary><pre class="source">PyVista — Animated 3D Scientific Data

===&quot; Powerful, easy-to-use 3D visualization and animation for scientific data in Python.

3D meshes and surfaces

@ Visualize and animate surfaces, volumes,

and meshes.

° a

© Support for common scientific file formats

Scalar fields and deformation

2]

© Color geometry by scientific values

and animate changing shapes.

@ Visualize vector fields, contours, and more.

Camera motion and playback

© cc

@ Rotate, zoom, and create smooth

id

frame sequences.

© Export high-quality GIF or video output.

Scientific workflows

=

682,

1.156+03

{ey

2,086+03

2.646403

3°

nel

@ Works well for simulation results, terrain,

we

medical, and engineering data.

=

© Integrates with the scientific Python ecosystem.

Inport pyvista as pv

Typical

1. Load mesh/data

‘sealars/

3. Render/animate

4. Export

resn = py.examples. download. Uiear_topo()

or

Read files or create

de

ation

&gt;&gt;

Setup camera

&gt;

4,

Save frames,

ou

plotter. ad

pe-Plotter()

eahinesh, scalarse&quot;elevation&quot;)

low

data with Pista

&gt;@°

Color by values,

create animation,

i

GF orvideo

plotter-open gift

ain. gif&quot;)

warp of deform,

plotter. show(auto.closeaFalse)

Native PDF text:
PyVista — Animated 3D Scientific Data</pre></details>

## Slide 22 {#slide-22}

<a href="022.webp"><img loading="lazy" src="022.webp" width="1152" alt="Lecture 6, slide 22: Keyframe Animation and Interpolation"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Keyframe Animation and Interpolation

Frame A

Frame B

Frame C

(keyframe)

@ Keyframes define major states

5

(keyframe)

(keyframe)

You set the object&#x27;s position (and

—

other properties) at specific times.

~@

°

Interpolation generates

in-between motion

Intermediate frames are computed

between keyframes.

Linear interpolation

Spline interpolation

Linear = constant-rate change

Spline = smoother transitions

Linear = constant-rate

smoother

Spli

Position

change

Position

transitions

Position changes at a

(y)

Uses a smooth curve

(y)

constant speed between

(eg, cubic spline) to

keyframes, resulting in

interpolate positions,

a straight-line trajectory

resulting in more natural

and linear motion.

acceleration and

y

1

deceleration.

Time (t)

Time (t)</pre></details>

## Slide 23 {#slide-23}

<a href="023.webp"><img loading="lazy" src="023.webp" width="1152" alt="Lecture 6, slide 23: Temporal Easing and Motion Timing"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Temporal Easing and Motion Timing

Different timing functions change how an object moves over time, even when the start and end points are the same.

Linear

Ease-in

Ease-out

Ease-in-out

Constant speed throughout.

Slow start, faster finish.

t start, slow finish.

Slow start, fast middle, slow finish.

+=

4

fl

® @

e-

@

fe

0

t=0

t=

t=0

t

1

Position

Position

Position

Position

o)

o)

Y

Y

0

Time (¢)

1

Time (t)

1

Time (¢)

1

0

Time (t)

1

Ease-in-out = natural

Linear = constant speed

Ease-in = slow start

Ease-out = slow finish

acceleration and deceleration

Position changes at a constant

Starts slowly and accelerates

Starts quickly and decelerates

Slow at the beginning, faster in

rate, resulting in uniform motion.

over time.

over time.

the middle, and slow at the end.

Often feels most natural.

Timing guides attention.

Pacing affects perceived smoothness.

1)

Speeding up can build energy and move attention forward; slowing down

°°

Nonlinear (eased) motion often feels more natural and visually pleasing

can emphas

e important moments.

than constant-speed motion.</pre></details>

## Slide 24 {#slide-24}

<a href="024.webp"><img loading="lazy" src="024.webp" width="1152" alt="Lecture 6, slide 24: Motion Trajectories and Animated Tracking"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Motion Trajectories and Animated Tracking

Trajectories reveal paths

Sequences of positions show

where objects have moved.

Fading tails preserve

motion history

6 O-@ 2)

Pa

ositions are shown with

inc

sing transparency.

Direction arrows show heading

Oe

Arrows indicate the current

movement direction of each object.

Useful for motion analysis

and tracking

Trajectories help visualize behavior,

estimate velocit

and track multiple

moving object

Legend

&gt;

@

Current

Past trail

Movement

position

(older &gt; newer)

direction</pre></details>

## Slide 25 {#slide-25}

<a href="025.webp"><img loading="lazy" src="025.webp" width="1152" alt="Lecture 6, slide 25: Particle Animation — Visualizing Flow Fields"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Particle Animation — Visualizing Flow Fields

—&quot;

J

=

=)

—

—

Animated particles move with

_-—

—

——

i

the flow, showing the local

~—o—_—t &gt;

Ay.

direction and speed,

-2 0

——&lt;

AS

Se man)

9

I)

vee

ei

oe)

me

*

Dense regions show

=

Ne

a2

circulation

es

Particles natura

iccumulate

eee

A

See

ey

we

&lt;0

i)

2

e

PE.

along vortices, revealing

=&quot;

WY

28.

Nee

rotational flow structures.

—s

* —e

—

oo)

—. —

—e

~.

Yi

ye?

27%.

he?

%—2 ——o

TS

Ys

Advection highlights

me

——_

a4

sao

ip

p

be ead

&gt;

SS

=F)

transport

=

ae:

Pa

-arry properties

SS

he

, pollutants, or dye),

——

=o

ay

ilustratin

ig how quantities

move through the flow.

Temporal snapshots

Flow speed (particle color)

Vortex detail

Useful for fluids, wind,

Particles advect over ti

Color indicates local speed magnitude

Particles trace circular motion

6

and ocean currents

rai

—

}

bY

Particle animation helps

Slower flow = REE Faster ow

ae

visualize complex flow patterns

ae

te

in many real-world systems.

(A

A.vortex appears

a

34!

We

ee

asa dense spiral

=

of particles,

a8

clearly revealing

=0

t=1

t=2

ex

circulation.

ii sk</pre></details>

## Slide 26 {#slide-26}

<a href="026.webp"><img loading="lazy" src="026.webp" width="1152" alt="Lecture 6, slide 26: Streamlines, Pathlines, and Streaklines"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Streamlines, Pathlines, and Streaklines

Streamlines

Pathlines

Streaklines

Instantaneous flow pattern

History of one particle

Continuous release from a point

Continuous

ee

release

—_—S#$ &gt;

\

”

t=4

WS

= ee

C1) Instantaneous flow pattern

2) History of one particle

C3 Continuous release from a point

Streamlines are curves that are tangent

A pathline is the trajectory of a single

A streakline is the locus of all particles

to the velocity field at a given in

ant

fluid particle over time, showing

that have been continuously released

in time, showing the instantaneous

where that particle moves as the

from a fixed point, showing the visible

direction of the flow.

flow evolves.

dye pattern at a given instant.</pre></details>

## Slide 27 {#slide-27}

<a href="027.webp"><img loading="lazy" src="027.webp" width="1152" alt="Lecture 6, slide 27: Animated Heatmaps — Spatiotemporal Evolution"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Animated Heatmaps — Spatiotemporal Evolution

Intensity

Time 1 (t= 0)

Time 2 (t= 1)

Time 3 (t = 2)

Time 4 (t = 3)

(units)

60

60

60

100

80

40

40

40

40

60

&gt;,

&gt;

&gt;,

(km)

(km)

(km)

(km)

20

20

20

20

40

20

20

40

&lt;

|

60

20

40

60

20

40

60

20

40

60

0

x (km)

x (km)

x (km)

x (km)

Fixed color scale

Spatial spread

Useful for environmental

@ Hotspots shift over time

preserves comparability

becomes visible

and sensor data

The region of highest intensity

All frames use the same

The hotspot not only moves.

Animated heatmaps help

moves across the spatial grid

color scale, allowing direct

but also expands, revealing

visualize dynamic patterns in

from left to right.

applications such as pollution,

comparison of intensity

how the phenomenon

across time.

evolves in space.

temperature, or sensor measurements.</pre></details>

## Slide 28 {#slide-28}

<a href="028.webp"><img loading="lazy" src="028.webp" width="1152" alt="Lecture 6, slide 28: Animated Isosurfaces and Volume Rendering"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Animated Isosurfaces and Volume Rendering

Time t = 0

Time t=1

Time t = 2

Scalar

value

|

High

E

es -

Low

x

3D structures appear

@© Volume rendering

Isosurfaces highlight

Useful for medical

and merge

© vu internal patterns

threshold regions

and simulation data

Ss

yt

q

Ae

b

‘+o Came ry

As time progresses, separate

Volume rendering shows the

Isosurfaces extract surfaces of

Animated isosurfaces and volume

structures move, deform, and merge

full scalar field, making internal

constant value, highlighting

rendering are widely

sed in medical

imaging (e.g., MRI, CT) and scientific

into a single 3D structure.

patterns and fine details visible.

important regions such as high

simulation data (e.g, fluid flow, weather)

concentration or intensity.</pre></details>

## Slide 29 {#slide-29}

<a href="029.webp"><img loading="lazy" src="029.webp" width="1152" alt="Lecture 6, slide 29: Dynamic Network and Graph Animation"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Dynamic Network and Graph Animation

=

t=

Existing node

@ New node (appears)

Disappearing node

se eee

— Stronger edge

Weaker edge

rat

New edge (appears)

Disappearing edge

Stable layout

Edges can

New nodes and

Useful for social,

o

preserves structure

strengthen or weaken

communities emerge

biological, and information

networks

Node positions change little over

Connections vary in strength over

New nodes and groups can appear

Dynamic graph animation helps

time, helping viewers maintain a

time, and edges can appear or

over time, revealing the growth

mental map as the network evolves.

disappear,

and changing structure of the

highlight how relationships form,

network,

evolve, and dissolve in real systems.

@- e@- ee

Edge strengthens

a5

2%

e-e-e-@ °

ip

Edge weakens or disappears

Social

Biological

Information

Position at later time

networks

networks

networks</pre></details>

## Slide 30 {#slide-30}

<a href="030.webp"><img loading="lazy" src="030.webp" width="1152" alt="Lecture 6, slide 30: Guidelines for Choosing"></a>

<details><summary>PDF text</summary><pre class="source">Guidelines for Choosing
 Animated Visualization Methods


1.  Identify the Core Message:
      • Does data involve changes over time, transitions between states, or
       evolving processes that animation can clarify?
2. Determine the Role of Time:
      •  Highlight temporal dynamics.
3. Add Interaction:
      • Control playback (pause, rewind, zoom) to explore data.
4. Select Appropriate Animation Techniques:
      • For comparisons over time, use transitions that smoothly morph one
       state into the next.
      • For spatial dynamics, move points to new positions.
      • For cyclical patterns, highlight recurring behaviors.
5. Use Visual Cues and Memory Aids:
      • Add shadows or trails to show where data points were previously.
6. Iterate and Refine:
      • Adjust pacing or interaction based on user feedback.</pre></details>

## Slide 31 {#slide-31}

<a href="031.webp"><img loading="lazy" src="031.webp" width="1152" alt="Lecture 6, slide 31: ="></a>

<details><summary>OCR · check against figure</summary><pre class="source">=

a

a 2

as

a

‘=

se

~ Examples of animat

ion ©

me

&gt; ~

( /

Native PDF text:
Examples of animation</pre></details>

## Slide 32 {#slide-32}

<a href="032.webp"><img loading="lazy" src="032.webp" width="1152" alt="Lecture 6, slide 32: Barplot transitions"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Barplot transitions

Library(ggplot2)

Library(gganinate)

a &lt; data. frame(grouy

A&quot;,

), values=€(3,2,4), frame=rep(&#x27;a&#x27;,3))

be

data. frame(group=c(&quot;A&quot;,&quot;B&quot;,&quot;C&quot;), values=e(5,3,7), frame=rep(&quot;b&#x27;,3))

data &lt;

rbind(a,b)

ggplot(a, aes(x=group, y-values, fill-group)) +

geon_bar(stat=&quot;identit

)

‘group

ue

ggplot (data, aes(x-group,

flues, fill=group)) +

geon_bar(stat=&quot; identity

d+

‘theme_bu() +

transition_states(

frane,

transition_length =

=

=

1

state_length

+

ease_aes(

fn

in-out)

ell

ransition.

group

anim_save(&quot;288-aninated-bar

if&quot;)

Native PDF text:
Barplot transitions</pre></details>

## Slide 33 {#slide-33}

<a href="033.webp"><img loading="lazy" src="033.webp" width="1152" alt="Lecture 6, slide 33: Animated bubble chart"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Animated bubble chart

4

+

Year: 1952

library(gapminder)

o

Library (ggplot2)

pop

a

Library(gganimate)

© 2500108

00008

oo

a

00108

=

0608

=

as

=

es

© 25000

ggplot (gapminder, cote, lifetxp, size

pop, color

continent)) +

geom_point() +

continent

scale_x_logi9() +

poecions

pei

these _bu() +

e

cb

Wo

ae

=

labs(title ©

‘Year: {frame_time}&#x27;, x

=

Gop

capita’, y =

life expectancy&quot;) +

ania

transition_time(year) +

ease_aes(‘ Linear’)

anim_save(&quot;271-ggplot2-animated-gif-chart-with-gganimatel. gif&quot;)

Te08

cy

GOP per capita

Native PDF text:
Animated bubble chart</pre></details>

## Slide 34 {#slide-34}

<a href="034.webp"><img loading="lazy" src="034.webp" width="1152" alt="Lecture 6, slide 34: Examples of animated"></a>

<details><summary>PDF text</summary><pre class="source">Examples of animated
     visualizations


• Chart that shows how
  the sale data changed
  over time for different
  countries</pre></details>

## Slide 35 {#slide-35}

<a href="035.webp"><img loading="lazy" src="035.webp" width="1152" alt="Lecture 6, slide 35: Examples of animated"></a>

<details><summary>PDF text</summary><pre class="source">Examples of animated
       visualizations



• Population growth rate vs
  Child fertility: each point
  represents a different country
• The trend of lower fertility
  rates and lower population
  growth rates.
• This pattern becomes quite
  noticeable when using this
  animation</pre></details>

## Slide 36 {#slide-36}

<a href="036.webp"><img loading="lazy" src="036.webp" width="1152" alt="Lecture 6, slide 36: Examples of animated"></a>

<details><summary>PDF text</summary><pre class="source">Examples of animated
     visualizations


• Shifts and trends over
  time can be effectively
 communicated using
  well-executed
  animation.
• Visualization packs a lot
  of information into a
  single visual--23 bar
  charts were combined</pre></details>

## Slide 37 {#slide-37}

<a href="037.webp"><img loading="lazy" src="037.webp" width="1152" alt="Lecture 6, slide 37: Multiple blocks"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Multiple blocks

1.00

0.75

z=sin(x?+y?—-t)

0.50

Cross Section: y=0

14

0.25

o4

&gt;o

0.00

0.25

-14

-1

2

a

oO

1

2

-0.50

—2

2

=1 0 1 2

x

-0.75

-1.00

Time

0.00

Pause</pre></details>

## Slide 38 {#slide-38}

<a href="038.webp"><img loading="lazy" src="038.webp" width="1152" alt="Lecture 6, slide 38: Chart"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Chart

l

Map

if How to use

(2 share graph

“iat Full screen

Color

85:

Geographic regions

hs

% OD

Select

65.

B.g

(Di Atohanistan

nN

Dawenia

Da

Examples of

55

ee.

Boo

Se

Da

-@

ee

Oa

animated

as

ee

art

g®@o

0

visualizations

ee

Oa

alia

eo

DA

Da

OA

Oe

00

000

000

0

400

Size

Income per person (GDP/capita, PPPS inflation-adjusted)

log

Population, total

5 18a

i

98

a

=

‘

1

}

1980 2000

Stop Zz

i&quot;

Native PDF text:
Examples of
animated
visualizations</pre></details>

## Slide 39 {#slide-39}

<a href="039.webp"><img loading="lazy" src="039.webp" width="1152" alt="Lecture 6, slide 39: Examples of"></a>

<details><summary>PDF text</summary><pre class="source">Examples of
 animated
 visualizations





 • How Americans
  spend their time
  across a 24-hour
  period





http://ow.ly/Wuir8</pre></details>

## Slide 40 {#slide-40}

<a href="040.webp"><img loading="lazy" src="040.webp" width="1152" alt="Lecture 6, slide 40: % Loop through by changing XData and YData"></a>

<details><summary>PDF text</summary><pre class="source">% Loop through by changing XData and YData
Example: animate                 for id = 1:length(T)
                          % Update graphics data.   motion of a
                          % Get frame as an imagedouble-pendulum
                                                            f = getframe(gcf);
                          % Create a colormap
                                                                     if id == 1
                                                     [mov(:,:,1,id), map] = rgb2ind(f.cdata, 256,
                                                 &#x27;nodither&#x27;);
                                             else
                                                   mov(:,:,1,id) = rgb2ind(f.cdata, map, &#x27;nodither&#x27;);
                                    end
                                end
                       % Create animated GIF
                                     imwrite(mov, map, &#x27;animation.gif’, …
                                                &#x27;DelayTime&#x27;, 0, &#x27;LoopCount&#x27;, inf)</pre></details>

## Slide 41 {#slide-41}

<a href="041.webp"><img loading="lazy" src="041.webp" width="1152" alt="Lecture 6, slide 41: Congo Population Pyramid 2021"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Congo Population Pyramid 2021

male female

80+

80+

51.9M . 13.3M

70-74

20.7M

70-74

60-64

103.IM

107.1M

60-64

50-54

50-54

99.4) AE S082)

=aai

48.9M

40-44

105.2M

40-44

111.4M

30-34

121.6M

30-34

Eh

64.6M

20-24

111.6M

20-24

55.5M

10-14

|

10-14

0-4

110.0M 105.1M

0-4

20M

15M

10M

5M

OM

5M

10M

15M

20M

@ &lt; ame

aia

cc</pre></details>

## Slide 42 {#slide-42}

<a href="042.webp"><img loading="lazy" src="042.webp" width="1152" alt="Lecture 6, slide 42: — Main"></a>

<details><summary>OCR · check against figure</summary><pre class="source">— Main

keaways fi

e Animation Examples

Animation Examples Discussed

J@ Questions for Students

Custom, data-driven

animation and smooth

ofe %

oe of

What scientific questions or real-world

Ep

problems is animation most helpful for,

transitions

and why?

Interactive exploration

of multidimensional

fi

What design choices are important to

(spatiotemporal) data

PF

2020

make an animation scientifically accurate

and easy to understand?

Easy, interactive

animations with

.

~oos?”

multiple data dimensions

wu

2000-2020

Can you think of a dataset from your own

research or interests that could benefit from

Animated 3D scientific

an animated visualization? How would you

data (e.g., terrain,

visualize it?

simulations)

ee

=</pre></details>

## Slide 43 {#slide-43}

<a href="043.webp"><img loading="lazy" src="043.webp" width="1152" alt="Lecture 6, slide 43: Summa"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Summa

|

Animation in Scientific Visualization

Use animation to explain change — not to decorate.

When sta

Tools and

works better

,

design

—

a

&gt; ——@——_

EDO =

——

abe

@ Reveals temporal

© Best for storytelling,

e Better for precise

@ Morphing, scrolling,

e

Use Plotly, D3.js,

flow, motion, and

comparison, detailed

looping, zooming,

HoloViews/hvPlot, PyVista,

change, transitional

panning, rotation, and

Matplotlib, gganimate;

states, and dynamic

multidimensional

reading, and reduced

motion shadows/trails.

prioritize clarity, pacing,

processes.

change over time.

cognitive load.

and interaction.</pre></details>

## Slide 44 {#slide-44}

<a href="044.webp"><img loading="lazy" src="044.webp" width="1152" alt="Lecture 6, slide 44: Youtube lectures"></a>

<details><summary>PDF text</summary><pre class="source">Youtube lectures


Matlab 16: Making and Saving Animations
• https://www.youtube.com/watch?v=fJCKq_Q3t98

Animating Plots in Matplotlib: The Ultimate Guide for Data Visualization in
Python
• https://www.youtube.com/watch?v=EKDLMoas-NY

Animations in R with gganimate
• https://www.youtube.com/watch?v=HiDR3Twoz-s</pre></details>

## Slide 45 {#slide-45}

<a href="045.webp"><img loading="lazy" src="045.webp" width="1152" alt="Lecture 6, slide 45: Homework"></a>

<details><summary>PDF text</summary><pre class="source">Homework





Next meeting (December 21, 2026)      Read article:

                                                                Teixeira, E., Giannella, J., &amp; Kosminsky, D. (2021).
                                                  Animation and data visualization: an analysis
                                                        protocol proposal. nfoDesign - Revista Brasileira
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             https://infodesign.org.br/infodesign/article/viewde Design da Informação (Vol. 18, Issue 3)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   /911/558https://infodesign.org.br/infodesign/article/view
                                                  /911/558

                                                 Prepare one animation of your data
                                                  (you may use AI assistant) and be ready to discuss</pre></details>


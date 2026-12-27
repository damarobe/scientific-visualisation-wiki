# Lecture 8 slide edition

[Return to chapter](../../lectures/l8.md). Select a transcription to inspect or open a figure at full resolution. OCR and graphical notation require comparison with the source image.

## Slide 1 {#slide-1}

<a href="001.webp"><img loading="lazy" src="001.webp" width="1152" alt="Lecture 8, slide 1: Antipatterns of Scientific"></a>

<details><summary>PDF text</summary><pre class="source">Antipatterns of Scientific
      Visualization


           Scientific Visualization</pre></details>

## Slide 2 {#slide-2}

<a href="002.webp"><img loading="lazy" src="002.webp" width="1152" alt="Lecture 8, slide 2: Visualization is an instrument for insight."></a>

<details><summary>OCR · check against figure</summary><pre class="source">Visualization is an instrument for insight.

Miscalibration leads to misinterpretation.

Data

Visualization

Flawed Conclusion

LP

tamed

&gt;|

aw

all

Effective scientific visualization is not about decoration; it’s a rigorous method for

discovery and communication. However, common default settings and legacy practices

can introduce subtle but significant distortions. These are antipatterns. This guide

provides a framework for diagnosing and fixing these issues, ensuring your data is

presented with precision, integrity, and clarity.</pre></details>

## Slide 3 {#slide-3}

<a href="003.webp"><img loading="lazy" src="003.webp" width="1152" alt="Lecture 8, slide 3: WHY ANTIPATTERNS MATTER"></a>

<details><summary>OCR · check against figure</summary><pre class="source">WHY ANTIPATTERNS MATTER

IN SCIENTIFIC VISUALIZATION

Poor visual choices distort evidence, mislead interpretation, and weaken scientific communication.

© €© ® *&amp;

INTEGRITY

DECISIONS

BIAS

REPRODUCIBILITY

Preserve honest

Better visuals support

Reduce misleading

Clear figures are

representation of data

better choices

emphasis and framing

easier to verify

|

1

ACCESSIBILITY

COMPARABILITY

SPEED

GOVERNANCE

Readable for

Enable fair side-by-side

Faster insight with

Supports standards,

diverse audiences

comparison

less cognitive effort

review, and accountability</pre></details>

## Slide 4 {#slide-4}

<a href="004.webp"><img loading="lazy" src="004.webp" width="1152" alt="Lecture 8, slide 4: What Are Antipatterns in Scientific"></a>

<details><summary>OCR · check against figure</summary><pre class="source">What Are Antipatterns in Scientific

Visualization?

Antipatterns are not just poor aesthetic choices; they are common practices that distort data, mislead

viewers, and undermine the goals of scientific communication. They introduce risks to:

Scientific integrity: Distorting perception

Decision-making: Propagating misread

with techniques like truncated axes,

visuals into bad choices in medicine,

Y

risking claims the data do not support.

P

climate policy, and engineering.

Bias amplification: Using cherry-picked

Statistical validity: Employing poor

time windows or misleading baselines

binning or over-smoothing to produce

Os

to “prove” a preferred narrative.

dig,

false confidence in conclusions.

Reproducibility: Omitting units, sample

sizes, or ranges, which prevents

replication and peer verification.

Ea</pre></details>

## Slide 5 {#slide-5}

<a href="005.webp"><img loading="lazy" src="005.webp" width="1152" alt="Lecture 8, slide 5: The Ground Rules: Principles of Perception &amp; Encoding"></a>

<details><summary>OCR · check against figure</summary><pre class="source">The Ground Rules: Principles of Perception &amp; Encoding

Our visual system has predictable strengths and weaknesses. Effective design works with them, not against them.

Position/Length

eoeoeee

eee

Angle

eeeee

Area

eoeoeoeo

ee

Volume

eeeee

Color Hue

eeeee

ee

Rank Encodings by Accuracy

Leverage Preattentive Pop-out

Use Gestalt &amp; Grouping Intentionally

Use the strongest visual channel for the most

Use color, size, or orientation sparingly to guide

Proximity, similarity, and enclosure create perceived

important variable.

attention—one spotlight at a time.

groups. Use them to reveal data structure.

v

Chaotic

=

Rainbow

[- a

ahaha”

_ a |

Monotonic

e@

Luminance

EE

sli li’

Respect Perceptual Scaling

Prioritize Luminance over Hue

Ensure Color-Vision Safety

Humans judge ratios poorly for area/volume.

For ordered data, ensure a monotonic light-to-

Avoid red-green combinations and rainbow palettes.

Prefer linear position for magnitude comparisons.

dark progression. Reserve hue for categories.

Provide redundant cues like shape or labels.</pre></details>

## Slide 6 {#slide-6}

<a href="006.webp"><img loading="lazy" src="006.webp" width="1152" alt="Lecture 8, slide 6: The Ground Rules: Designing for Human Perception"></a>

<details><summary>OCR · check against figure</summary><pre class="source">The Ground Rules: Designing for Human Perception

1. Rank Encodings by Accuracy

2. Leverage Preattentive “Pop-Out”

Humans perceive some visual channels more accurately than

Use visual attributes like color value, orientation, or size

others. Use the strongest channel for the most important variable.

sparingly to guide attention. Use one spotlight at a time.

=

Most

Least

©0000

Accurate

Accurate

@0000

4H0 Q@-

position’ angle

area

volume

color

@0e00

length

hue

@0000

position/length &gt; angle &gt; area &gt; volume &gt; color hue

©0000

3. Respect Perceptual Scaling

4. Luminance First, Hue Second

Humans judge ratios of area and volume poorly. Prefer linear

For ordered data, ensure a monotonic progression from

position for magnitude comparisons.

light to dark. Reserve changes in hue for categorical data

Area

Position/Length

Te

8@

1 |

Ix

2x

4x

1x

2x

4x

GOOD (Sequential)

HE</pre></details>

## Slide 7 {#slide-7}

<a href="007.webp"><img loading="lazy" src="007.webp" width="1152" alt="Lecture 8, slide 7: The Ground Rules: Managing Cognitive Load"></a>

<details><summary>OCR · check against figure</summary><pre class="source">The Ground Rules: Managing Cognitive Load

1. Obey Working Memory Limits

2. Prioritize Task-First Design

Design for ~3-5 distinct “chunks” of information.

The visualization must map directly to the question

Reduce legend lookups with direct labeling.

being asked (e.g., compare, rank, distribute).

Choose encodings accordingly.

Series A

ries A

Series B

ries B

Series C

ries C

7S

Series D

bp

ries D

BL

Al otis Uh

COMPARE

RANK

DISTRIBUTE

3. Treat Uncertainty as First-Class Data

4. Enforce Scale Discipline

Maintain consistent axes

100

Always show variability. Display intervals,

distributions, and sample sizes. Label what error

and legends across panels

x

bands represent (e.g., 95% Cl).

when the task is

¢

rie

comparison.

INCONSISTENT SCALES (MISLEADING)

Clearly declare any

100

80

100

80,

transformations (log,

60

z-score).

40

i;

CONSISTENT SCALES (ACCURATE)</pre></details>

## Slide 8 {#slide-8}

<a href="008.webp"><img loading="lazy" src="008.webp" width="1152" alt="Lecture 8, slide 8: A Typology of Common Visualization Antipatterns"></a>

<details><summary>OCR · check against figure</summary><pre class="source">A Typology of Common Visualization Antipatterns

Axis &amp;

Color

Distribution &amp;

Encoding

Overplotting

Binning &amp;

Temporal

Misuse

Scale Traps

Errors

0

&amp; Clutter

‘Smoothing Abuse

Uncertainty Omissions

Misrepresentation

°

Od

_

Od

i

ae

In. 2 i

2010

2015,

2020

Using inappropriate

Misleading or

Using non-perceptual

Too many marks

Inappropriate bin

Showing only

Irregular time steps,

visual encodings

inconsistent axes,

colormaps or

hiding structure and

sizes or excessive

averages without

axis breaks, or misleac

(eg, area for

truncated scales,

inaccessible palettes

trends (e.

smoothing that hides

distributions or

temporal aggregation.

non-area data).

multiple axes,

(eg, rainbow/jet)

spaghetti plots).

important patterns.

uncertainty.

Geospatial

Interaction /

Classification &amp;

Annotation &amp;

Dashboard Hazards

‘Model Reporting Flaws

Labeling Failures

Reproducibility 13 sera (14 Faure ee

om-98

20

o—

ano

. ea

10

eee

—

CS

con

ceo

Laat

f

ABC

Distorted projections,

Misleading defaults,

Cherry-picked metrics,

Missing-pitles, axis

Insufficient details

Poor color contrast,

Overcrowded figures,

inappropriate

truncated views, or

missing baselines, or

labels, units, legends,

to reproduce the

non-color-vision-safe

inconsistent styles,

choropleths or

interactions that

incomplete reporting

or ambiguous

figure (data, code,

palettes, small text,

misaligned elements,

misleading map scales

change the meaning

(eg, only accuracy).

notations.

parameters).

or inaccessible design

or poor visual hierarchy.</pre></details>

## Slide 9 {#slide-9}

<a href="009.webp"><img loading="lazy" src="009.webp" width="1152" alt="Lecture 8, slide 9: Antipattern in Focus: The Spaghetti Plot"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Antipattern in Focus: The Spaghetti Plot

Before: Obscured Data

Better: Revealed Structure

— Controi median EE_Control 50% quantile

© Control 90% quantile

‘— Treatment median EEE Treatment 50% quantile

‘Treatment 90% quantile

{FA

———

a2:

hs

£2

as

—

N

5

10

15

20

25

5

10

15

20

25

Month

Month

Symptom: Thousands of opaque lines piled on top of

Fix: Aggregate the data to show central tendency

each other.

(median) and distribution (quantile bands).

Harm: Hides distributions, trends, and outliers. The

Result: The difference between Control and Treatment

overall signal is lost in the noise.

groups becomes clear and statistically grounded.</pre></details>

## Slide 10 {#slide-10}

<a href="010.webp"><img loading="lazy" src="010.webp" width="1152" alt="Lecture 8, slide 10: Antipattern: The Overplotted ‘Spaghetti Plot’"></a>

<details><summary>PDF text</summary><pre class="source">Antipattern: The Overplotted ‘Spaghetti Plot’

     Symptom &amp; Harm                   The Fix

Thousands of opaque lines are piled up, hiding        Aggregate the data to show the central
distributions and overall trends.                    tendency anddistribution clearly. Here,
                                                        quantile fan charts show the median, 50%,and
                                                              90f&quot;. bands for each group.





                                                                                                               ControlS0&#x27;hband        Treatment 90&#x27;k band





    0         5          10          15          20          25            0                      10          15          20         25
                              Month                                                                         Nonth</pre></details>

## Slide 11 {#slide-11}

<a href="011.webp"><img loading="lazy" src="011.webp" width="1152" alt="Lecture 8, slide 11: Antipattern in Focus: Chartjunk &amp; 3D Distortion"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Antipattern in Focus: Chartjunk &amp; 3D Distortion

Before: Distracting Decoration

Better: Data-Focused Clarity

Treatment Response by Condition

A

20

13.7

13.9

12.4

13.1

10

wz

Placebo Low Dose High Dose Combo

0

E

nan

Placebo

Low Dose

High Dose

Combo

Symptom: Gratuitous 3D effects, background gradients,

Fix: Strip all non-informative ink. Use 2D bars starting at

a zero baseline. Use direct labels.

heavy gridlines, and other non-data “ink.”

Harm: Distracts from the data, lowers the data-ink ratio,

Result: The chart is easier to read, comparisons are

and introduces perceptual distortion via perspective.

accurate, and the message is communicated efficiently.</pre></details>

## Slide 12 {#slide-12}

<a href="012.webp"><img loading="lazy" src="012.webp" width="1152" alt="Lecture 8, slide 12: 3D for 2D data"></a>

<details><summary>PDF text</summary><pre class="source">3D for 2D data

• Symptom: 3D bars/pies of simple tables.
• Harm: Perspective distortion; hard comparisons.
• Fix: Use flat bars/lines; reserve 3D for truly 3D variables.</pre></details>

## Slide 13 {#slide-13}

<a href="013.webp"><img loading="lazy" src="013.webp" width="1152" alt="Lecture 8, slide 13: Antipattern in Focus: Dual Y-Axes Confusion"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Antipattern in Focus: Dual Y-Axes Confusion

7” Before: Implied Correlation

ol) Better: Independent Comparison

120

30

120

100

25

100

28

80

20

20

60

15

8

5

40

10

5

10

20

Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec

Jon Fel Mar Aor May ie Au Sep Oct Nov Dc

Jon Feb Mar ge May Jan Jt Aug Sap Oct Nov Ove

Symptom: Two different scales on a single plot area.

Fix:

split the chart into two panels (small multiples) with

Harm: Implies a relationship between variables that

their own clear, single axes.

may not exist. The perceived correlation can be

Result: Each variable can be analyzed on its own terms

manipulated simply by changing the axis ranges.

without suggesting a spurious causal link.</pre></details>

## Slide 14 {#slide-14}

<a href="014.webp"><img loading="lazy" src="014.webp" width="1152" alt="Lecture 8, slide 14: Rainbow (jet) colormaps"></a>

<details><summary>PDF text</summary><pre class="source">Rainbow (jet) colormaps

• Symptom: Spectral palettes for scalar fields.
• Harm: Non-monotonic luminance, false edges; inaccessible for
 CVD.
• Fix: Use perceptually uniform, color-vision-safe maps (e.g., viridis,
 plasma, cividis, grayscale with contour overlays).</pre></details>

## Slide 15 {#slide-15}

<a href="015.webp"><img loading="lazy" src="015.webp" width="1152" alt="Lecture 8, slide 15: Encoding with Integrity: Matching Visual Channels to Data"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Encoding with Integrity: Matching Visual Channels to Data

Example 1: Categorical Data

Example 2: Diverging Data

Example 3: Redundant Encoding

BEFORE

AFTER

BEFORE

AFTER

BEFORE

AFTER

ANTIPATTERN:

ANTIPATTERN:

ANTIPATTERN:

FIX: Redundant

FIX: Distinct,

FIX: Proper

Sequential

Qualitative

Incorrect

Sequential

e

Differentiated

Channels

Color Ramp

Hues

Diverging Palette

Palette

Only by Color

(Color + Shape)

‘Temperature

Temperature

10°C

22°C

35°C | 10°C

35°C

‘Apple Banana Orange

Apple Banana Orange

Value X

Value X

ANTIPATTERN:

FIX: Distinct,

ANTIPATTERN:

FIX: Proper

ANTIPATTERN:

FIX: Redundant

Qualitative Hues

Incorrect

Differentiated

Sequential

Sequential Palette

Channels (Color

Color Ramp

Diverging Palette

Only by Color

(Color + Shape)

Use diverging palettes only for data

Use redundant channels (color +

with a true, meaningful midpoint like 0.

shape/texture) to ensure accessibility.</pre></details>

## Slide 16 {#slide-16}

<a href="016.webp"><img loading="lazy" src="016.webp" width="1152" alt="Lecture 8, slide 16: Sizing Up Data: Why Length is Better Than Area"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Sizing Up Data: Why Length is Better Than Area

Symptom: Bubble charts or 3D shapes where the data value is mapped to the radius/diameter instead of the area/volume.

Harm: Human perception naturally misjudges area and volume. A circle with twice the radius has four times the area, leading to

massive exaggeration of differences.

Misleading: Scaled by Radius

Radius scaled,

Accurate: Scaled by Area &amp; a Better Alternative

=.

16

20

30

acolo] 008

Source Code Pro

10

Inter Regular

20

30

‘Comparison by length is

immediate and accurate.

Fix:

1. Default to encoding values with length/position (e.g., a bar chart). It&#x27;s the most accurate channel for human perception.

2. If bubbles are necessary, scale them properly by area (Area = mt * r?) and include a clear legend showing example sizes and their values.</pre></details>

## Slide 17 {#slide-17}

<a href="017.webp"><img loading="lazy" src="017.webp" width="1152" alt="Lecture 8, slide 17: Revealing the Unseen: Visualizing Variability Beyond the"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Revealing the Unseen: Visualizing Variability Beyond the

Mean

The Average Story

The Whole Story

¢ Symptom: Showing only mean values

100

for skewed, bimodal, or heteroscedastic

50

data.

70

2 40

¢ Harm: Conceals the true distribution,

3 30

uncertainty, outliers, and potential

50

subgroup effects. A simple average can

£ 20

be deeply misleading.

20

10

¢ Fix: Go beyond the bar chart of means.

$3

il

OC)

Add error bars/intervals, or better yet,

Group A

Group B

Group A

Group B

show the distribution using violin plots,

Inter Regular

Inter Regular

box plots with jittered raw data points, or

histograms. Always report sample

Same mean, completely different story. |

size (n).</pre></details>

## Slide 18 {#slide-18}

<a href="018.webp"><img loading="lazy" src="018.webp" width="1152" alt="Lecture 8, slide 18: Avoiding Narrative Fallacies: Binning, Cropping, and"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Avoiding Narrative Fallacies: Binning, Cropping, and

Smoothing with Eitegiity

Inappropriate Binning

Cherry-Picked Time Windows

Smoothing That Invents Features

(&quot;Histogram Hacking&quot;)

After: Principled

Before: Cropped

After: Full Time

Before: Aggressive

After: Robust

Before: Convenient

Bin Wi

jin Widt!

|

Time Window

intext

ren

Bin width = Freednan-

|

0

120

het id

Draconis rule,

|

E us

£u0

1/2

5 100

|

5 100

2

90

Ey

Linear Regression fit

2 58 75 100

0

2% 50 75 100

Nar

Aor

May

S222233 23333

0

Source Code Pro

Source Code Pro

||

Source Code Pro

Source Code Pro

‘Source Code Pro

Source Code Pro

Smooth single peak,

Reveals hidden

Dramatic upward

Reveals minor

Invented features

‘Shows true general

conceals detail.

bimodal structure.

trend.

volatility in context.

not in data.

trend.

Fix: Show sensitivity to parameters. Provide context windows or insets. Report smoothing

parameters and show raw data alongside smoothed fits.</pre></details>

## Slide 19 {#slide-19}

<a href="019.webp"><img loading="lazy" src="019.webp" width="1152" alt="Lecture 8, slide 19: From Clutter to Clarity: The Art of Direct Labeling and Minimal Ink"></a>

<details><summary>OCR · check against figure</summary><pre class="source">From Clutter to Clarity: The Art of Direct Labeling and Minimal Ink

Symptom: Distant legends, cryptic

Before / After

codes, dark gridlines, labels that

Before

After

—

cover data. The reader&#x27;s eyes have

to dart back and forth (‘eye

Series A

yymnastics’).

Harm: High cognitive load, slow

interpretation, increased chance of

Series B

error. The visualization feels like a

— Series A

puzzle to be solved rather than a

NW

x

“

Series B

message to be understood.

Series C

WH

— Series C

Fi

/

a

ZN

Series D

+ Direct Labeling: Place labels

directly on or next to the data

Series D

they describe.

Y

AN

Y [4

+ Muted Grids: Use thin, light gray

gridlines or remove them if not

Pitt

essential for value lookup.

+ Smart Placement: Use

X in Source Code Pro

X in Source Code Pro

algorithms or manual tweaks to

‘Symptom: Eye Gymnastics, Clutter

ensure labels don&#x27;t occlude

data points.</pre></details>

## Slide 20 {#slide-20}

<a href="020.webp"><img loading="lazy" src="020.webp" width="1152" alt="Lecture 8, slide 20: Ensuring Readability: Contrast, Typography, and Export Quality"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Ensuring Readability: Contrast, Typography, and Export Quality

Antipatterns

Antipatterns Covered

1. Poor Contrast &amp; Tiny Type

2. Low-DPI or Tiny Exported Figures

rer

3. Axis Tick Overload/Starvation

Low-DPI Export

Harm

Inaccessible, unprofessional, and illegible.

A brilliant analysis can be undermined by

Fixes

Sales Performance Q1-Q4

poor production quality.

100

75

Fix

oe

v9

50

* Check contrast with WCAG guidelines.

Use 210-12pt fonts for labels.

25

« Export at 2300 DPI for print, or use

a

a2

@3

Qs

vector formats (SVG, PDF) for scalability.

Source Code Pro

+ Aim for 4-7 meaningful ticks per axis.

Test your figures in grayscale, at a distance, and on the intended display medium.</pre></details>

## Slide 21 {#slide-21}

<a href="021.webp"><img loading="lazy" src="021.webp" width="1152" alt="Lecture 8, slide 21: Ambiguous Scale Bars in Images"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Ambiguous Scale Bars in Images

X Before

After

aie

et S|

~Oae

Sort

~ Oe

10%

io

AS:

Caee:

1S

oak

7,

elon f

mee!

x

«2

K2)

+

0;

eS

was

Senta 4

SF

SNA

103m

Harm

Fix

Symptom

Microscopy/satellite images

Size misread.

Add scale bar and units; keep

without scale.

visible under color changes.</pre></details>

## Slide 22 {#slide-22}

<a href="022.webp"><img loading="lazy" src="022.webp" width="1152" alt="Lecture 8, slide 22: Reference Lines Without Labels"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Reference Lines Without Labels

X Before

After

pe one (ugim?)

pe Pollution (g/m?)

75

75

25

soso soe oes

+9

25

Somormovee see Se ee

WHO limit = 25 g/m?

25

25

° jan

Feb

Mar

Apr

° jan

Feb

Mar

Apr

Symptom

Harm

Fix

Mystery dashed lines.

Ambiguity

Label lines in-place (e.g.,

“WHO limit = 25 g/m&gt;&quot;)</pre></details>

## Slide 23 {#slide-23}

<a href="023.webp"><img loading="lazy" src="023.webp" width="1152" alt="Lecture 8, slide 23: Dual Encodings That Disagree"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Dual Encodings That Disagree

X Before

After

» 4@

Symptom

Harm

Fix

Size says A&gt;B, color says

Cognitive conflict.

Keep one dominant channel

B&gt;A.

per variable; ensure

monotonic agreement.</pre></details>

## Slide 24 {#slide-24}

<a href="024.webp"><img loading="lazy" src="024.webp" width="1152" alt="Lecture 8, slide 24: “Tufte Prison Bars” (Overpowering Gridlines)"></a>

<details><summary>OCR · check against figure</summary><pre class="source">“Tufte Prison Bars” (Overpowering Gridlines)

@ Before

@ After

100

100

iil

HET BIL

80

80

ee

© 6

Ogg

ee

60

lil

|

ld

60

* 0%?

re)

Bes?

40

es

40

eee

0

ee

20

errr TLL

20

45. 0%

18

oe 2,

Symptom

Harm

Fix

Dark grids dominate data.

Competes with signal.

Thin, light grids or minor ticks;

remove when not aiding reading</pre></details>

## Slide 25 {#slide-25}

<a href="025.webp"><img loading="lazy" src="025.webp" width="1152" alt="Lecture 8, slide 25: Texture and Pattern Overuse"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Texture and Pattern Overuse

X Before

v After

100

100

80

80

%o

60

&amp;@ 60

&amp; 40

2 a0

20

20

_

i)

System A

System B

System C

System D

System A

System B

System C

System D

Harm

Fix

Symptom

marks.

Dense hatching on small

Moiré, illegibility.

Use light, distinct patterns

sparingly; test print.</pre></details>

## Slide 26 {#slide-26}

<a href="026.webp"><img loading="lazy" src="026.webp" width="1152" alt="Lecture 8, slide 26: Inverted or Culturally Inconsistent Axes"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Inverted or Culturally Inconsistent Axes

X Before

After

System Error Rate

System Error Rate

100

80

20

60

40

jt

40

60

20

80

te)

Lis.

100

:

System A System B System C System D System E

Symptom

Harm

Fix

Higher is worse but drawn “up”;

Interpretation flips.

Align with domain conventions;

time right-to-left without cue.

add explicit cues if inverted.</pre></details>

## Slide 27 {#slide-27}

<a href="027.webp"><img loading="lazy" src="027.webp" width="1152" alt="Lecture 8, slide 27: Non-uniform Time Steps Drawn as Uniform"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Non-uniform Time Steps Drawn as Uniform

X Before

After

—

—

Jan1

Jan5

Feb 20

Feb 22

Jan1 Jan5

Feb 20 Feb 22

Symptom

Harm

Fix

Irregular timestamps plotted at

Distorts trends and durations.

Use true time scale; indicate

equal spacing.

gaps; consider event timelines.</pre></details>

## Slide 28 {#slide-28}

<a href="028.webp"><img loading="lazy" src="028.webp" width="1152" alt="Lecture 8, slide 28: Key Aspects of Effective Scientific Visualization"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Key Aspects of Effective Scientific Visualization

@ | caarity

© aul Encodings E 7 scales

4) Cd Color

© FE uncertainty

Show the message clearly

Use appropriate visual

Use consistent, well-chosen

Use perceptually uniform,

Show variability and

and avoid clutter.

encodings for the data type

scales and transformations.

color-vision-safe palettes.

uncertainty appropriately.

(eg,, bars for categories).

© vnctear

(x) Inappropriate

€©} Misteading scale

(x) Problematic colormap

€} incomplete

100

100

x

50

ty

50

v

5

10

5

20

Ah

A

B

G

Time

iv) Clear

© vepropriate

(vy) Appropriate scale

(v) Perceptually uniform

(v) Proper uncertainty

°

100

100

100

100

50

50

50

0

Mule

0

5

10

5

20

A

B

c

A

B

c

Do

Time

El

Native PDF text:
Peer Review
Rubric for
Figures</pre></details>

## Slide 29 {#slide-29}

<a href="029.webp"><img loading="lazy" src="029.webp" width="1152" alt="Lecture 8, slide 29: Common Visualization Antipatterns and Better Alternatives"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Common Visualization Antipatterns and Better Alternatives

@ Binning &amp; Smoothing

(2) Comparability Across Panels

(3) Annotation Quality

Use appropriate

bins and

° Covet bianed and smoothed &lt;a

Saati dtaton

D inconsistent scales Z) consistent scaes and colors

{x} ‘Unclear and missing context {v) (lar tite, abels and reference

‘Annual Temperature Trend

Dataset A

Dataset B

Dataset A

100

Sata ites

Reference period

100

100

&gt;

50

am

50

re

-

°

‘alata ‘ht

5

10

15

2

°

5

10

15

2»

ABC

ABC

ABC

ABC

°

2000 2005 2010 2015. 2020

Value

Value

Year

+ No clear title

‘+ Hides distribution structure

+ Appropriate bin width

+ Different y-scales make

Same y-scale across panels,

* Descriptive ttle

‘+ Smoothing can create false trends

+ Shows underying distribution

comparisons misleading

‘© Consistent colors and labels

‘+ Missing units and axis labels

‘© Units and labels

Inconsistent colors/labels,

for direct comparison

‘+ No context or reference

+ Reference line for context

o ieee Specifics

6 Model Reporting

e Layout &amp; Composition

Appropriate projection

Multiple metrics and

mimic” Q Se

iene

ox ©

proper calibration

} suteedantncnstent  ceoriaotandcearrierry

ool

Results

Key Results

100

30

fi

os

°

ie

— Model

g 05

— Model

Olu

0

5

io

5

20

=

100

Time

~ Baseline

—

=r

°

——_

ccracy

0s

a

0

100

50

100

05,

10

05.

10

al

—_——

°

Frscore

one

Value (units)

Recall

Recall

aac

auc

oss

Inappropriate projection

‘+ Suitable projection e.g, Equal Earth)

+ Only one metric reported

‘+ Multiple metrics (e.g, PR/ROC)

+ Overcrowded figure

* Misleading color scale

‘© No baseline or confidence

Inconsistent styles

* Clear layout and spacing

+ Perceptual uniform colors

+= Baseline for comparison

* Consistent colors and fonts

+ No scale or legend context

+ Clearlegend and units

+ May be over-optimistic

* Confidence intervals

+ Poor visual hierarchy

+ Logical visual hierarchy

Native PDF text:
Peer Review
Rubric for
Figures</pre></details>

## Slide 30 {#slide-30}

<a href="030.webp"><img loading="lazy" src="030.webp" width="1152" alt="Lecture 8, slide 30: Common"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Common

ualiza

What to

k Fo

Red flag (what you see)

Why it’s bad

Quick fix

Mini-visual hint

.

Hides patterns and

Aggregate the data

spaghetti lines

x)

overall trends

(bin/hex), use transparency,

aS ||

100

Outliers and structure

alpha, or small multiples.

100

jabs &gt;

AV ||

x

are invisible

90% interval

50

le

oe

Hard to read and interpret

50

50% interval

— Median

Instead of overlaid lines,

split into panels.

10

20

30

oO

10

20

30

3D for 2D

Perspective distortion

Use flat bars/lines.

bars/pies

misleads comparisons

Harder to read values

yl *-

all

Unnecessary chartjunk

wl @

Avoid 3D effects for simple tables.

“

100

Truncated bar

90

Exaggerates differences

iv] Bars must start at 0.

&amp;

baseline

80

Distorts perception

100

80

40

of relative magnitudes

60

60 =

lu

70

40

us

Vv

60

20

Truncated axis

Start at zero

§

(misleading)

(correct)

Normalize/index or facet.

400

10

Dual Y-axes

implies a (often false)

~s

tangled

400

correlation

Variable A

Variable B

200 =p

Py as

Different scales make

100

(index)

100

(index)

od

comparisons misleading

°

50

Pe mae

v

Hard to interpret

Use normalized scales or

°

ry

10

20

30°

o

10

20

30

0

10

20

30

side-by-side panels.

Native PDF text:
Checklist for Visualization Antipatterns</pre></details>

## Slide 31 {#slide-31}

<a href="031.webp"><img loading="lazy" src="031.webp" width="1152" alt="Lecture 8, slide 31: More Visualization Antipatterns: What to Look For and How to Fix Them"></a>

<details><summary>OCR · check against figure</summary><pre class="source">More Visualization Antipatterns: What to Look For and How to Fix Them

#

Red flag (what you see)

Why it’s bad

Quick fix

Mini-visual hint

* Non-monotonic

Use perceptually uniform,

Rainbow / Jet

luminance

color-vision-safe palettes,

.

oO

(eg, viridis, cividis, plasma).

palette

Creates false edges

Rainbow/jet (problematic)

and structure

Problematic for

ve Ue

color-vision deficiency

Sf

(cvb)

Mul °

Viridis (perceptually uniform)

Color-only

Excludes color-vision

‘Add shape, line style, or labels.

Xd

deficient (CVD) users

&amp;

in addition to color.

@@x

encoding

Ae

Hard to distinguish

Color only (hard to tell)

one

aad

eee

groups in grayscale

Crd

ses

© Group

Less accessible and

ae

iol’

‘A Group B

less robust

‘Add shape/line style/labels

150

Invents artificial modes

Use consistent, well-defined

Unequal /

or gaps

bin widths and show sensitivity

x

hidden bins

100

150

ma

50

Misleads the viewer

¥

e

100

Unequal bins (misleading)

Hard to compare across

3

50

datasets

&amp;

0

a3

10

0

2

4

6

8

70

Value

Value

Equal bins (clearer)

Hallucinates structure

Break the line at gaps, fit by regime,

Aggressive

where there is no data

v)

and/or show raw data points

x

ea

smoothing

100

No data

a,

100

3

3

50

Creates false trends

3

g

‘Smoothed over gap (misleading)

across gaps

s

Underestimates.

3

50] poe Nodat ©

2010 2012 2014 2016 2018

uncertainty

wt

2010

2012

2014

2016

2018

Break line at gap (correct)

Native PDF text:
Checklist for Visualization Antipatterns</pre></details>

## Slide 32 {#slide-32}

<a href="032.webp"><img loading="lazy" src="032.webp" width="1152" alt="Lecture 8, slide 32: More Visualizatio:"></a>

<details><summary>OCR · check against figure</summary><pre class="source">More Visualizatio:

at to Look

Red flag (what you see)

Why it’s bad

Quick fix

Mini-visual hint

.

Hides unce

Show the distribution and

Means without

uncertainty.

30

spread

variability, and distribution

60

Can be misleading

60

40

(overconfidence)

40

20

Masks outliers and group

20

Mean only

Boxiviolin + jitter

differences

a §

(incomplete)

(show n)

A

8

c

A

Use a true time scale and

Irregular time

Distorts duration and rate

iv)

of change

mark gaps.

shown regular

Implies data exists when

30

20

No data

v

there are gaps

20

bee kK,

—

10

a

Can hide missing periods

10

Jan Feb Mar Ape May

Jan

Mar

May

True time scale

Jan

Feb

Mar

Apr May

or irregular sampling

SF Feb

Apr

Jun

Sep

Irregular sampling

shown as regular

with gaps marked

Auto-rescaled

Different axis scales make

Use shared axes (and, if needed,

‘comparisons invalid

shared colorbars).

Sitec

Site A

Site B

Site ¢

small multiples Sten sies

40

Patterns can look larger

50

5

2

or smaller than they are

lain lala

Different y-scales

Shared y-scale

°

0

viewer may draw the

(correct comparison)

0

100

10 0

10

wrong conclusion

100

10 0

10

(misleading)

Mismatched

Same colors represent

Use one shared legend or clearly

Panel A

Panel B

different values

labeled per-panel ranges.

legends across

Panel A

Panel 8

100

Misleads the magnitude

Be. Be

panels

50

and comparisons

50

Hard to compare patterns

Different legends

Shared legend / same range

across panels

°

(misleading)

(correct comparison)

Native PDF text:
Checklist for Visualization Antipatterns</pre></details>

## Slide 33 {#slide-33}

<a href="033.webp"><img loading="lazy" src="033.webp" width="1152" alt="Lecture 8, slide 33: More Visualization"></a>

<details><summary>OCR · check against figure</summary><pre class="source">More Visualization

What to Look Fi

Red flag (what you see)

Why it’s bad

Quick fix

Mini-visual hint

Area/volume for

Humans perceive area

Use position or length;

and volume nonlinearly.

if using bubbles, scale by area

x)

iv)

20

@

magnitude

Overemphasizes

with a clear legend.

differences.

20

e

®

FS

°®

Can mislead by large

10

20

Area « value

amounts.

10

Radius « value

‘Area x value

o

(looks 4% larger)

(correct)

(misleading)

A

B

Raw counts

Larger populations/areas

Normalize (per capita, rate)

x)

dominate the map.

or use dot-density maps.

x]

iv)

choropleth

Misleading comparisons

across regions.

&amp; =

h

counts

counts

Hides true per-capita or

—=—_

=—

rate differences.

Cases per 100k

——

Raw counts

Per 100k population

°

00

1000

°

‘00

1000

°

50

100

(misleading)

(correct)

Wrong

Area, shape, and angle

Match the projection to the task

fit

distortions.

(equal-area, conformal, or azimuthal).

ff

-)\

©

projection

Misleads about relative

NG wE

Qa Ce

size and spatial patterns,

°G

Wy

Mercator

Can create false

Mercator

Mercator

Equal-area

Equak-area (eg. Albers)

conclusions.

(distorted areas)

Albers equal-area

(area distortion)

(correct for area)

(distorts area)

(preserves area)

(more accurate)

Unlabeled

Misleads about ratios

Clearly label the transform and base;

QO

and changes.

remove or avoid zero/negative values.

Od

1000

v)

ra

transforms (log)

100

Viewers may interpret

10

100

w

10

10

differences linearly.

10

°

bee”

ry

logescale__

o

Missing or unclear

10

&quot;2010

Es

ae

2010

mae

mie

2010 2012 2014 2016 2018,

transform information

10°

No indication of log scale

Labeled log scale

2010

2012

2014

2016

2018

(misleading)

(correct)

Native PDF text:
Checklist for Visualization Antipatterns</pre></details>

## Slide 34 {#slide-34}

<a href="034.webp"><img loading="lazy" src="034.webp" width="1152" alt="Lecture 8, slide 34: A Peer Review Rubric for Evaluating Figures"></a>

<details><summary>OCR · check against figure</summary><pre class="source">A Peer Review Rubric for Evaluating Figures

Core Encodings

Clarity

Encodings

Scales

|

Color

Uncertainty

truncated

Na

baseline

bad

EV

Ave

-) val”

a) Wert

—

zero

jaseline

good

Cael

“wld i.

lead

CVD-safe map

Data Representation

Trust &amp; Reproducibility

Binning &amp; Smoothing

|

Comparability Across Panels

Annotation teal,

D hccessibility

Y High contrast

Redundant cues

Provenance

Data source

Y Preprocessing notes

ht [w

Visible filter state

Interaction

© Stable scales for A/B

Reference title

Low-res raster

© Vector formats

ry Export Quality

2300 DPI

IL

reference 1

hi

X Cherry-picking

Datate (nits)

lw Ethics

X Unacknowledged limits</pre></details>

## Slide 35 {#slide-35}

<a href="035.webp"><img loading="lazy" src="035.webp" width="1152" alt="Lecture 8, slide 35: A Checklist for Spotting Antipatterns (1/2)"></a>

<details><summary>OCR · check against figure</summary><pre class="source">A Checklist for Spotting Antipatterns (1/2)

Red flag (what you see)

Why it&#x27;s bad

Quick fix

Mini-visual hint

Overplotting spaghetti lines

Hides patterns/outliers

Aggregate (bin/hex), jitter,

poe &gt;| |

alpha, small multiples

3D for 2D bars/pies

Perspective distorts

Use flat bars/lines

@ x-

v

Truncated bar baseline

Exaggerates differences

Bars must start at 0

Goox- §

vd

Dual Y-axes tangled

Implies fake correlation

Normalize/index or facet

doo X &gt; |! | v

Non-monotonic

Perceptually uniform

Rainbow/Jet palette

luminance; CVD issues

HOex- Mv

(e.g., viridis/cividis)

Color-only encoding

Excludes CVD users

Add shape/line style/labels

@e@x- @

Unequal/hidden bins

Invents modes

State bin rule; show sensitivity

wih.” X &gt; tile. v

(FD/Scott)

Aggressive smoothing

Hallucinates structure

Break lines; fit per regime;

LW? SLY

across gaps

show raw

Means without spread

Hides uncertainty/bias

CI/PI, box/violin + jitter, show n

°

X &gt; dfn v

10

Irregular time shown regular

Distorts duration

True time scale; mark gaps

X &gt; we coy

1&quot;

Auto-rescaled small multiples

Apples # apples

Lock shared axes/colorbars

Lx 4,

0

fa]

12

Mismatched legends

Misreads magnitude

One shared legend or

i

lo

ix&gt;

across panels

per-panel ranges labeled

(shared)</pre></details>

## Slide 36 {#slide-36}

<a href="036.webp"><img loading="lazy" src="036.webp" width="1152" alt="Lecture 8, slide 36: A Checklist for Spotting Antipatterns (2/2)"></a>

<details><summary>OCR · check against figure</summary><pre class="source">A Checklist for Spotting Antipatterns (2/2)

Red flag (what you see)

Why it&#x27;s bad

Quick fix

Mini-visual hint

Use position/length;

13

Area/volume for magnitude

Humans misjudge area

@x«-@-

if bubbles, scale by area

size ~1

area « value

14

Raw counts choropleth

Population/area bias

Normalize (per capita/rate)

Sx TR

or dot-density

Taw counts

per 100k

15

Wrong projection

Area/angle errors

Match task (equal-

area/conformal/azimuthal)

eed &gt; iy -

*

16

Unlabeled transforms (log)

Misreads ratios

Label base; remove &lt;0

,Xx&gt; fv

Togo

17

Tiny type/low contrast

Illegible in

212-14 pt print / 218-24 pt

x- Aav

print/projector

slides; WCAG contrast

Hover-only facts

Screenshots lose

°

18

Put units, n, filters on-canvas

oh. xo

etme v

(interactive)

meaning

19

Reference lines unlabeled

Ambiguity

Label what &amp; why

pean

x &gt; WHO2S ual

st

20

No provenance

Not reproducible

Caption: source, preprocess,

lah tes

v

colormap range, code hash

‘no context

sto, h=0.6, viridis,

[0-31 713249

Native PDF text:
Checklist for Visualization Antipatterns</pre></details>

## Slide 37 {#slide-37}

<a href="037.webp"><img loading="lazy" src="037.webp" width="1152" alt="Lecture 8, slide 37: Building Trust: A Checklist for On-Plot Provenance"></a>

<details><summary>OCR · check against figure</summary><pre class="source">Building Trust: A Checklist for On-Plot Provenance

¥ Colorbar Limits: For

heatmaps, show the min/max

¥ Units on Axes: Specify

|

values of the color scale.

units for all axes (e.g.,

“ug/m?&quot;, &quot;°C&quot;, “per 100k”)

logig | !0gi9 scale

v Transformations: If an axis

is transformed, state it

v¥ Sample Sizes: Add n per

Group A (n=128)

clearly (e.g., “log,, scale”).

group or series (e.g.,

“n=128&quot;).

—

—_—-------------

ms

v Labeled Reference Lines:

WHO limit = 25 g/m?

Explain what a reference line

95% Cl

means (e.g., “WHO limit = 25

yg/m&gt;&quot;).

¥ Interval Labels: Define

error bars with type and

level (e.g., “95%

1&quot;),

2020

2021

2022

2023

2024

Year

v Visible Filter State: For

Filters: EU, 2020-2024

dashboards, show active

filters as badges.</pre></details>

## Slide 38 {#slide-38}

<a href="038.webp"><img loading="lazy" src="038.webp" width="1152" alt="Lecture 8, slide 38: The Path to Excellent Visualization"></a>

<details><summary>OCR · check against figure</summary><pre class="source">The Path to Excellent Visualization

SF

Avoiding antipatterns is the first

step. The goal is not just to be

correct, but to be clear, insightful,

~~

and honest. Excellent visualization

accelerates discovery and builds

Ss,

trust in science.

A</pre></details>

## Slide 39 {#slide-39}

<a href="039.webp"><img loading="lazy" src="039.webp" width="1152" alt="Lecture 8, slide 39: Homework"></a>

<details><summary>PDF text</summary><pre class="source">Homework


       Papers to read:



            Franke, L., &amp; Haehn, D. (2020).https://doi.org/10.3390/informatics7040037 Modern Scientific Visualizations on the
          Web. Informatics, 7(4), 37. https://doi.org/10.3390/informatics7040037


            Kevin Gee (2017).https://kevingee.biz/seven-anti-patterns-for-analytics- Seven Anti-Patterns for Analytics Dashboards and Some
                                                                                                                                                                                                                                dashboards-and-some-alternatives/Alternatives. https://kevingee.biz/seven-anti-patterns-for-analytics-
            dashboards-and-some-alternatives/</pre></details>


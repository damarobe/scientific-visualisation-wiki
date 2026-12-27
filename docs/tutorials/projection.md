# Inspect a three-variable projection

A pairwise scatterplot discards the third spatial coordinate. In this synthetic helix, the first and last points have similar horizontal coordinates and different heights. Rotate the 3D view to test whether an apparent overlap in the planar projection means the observations coincide in space.

<button type="button" id="loadProjection">Load linked views</button>
<label>Rotation <input id="rotation" type="range" min="0" max="360" value="0"></label>
<div id="plane"></div><div id="volume"></div><p id="projectionStatus" role="status"></p>

The plane shows a projection of the x–z coordinates after rotation about the vertical axis. The 3D view retains y, the vertical coordinate. Hover over the planar points to inspect their record indices. If WebGL is unavailable the planar chart and rotation control remain usable.

[Multivariate observations](../lectures/l7.md)

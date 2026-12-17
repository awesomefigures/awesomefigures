# Mathematical and numerical validation

## Definitions and methods

- Encoded sRGB triples are in [0,1]^3; IEC 61966-2-1 transfer functions
  decode to linear-light RGB. D65 is the adopted sRGB white point.
- Relative luminance Y = 0.2126 R + 0.7152 G + 0.0722 B uses linear RGB,
  following WCAG 2.2. Contrast = (max(Y1,Y2)+0.05)/(min(Y1,Y2)+0.05).
  This is defined for opaque colors or already-composited appearances.
- OKLab coordinates (L,a,b) use Ottosson's 2020 D65 linear RGB matrices and
  cube roots; OKLCH uses C = sqrt(a²+b²), h = atan2(b,a) in degrees.
  L is not relative luminance. Hue is undefined for C=0.
- OKLab Euclidean distance is an approximate perceptual metric; it is
  not CIEDE2000 or a standardized universal distinguishability threshold.
- OKLCH gamut mapping holds L,h fixed and searches along the chroma ray
  from neutral to requested C with 48 bisections. Feasible candidates are
  retained; no proof of global maximum or unique optimum is asserted.
  Neutral endpoints are exact, and numerical boundary clipping is bounded.
- For contrast-controlled grids, adjacent ratio r leads to Y_k =
  (Y_0+0.05) r^(-k) - 0.05. The original fixed-Y solver is preserved;
  chroma may be reduced to fit sRGB. Impossible ladders raise ValueError.
- Alpha in an explicitly selected space satisfies T = αS + (1−α)B.
  The analytical inverse is feasible iff every component of S is in [0,1].
  Linear-light compositing decodes before blending and encodes after.
  Encoded blending models common renderer behavior; verify a target backend
  for exact appearance. Infeasible compensation uses clipping or a local
  OKLab error-reduction heuristic, not a global minimizer.
- Greedy categorical selection discretizes hues and lightness; it picks
  the highest background contrast as its seed, then maximizes minimum
  distance from chosen candidates. Constraints filter feasible candidates
  and failed separation raises an error. Complexity O(Mk) distances for
  M candidates, k selected, after gamut mapping. It is not a globally
  optimal continuous palette or a CVD-optimal one.
- Sequential and diverging ramps control requested OKLab L; they do not
  guarantee monotone WCAG luminance or uniform perceptual increments.
- Machado et al. CVD simulation is performed by Colorspacious and clipped
  for display; severity ranges from 0 to 100. It cannot certify accessibility.

## Evidence

Run `python experiments/experiment002/validate.py`. The stored
`experiments/experiment002/results/numerical.json` contains 1,000 seeded
sRGB round trips and 504 fixed gamut-map evaluations. Maximum encoded
roundtrip error: 1.67e-16; maximum OKLab-to-linear RGB roundtrip error:
2.35e-7; maximum mapped OKLab L error: 6.53e-9. The tests use fixed published
primary-color OKLab values, independent analytical WCAG and blend cases,
and a randomized roundtrip. Tolerances are absolute: 5e-8 on reference
coordinates, 3e-7 on the rounded forward/inverse matrices, 2e-7 on mapped
lightness. The experiment is not a formal bound over the continuous domain.

The example candidate palette has minimum ordinary OKLab distance 0.191,
but simulated deuteranopia distance only 0.0128: a concrete counterexample
to treating ordinary perceptual separation as universal accessibility.
Use redundant encodings (line style, markers, labels). Quantization to hex
can perturb contrast; the numeric results retain unquantized RGB.

## Scientific references

- IEC 61966-2-1:1999, sRGB.
- W3C. Web Content Accessibility Guidelines 2.2, relative luminance and
  contrast ratio definitions: https://www.w3.org/TR/WCAG22/.
- Ottosson, B. (2020). A perceptual color space for image processing:
  https://bottosson.github.io/posts/oklab/.
- Machado, G. M., Oliveira, M. M., Fernandes, L. A. F. (2009).
  A physiologically-based model for simulation of color vision deficiency.
  IEEE TVCG, 15(6), 1291–1298. doi:10.1109/TVCG.2009.113.

CIELAB/XYZ/CAM02-UCS transformations are deliberately not reimplemented:
future algorithms can use a validated dependency where their appearance
model is actually needed. No ICC/device-specific printing simulation is
claimed.

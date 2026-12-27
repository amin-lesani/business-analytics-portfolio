# Digital Image Processing: Compression and Segmentation

**Domain:** Computer science, classical computer vision, signal processing  
**Tools:** Python, NumPy, scikit-image, Matplotlib, Jupyter  
**Context:** Collaborative University of Oulu coursework, 2026

## Image compression

The team exercises explored lossless run-length coding of image bit-planes and transform-based compression. We implemented encoding and decoding routines, compared the compressibility of bit-planes and examined the relationship between retained DCT coefficients and reconstruction quality.

The key engineering tradeoff is that compression performance depends on image structure and the selected representation. Lossless reconstruction can be assessed with round-trip equality, whereas lossy transform coding requires an explicit quality-versus-size tradeoff.

## Image segmentation

The team explored grayscale intensity thresholding, including manual thresholds and Otsu's automatic threshold, followed by morphological operations for cleaning foreground masks. We also examined edge-based approaches using Sobel and Canny.

Thresholding is effective when foreground and background intensities separate well; uneven illumination or overlapping intensity distributions can make global methods unreliable. Morphology helps remove small artifacts and fill holes, and boundary overlays support qualitative inspection.

## Scope

These are collaborative learning exercises, not a deployed image-processing system. The original course notebooks, assessment prompts, supplied images, other students' identifying information and full group code are not reproduced here. A self-contained demonstration on independently chosen or synthetic images would be a useful next step for the portfolio.

Reference documentation: [scikit-image](https://scikit-image.org/docs/stable/).

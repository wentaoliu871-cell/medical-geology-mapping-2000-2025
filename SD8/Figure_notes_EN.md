# Reading the figures

See [Data index](Data_index.csv) for the files supplied here. R numbers identify the underlying sources listed in [Source keys](Source_keys.csv). A suffix after a hyphen identifies a record within that source. Original database exports and full texts remain subject to the access conditions of the providers.

[Fig. 18 with IDs](Fig18_numbered.pdf) · [Fig. 20 with IDs](Fig20_numbered.pdf) · [Parameters and data](Figure_parameters_EN.csv)

## Fig. 16. Co-authorship and citation ranks

Panel a counts 13 authors and 7 pairs in the metals group and 6 authors and 3 pairs in the groundwater group. Line widths distinguish 3 and 4 joint works. Arc height has no quantitative meaning. Read positions from left to right in R134. The 1,200 × 822 canvas uses the top left as origin, with x increasing rightward and y downward.

Panel b requires accessible original texts and WoS citation counts on 28 November 2026. It shows 12 and 22 papers against first publication year. Close points in a year are offset horizontally. One paper from each of the five highest-ranked study families in each group is filled (display flag 1). Others are open (0). Groundwater ranks 5 and 6 tie at 53 citations and follow table order. Rows do not correspond one-to-one. The two Fig16 ranking tables list titles, first authors, families and citations.

## Fig. 18. Co-citation

Outer labels give the last two digits of R IDs for the 90 references. R13 and R14 identify Håkanson and Müller, co-cited in 493 WoS works. Circle area represents citing works. Arc width represents works citing both ends. Each citing work counts once per undirected pair. Segments and gaps serve layout only. Clusters 1, 4, 7, 2 and 3 concern risk indices, soil metal sources, soil pollution and risk, groundwater arsenic sources and transport, and anomaly detection, respectively. Gray denotes other clusters. Cluster descriptions summarize their principal themes.

Hover over nodes and links in the standalone SVG for references and counts. Use R136 and R135 to identify highly cited sources within groups, coordinates and radii. The canvas is 1,410 × 1,146 with the same origin as Fig. 16.

## Fig. 20. Bibliographic coupling

The 78 centers on the numbered plot match the manuscript plot. Numbers 01–78 correspond to B01–B78. The 158 undirected arcs require at least 9 shared references and cosine similarity ≥0.34. Wider arcs mean more shared references. Sharing does not imply mutual citation, collaboration or causation.

Outer bar length equals 0.23 times weighted degree, the sum of shared counts over qualifying incident edges before selecting the top 90 candidates. Arc width is 0.50 plus 0.053 times the shared count in SVG units. A reference may count for several pairs. Weighted degree differs from citation count and list length.

The 14 segments are connected components. Within a component, nodes alternate from the center by weighted degree. Distances are schematic. Five large groups and the European farmland group are labeled. The other eight components have separate segments. A theme label does not establish common methods or conclusions.

R138 lists clusters, references, weighted degree, examples and circular order. The 1,200 × 964 canvas uses the same origin as Fig. 16. In R244, a and b are work IDs, w is shared count and cos is cosine similarity. Hover over bars, points and arcs in the standalone SVG.

| Pair | Topic | Shared references |
| --- | --- | ---: |
| B01–B02 | River radioactivity and pollution | 88 |
| B06–B07 | Mining pollution and environmental impacts | 105 |
| B09–B10 | Ecological risk of sediment metals | 69 |
| B11–B24 | Groundwater fluoride and hydrochemistry | 57 |
| B12–B23 | Groundwater and chronic kidney disease of unknown etiology | 26 |
| B15–B20 | Elements in European agricultural soils | 28 |
| B18–B28 | Soil selenium distribution and bioavailability | 20 |
| B19–B22 | Mangrove metal pollution and biological response | 56 |
| B26–B27 | Strontium isotopes and provenance | 18 |
| B30–B31 | Multi-element anomalies and exploration | 45 |
| B40–B42 | Fractals and anomaly detection | 28 |
| B56–B57 | Background in Carajás, Brazil | 31 |
| B63–B64 | Sediment metal and radiological risks | 56 |
| B70–B76 | Groundwater arsenic distribution and migration | 22 |

The text discusses five pairs. The table also gives B70–B76 and the pair sharing the most references in each of eight further components.

## Fig. 22. Uncertainty and external validation

The two ASCII grids in BGS_SedGC_500m As_grid.zip have 1,310 columns and 2,428 rows at 500 m resolution. Excluding −9999 leaves the same 970,377 cells in each. The 5th, 50th and 95th percentiles are 2.34, 12.12 and 46.31 mg/kg for estimates and 27.19, 27.74 and 30.83 mg/kg for interpolation standard deviations. Separate empirical percentile scales saturate at the ends. Blank areas lack data. Color depth cannot compare absolute values between maps. Model uncertainty differs from prediction error measured at independent sites.

Panel b follows Table 6 of Bretzler et al. (2017). At cutoff 0.2, 40 of 44 exceedances were detected and 4 missed. Among 270 non-exceedances, 105 were correctly classified and 165 were false alarms. These are records. The number of independent wells cannot be inferred. This case is separate from the UK maps.

| Stage | Random variation | Measurement error | Systematic bias | Knowledge gap | Check |
| --- | --- | --- | --- | --- | --- |
| Observation | Within-site fluctuations | Replicate analysis | Accessible sites favored | Poorly known baseline | Resampling and standards |
| Prediction | Fine-scale heterogeneity | Position error | Regional transfer bias | Model structure | Spatial blocks and external tests |
| Exposure | Daily water intake | Recall | Alternative sources missed | Pathway parameters | Match people and samples |
| Action | Submission behavior | Retest misclassification | Selective follow-up | Behavioral mechanisms | Track submission and switching |

These four uncertainty types may overlap. See R250 for propagation criteria.

BGS_SedGC_500m, Open Government Licence. Contains British Geological Survey and Geological Survey of Northern Ireland materials ©NERC [2016].

## Fig. 23. Retrospective ranking and observations

Panel a uses the 479 cells and uncalibrated scores from the Fig. 8 stratified random holdout. High means arsenic >10 µg/L. Scores decrease with rank and ties enter together. The upper plot joins totals at tie-group endpoints. The lower plot shows corresponding scores. Fig23/R254 gives grouped values. Under random ordering the expected count is the selected count times 237/479. The first 240 include 196 high cells. The dashed guide illustrates reading the plot without prescribing a budget or cutoff. Cell scores are not well-level probabilities.

See SM5 and Section 4.4 for local validation by region, aquifer and depth, probability calibration, the fixed-cost expected-yield argument and stratified random checks for missed exceedances. The theoretical table covers 101 points from 0 to 1 by 0.01. Compare confirmed exceedances per 100 completed tests, completion rates and actual costs and assess nonresponse.

Panel b follows the same 242 people in Araihazar after switching to low-arsenic deep community wells. Mean creatinine-corrected urinary arsenic adjusted for age, sex and BMI fell from 491 to 172 µg/g creatinine during multiple interventions. Panel c covers 1,743 New Jersey households targeted by distance to a previous high-arsenic well. Dark teal denotes submission, light teal request without submission and gray no request. There were 274 requests and 224 submissions, plus 6 samples from outside the notice group recorded separately. Notices were not randomized. Neither study tested this ranking.

## Display conventions

- Fig. 10 uses identical positions for 91 nodes and 213 links. Each cluster contributes the most frequent eligible term. Panel a adds cadmium, fluoride and stream sediment for 11 labels, compared with 8 in b. Label visibility does not determine network membership.
- Fig. 11 uses the maximum posterior topic and separate denominators of 12,033 English and 898 Chinese abstracts. The English heatmap has 59 columns, 354 cells and 10 displayed terms. The six-topic model failed both selection-stage stability criteria and is exploratory.
- Fig. 15 A and C label the leading 15 by affiliation counts plus one from each of two remaining communities. B uses the 15 highest sums over qualifying pairs, allowing multiple pairs per work. D includes 155 mapped regions. Missing links may indicate fewer than 10 joint works.
- Fig. 19 labels 01 and multiples of five on both axes of a 65 × 65 matrix with a tick per cell. Gray means same journal or below threshold. R137 lists journal IDs.
- Fig. 21 labels rounded weights of at least 1,000. All 49 cells retain color.
- S2 shows the 18 regions with at least 30 institutions having positive degree. R060 and region_colors_EN.csv cover all 114 region colors.
- Standalone SVGs provide hover information for keywords in Fig. 10, bars and cells in Fig. 11, journal pairs in Fig. 19, nodes and links in Fig. 20 and cells in Fig. 21.

## Fig. 11. Dominant topics

| Language | Counts in topic order | Shares in the same order |
| --- | --- | --- |
| English E1–E6 | 2,664 / 2,132 / 2,112 / 1,974 / 1,959 / 1,192 | 22.1% / 17.7% / 17.6% / 16.4% / 16.3% / 9.9% |
| Chinese C1–C3 | 406 / 265 / 227 | 45.2% / 29.5% / 25.3% |

## Fig. 21. Fractional citation weights

Rows cite columns. Each work–journal pair is split equally among category combinations. Values are rounded to integers.

| Citing field | Environmental sciences | Multidisciplinary geosciences | Geochemistry and geophysics | Water resources | Multidisciplinary sciences | Environmental engineering | Soil science |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Environmental sciences | 34,859 | 6,699 | 6,484 | 5,943 | 4,561 | 5,017 | 3,396 |
| Geochemistry and geophysics | 3,630 | 2,874 | 4,124 | 867 | 781 | 559 | 619 |
| Water resources | 4,894 | 1,854 | 1,263 | 2,031 | 994 | 812 | 309 |
| Multidisciplinary geosciences | 3,318 | 2,545 | 2,073 | 1,242 | 845 | 483 | 372 |
| Environmental engineering | 4,136 | 850 | 790 | 824 | 633 | 723 | 395 |
| Multidisciplinary sciences | 2,897 | 598 | 440 | 615 | 597 | 426 | 254 |
| Toxicology | 2,210 | 286 | 313 | 285 | 232 | 306 | 200 |

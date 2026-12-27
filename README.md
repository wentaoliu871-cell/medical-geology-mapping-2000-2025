# Medical geology and geochemical mapping, 2000–2025

Supplementary data and code for the review *From geochemical baselines to early warning of health risks: How geochemical mapping is driving a paradigm shift in medical geology (2000–2025)*.

[Download all folders as a ZIP](https://github.com/wentaoliu871-cell/medical-geology-mapping-2000-2025/archive/refs/heads/main.zip) · [Browse the file index](SD8/Data_index.csv) · [View the spatial validation code](SD6/Assam/validation.py)

The review covers 12,965 publications and examines 36 primary studies in detail. The ten folders (SD1–SD10) contain 135 files. Browse them online or use **Code → Download ZIP** and extract the downloaded archive. The file index describes the other 134 files. Paths in the index are relative to the data group in the first column.

## Contents

| Group | Contents |
| --- | --- |
| [SD1](SD1/) | Database search strategies and retrieval counts |
| [SD2](SD2/) | Record consolidation, bibliographic eligibility and field checks |
| [SD3](SD3/) | Five-dimensional scoring criteria, scores and assessment sources |
| [SD4](SD4/) | Thematic assessment and inclusion decisions |
| [SD5](SD5/) | Work identifiers, titles and links between source records and works |
| [SD6](SD6/) | Study classifications, supporting sentence numbers, bibliometric results and case reanalysis |
| [SD7](SD7/) | Evidence extracted from the focal studies |
| [SD8](SD8/) | Figure parameters, supplementary figures and the file index |
| [SD9](SD9/) | Institution identification and affiliations by work |
| [SD10](SD10/) | Institutional collaboration data and an [interactive network](SD10/Institutional_network.html) for local viewing |

## Reproducing the Assam analysis

Download `Grid_250m_As_JG_predictor2.csv` from [Nath (2022), HydroShare](https://doi.org/10.4211/hs.d4f4b7601c694667bdf62a7826cad1a6) and place it in `SD6/Assam/`. With NumPy, pandas, pyproj and scikit-learn installed, run `python SD6/Assam/validation.py` from the extracted folder containing SD1–SD10. The script checks the source file and compares random and spatially grouped validation using the perturbed public coordinates. See [SD6/Assam](SD6/Assam/) for the source information and results.

## Methods and provenance

GPT and Qwen models assisted with literature assessment and classification. ChatGPT and Codex assisted with analysis code and figure preparation. Supplementary Methods SM2, SM3 and SM6 in the accompanying review describe these procedures and their limitations. The archive excludes original database exports and full texts.

| Metadata | Details |
| --- | --- |
| Authors | Wentao Liu¹, Shuyun Xie¹, Chenghao Lu¹, Yuqi Zhang¹, Chongzhao Xu¹, Sen Yan¹, Huan Tian² |
| Affiliation 1 | State Key Laboratory of Geological Processes and Mineral Resources, School of Earth and Planetary Sciences, China University of Geosciences, Wuhan 430074, China |
| Affiliation 2 | School of Materials Science and Chemistry, China University of Geosciences, Wuhan 430074, China |
| Keywords | Medical geology, geochemical mapping, geochemical baselines, first and second environments, drinking-water exposure, spatial validation |
| Literature coverage | 2000–2025 |
| Archive date | 16 December 2026 |
| Languages | English, with original Chinese search expressions in [SD1/CNKI_search_syntax.csv](SD1/CNKI_search_syntax.csv) |
| Programming language | Python |

The SHA-256 checksum of the [original submission archive](https://github.com/wentaoliu871-cell/medical-geology-mapping-2000-2025/blob/513070fddaabc236ab60000ecae189562a633bcc/Supplementary_Data.zip) (`Supplementary_Data.zip`) is `0d439a5d635d5b057fa8d93ed469ae8c339cd5c5aae496d5ebf599acb65fcb7b`. This checksum applies only to the original submission archive. GitHub generates a separate ZIP for each repository snapshot.

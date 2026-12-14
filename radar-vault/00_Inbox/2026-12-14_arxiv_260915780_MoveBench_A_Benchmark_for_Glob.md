---
type: paper
created: 2026-12-14
tags:
- type/paper
- type/web-capture
status: draft
confidence: low
source: https://arxiv.org/abs/2609.15780
arxiv: '2609.15780'
authors:
- Justin Kay
- Shir Bar
- Ellen O. Aikens
- Martin Becker
- Francesca Cagnacci
- Juliet Cohen
- Scott W. Forrest
- Jessica Kendall-Bar
- Madeleine Lucas
- Macon Overcast
- Meredith S. Palmer
- Will Rogers
- Nicholas J. Russo
- Christian Rutz
- Larissa T. Beumer
- Michael Brown
- Ying-Chi Chan
- Sarah C. Davidson
- Diego Ellis Soto
- Anne G. Hertel
- Roland Kays
- Benjamin Koger
- Guram Mikaberidze
- Thomas Mueller
- Ruth Oliver
- Thorsten Papenbrock
- Robert Patchett
- Jared A. Stabach
- Dane Taylor
- Scott W. Yanco
- Sara Beery
fulltext: true
wiki_status: ingested
ingested_at: '2026-12-14'
ingested_hash: 905d66d6ad549afa3fdea6f912457087629363c0
---

# MoveBench: A Benchmark for Global-Scale Wildlife Movement Forecasting

> Nguồn: https://arxiv.org/abs/2609.15780 · arXiv:2609.15780
> Justin Kay, Shir Bar, Ellen O. Aikens, Martin Becker, Francesca Cagnacci, Juliet Cohen, Scott W. Forrest, Jessica Kendall-Bar, Madeleine Lucas, Macon Overcast, Meredith S. Palmer, Will Rogers, Nicholas J. Russo, Christian Rutz, Larissa T. Beumer, Michael Brown, Ying-Chi Chan, Sarah C. Davidson, Diego Ellis Soto, Anne G. Hertel, Roland Kays, Benjamin Koger, Guram Mikaberidze, Thomas Mueller, Ruth Oliver, Thorsten Papenbrock, Robert Patchett, Jared A. Stabach, Dane Taylor, Scott W. Yanco, Sara Beery · 2026-09-14 · NeurIPS 2026 Evaluations & Datasets Best Paper

## Abstract

Understanding and predicting wildlife movement is critical for ecology and conservation. While trajectory forecasting has advanced for human and vehicle movement, wildlife trajectories present distinct challenges: they are unconstrained in space, highly stochastic, and influenced by environmental conditions. We introduce MoveBench, the first large-scale benchmark for probabilistic wildlife movement forecasting, containing 2.6M GPS locations from 800 individuals across 110 species in 127 countries, paired with 1.7B environmental raster tiles capturing 160 covariates known or hypothesized to influence movement. We propose a probabilistic evaluation protocol for movement trajectory forecasts, addressing limitations of point-prediction metrics for inherently stochastic phenomena. Through comprehensive empirical evaluation of four method families across multiple temporal and spatial scales, we reveal that: (1) existing predictive methods generalize better to future timepoints than to unseen individuals, (2) deep learning approaches do not consistently outperform simpler baselines, and (3) environmental covariate selection significantly impacts performance. MoveBench enables standardized evaluation of movement forecasting methods and provides a foundation for methodological advances on this ecologically important task. The benchmark and codebase are available at https://data.csail.mit.edu/movebench.

## Toàn văn (arXiv HTML)

MoveBench : A Benchmark for Global-Scale Wildlife Movement Forecasting 
Justin Kay † † thanks: Correspondence to kayj@mit.edu $ˆ α , β $ Equal contribution within groups, alphabetically ordered Affiliation: MIT Shir Bar Affiliation: MIT Ellen O. Aikens Affiliation: University of Wyoming Martin Becker Affiliation: Marburg University, Hessian.AI Francesca Cagnacci Affiliation: Fondazione Edmund Mach, Research and Innovation Centre, Animal Ecology Unit Juliet Cohen Affiliation: Bren School of Environmental Science & Management, University of California Santa Barbara Scott W. Forrest Affiliation: Queensland University of Technology Jessica Kendall-Bar Affiliation: Scripps Institution of Oceanography, UCSD Madeleine Lucas Affiliation: Colorado State University Macon Overcast Affiliation: Smithsonian NCBI Meredith S. Palmer Affiliation: Yale Will Rogers Affiliation: Yale Nicholas J. Russo Affiliation: Harvard Christian Rutz Affiliation: University of St. Andrews Larissa T. Beumer Affiliation: UNIS Michael Brown Affiliation: Giraffe Conservation Foundation Ying-Chi Chan Affiliation: NTU Singapore Sarah C. Davidson Affiliation: Max Planck Institute of Animal Behavior Diego Ellis Soto Affiliation: UC Berkeley Anne G. Hertel Affiliation: Senckenberg Biodiversity and Climate Research Centre Roland Kays Affiliation: NCSU and NC Museum of Natural Sciences Benjamin Koger Affiliation: University of Wyoming Guram Mikaberidze Affiliation: University of Wyoming Thomas Mueller Affiliation: Senckenberg Biodiversity and Climate Research Centre Ruth Y. Oliver Affiliation: Bren School of Environmental Science & Management, University of California Santa Barbara Thorsten Papenbrock Affiliation: Marburg University, Hessian.AI Robert Patchett Affiliation: University of St. Andrews Jared A. Stabach Affiliation: Smithsonian NCBI Dane Taylor Affiliation: University of Wyoming Scott W. Yanco Affiliation: Smithsonian Institution Sara Beery Affiliation: MIT 
## 1 Introduction 
Figure 1 : MoveBench is the first global benchmark for animal movement forecasting. (A) The benchmark contains 2.6 million curated GPS locations from 800 individuals of 110 wildlife species, with observations from 127 countries spanning all continents, and (B) 1.7 billion raster tiles representing 160 associated environmental variables known or hypothesized to influence movement. (C) Five example species are shown that illustrate the diversity of wildlife movement: from northern elephant seals [ 65 ] and turkey vultures [ 30 ] that migrate thousands of kilometers over land and sea, to plains zebras [ 15 ] that migrate over land, to mew gulls [ 114 ] and water buffalo [ 104 ] that spend most of their lives centered around one location. (D) The predictive challenge is probabilistic forecasting : models map from an individual’s movement history, environmental conditions, and other covariates to a probability distribution over possible future locations of that individual at a specified time horizon. (E) The data in MoveBench covers 110 species across the tree of life with (F) movement patterns spanning over five orders of magnitude in spatial scale. Bars in (F) extend vertically from the median 1-hour movement distance to the median 7-day movement distance of each species. Trajectories in (A), silhouettes in (C), and bars in (F) correspond by color to species in (E). Movement is a fundamental process of life on Earth and is at the basis of key ecological functions, from pollination and nutrient cycling to disease transmission and carbon sequestration [ 239 , 169 , 308 ] .
Advancements in animal tracking technology
( e.g., GPS-based radio-telemetry [ 47 ] )
combined with real-time data transmission have allowed scientists to track and record wildlife movement at unprecedented scales and resolutions and for an increasingly diverse array of species [ 175 ] . This has catalyzed an explosion in animal movement data collection over the past decade, as evidenced by the over 12 billion logged animal locations on the animal tracking platform Movebank [ 230 ] .
This breadth of observational data has deepened our understanding of how and why animals move through the world [ 5 , 227 , 172 ] ,
helped prioritize areas for protection [ 32 , 226 , 149 ] , and informed strategies for mitigating human-wildlife conflict [ 129 , 32 , 31 , 253 ] .
Beyond observational insights, the ability to predict how future animal movement might respond to various changes in natural and built environments—for instance, how new roads or energy infrastructure may alter movement corridors, how changing land use may reshape landscape connectivity [ 66 , 75 , 153 ] , and how migratory routes may shift under climate change [ 151 ] —could revolutionize conservation decision making [ 127 , 312 , 74 , 118 , 87 , 342 ] . 

Currently, we do not have the ability to robustly
forecast animal movement.
While many methods have been proposed for analyzing animal movement data [ 108 , 12 , 232 , 243 , 183 , 14 , 182 , 231 , 269 , 288 , 53 , 86 , 152 , 334 , 82 , 104 ] , their predominant use in the literature is for
description, inference, and retrospective analysis rather than prediction [ 135 , 127 , 106 ] .
There is great potential for the field of movement ecology to move towards a predictive science, and growing interest in the development of predictive methods [ 105 , 104 , 269 , 311 , 60 , 277 , 135 , 280 , 106 ] .
To realize this potential, the field needs clear and shared definitions of success.
This requires benchmarking frameworks that evaluate models across the dimensions that matter for real-world use: different species, movement modes ( e.g., walking, swimming, flying), spatial and temporal scales, and environmental contexts.
No such benchmark exists for animal movement forecasting. 

Crucially, it is not possible to simply transfer lessons from other trajectory prediction benchmarks onto animal movement data. The most common trajectory data sources in the machine learning literature—human and vehicle trajectories—are fundamentally different, and in many ways simpler, than wildlife trajectories.
For instance, they are almost always map-aligned, i.e. , explicitly map-matched to known linear transportation infrastructures supporting human mobility,
allowing movement to be modeled as a simplified process evolving over a constrained set of
paths [ 242 , 348 ] . There are no such maps
for animal movement—in fact, discovering what routes are taken through a landscape is often an explicit goal of collecting the data in the first place [ 239 , 327 , 246 ] .
Further, existing trajectory forecasting benchmarks primarily evaluate only a single best-guess future trajectory with metrics such as average displacement error, rather than probabilistic forecasts representing the range of possible future trajectories. Animal movement is highly stochastic [ 252 ] , with several plausible futures at any given point in time, so accurate prediction requires both probabilistic forecasts and metrics that can assess the distribution of plausible futures.
Finally, animal movement is heavily influenced by
local environmental conditions [ 239 , 246 , 252 ] , and a key goal of forecasting is to predict movement under changing environments. Incorporating this environmental context into predictive methods requires synthesizing heterogeneous, multi-scale, multi-resolution, and time-varying data sources.
This relationship to covariates is a complexity missing from existing human and vehicle trajectory methods, and
addressing these challenges will require significant methodological innovation. 

We introduce MoveBench , the first large-scale benchmark dataset for animal movement forecasting. The dataset contains 2.6 million curated GPS locations from 147 observational movement studies, comprising 800 individuals of 110 wildlife species, with observations from 127 countries spanning all continents.
Alongside the GPS trajectory data, MoveBench incorporates 160 publicly-available and global environmental covariates, which are preprocessed into 1.7 billion environmental raster tiles comprised of over two trillion environmental measurements. We propose a set of metrics for evaluating probabilistic movement forecasting methods and conduct the first large-scale empirical comparison of predictive movement methods for this task. Our experiments demonstrate there is much room for improvement in probabilistic forecasting methods, particularly in out-of-domain generalization, covariate selection, and multiscale spatiotemporal reasoning.
Altogether, MoveBench represents both the largest dataset for animal movement forecasting in existence and the most extensive empirical comparison of animal movement prediction methods ever conducted, while providing a novel environmentally-conditioned probabilistic spatiotemporal forecasting challenge to the ML community.
The benchmark and codebase are publicly available, 1 1 1 https://data.csail.mit.edu/movebench/ enabling future research and methods development. 

## 2 Related work 
Compared to existing benchmarks for trajectory prediction (see Tab. 1 ), MoveBench offers innovations along three axes (for additional related work, see Appendix appendix A ): 

Data: MoveBench is curated from 147 existing, separately conducted movement studies (see Appendix appendix B for a full list). The data is more complex and heterogeneous than existing benchmarks focusing on human movement [ 247 , 205 , 365 , 362 , 54 , 203 , 364 ] : it is unconstrained in space, varies drastically in pattern and scale across species and geographies, and requires synthesizing large-scale geospatial datasets in order to provide methods with the environmental context needed to predict where animals will move [ 327 , 246 ] .
Further, existing large datasets with tracked animals do not support probabilistic movement forecasting—BEBE [ 150 ] is a benchmark for behavior classification in accelerometry data, and Noonan et al. [245] evaluates methods for space use estimation over a large collection of datasets, anonymizing both GPS locations and timestamps. 

Task: MoveBench focuses on probabilistic forecasting to reflect the inherently stochastic nature of animal movement (see Sec. 3 ). Prior work primarily evaluates forecasting based on either: (i) point-prediction metrics ( e.g. , L2 error between ground truth and predicted locations), which do not assess the quality of entire predictive distributions [ 306 , 307 , 256 ] , (ii) qualitative inspection [ 311 ] , or (iii) log loss [ 105 , 60 ] , which is probabilistic but cannot be used to compare across arbitrary model classes because it requires an explicit predictive density, which is unavailable for deterministic predictors and may be intractable for some methods.
As discussed in Sec. 5 , MoveBench introduces an evaluation methodology based on a proper scoring rule [ 125 , 343 ] called the energy score that enables robust evaluation of probabilistic forecasts from any trajectory prediction model [ 304 ] . 

Methods: We compare commonly-used and state-of-the-art methods for predicting animal movement, which model the movement process as a function of habitat selection , whereby an individual chooses where to go next based on environmental conditions at candidate future locations [ 108 , 12 , 105 , 60 ] coupled with their estimated movement capacity based on past movement. MoveBench enables empirical comparison at scale between these methods for the first time. 

Table 1 : Trajectory benchmarks. Prior large-scale trajectory benchmarks focus on predicting vehicle movement on roads. MoveBench expands this to enable probabilistic evaluation on a continuous global spatial domain $\mathcal{X}$ rather than point forecasts on a constrained road map. MoveBench also includes more classes with diverse movement patterns, more covariates that influence movement, and larger spatial and temporal ranges than prior work. IQR computed for per-trajectory cumulative distances and time ranges. 
| Benchmark | # GPS | # Class | # Cov | Dist IQR (km) | Time IQR (h) | Task | $\mathcal{X}$ | Probabilistic? |
|---|---|---|---|---|---|---|---|---|
| GeoLife [ 364 ] | 23.6M | 10 | 0 | 3 – 22 | 0.3 – 3 | Forecast, | Roads | |
| GeoLife [ 364 ] | 23.6M | 10 | 0 | 3 – 22 | 0.3 – 3 | Classify | Roads | |
| Porto [ 247 ] | 83M | 1 | 4 | 2 – 7 | 0.1 – 0.2 | Forecast | Roads | |
| T-Drive [ 363 ] | 790M | 1 | 0 | 860 – 2000 | 145 – 148 | Forecast | Roads | |
| WorldTrace [ 365 ] | 8.8B | 1 | 0 | 0.8 – 10 | 0.03 – 0.2 | Forecast | Roads | |
| MoveBench | 2.6M | 110 | 160 | 283 – 3500 | 818 – 8000 | Forecast | Globe | ✓ | 

## 3 Movement forecasting 
The high-level goal is to predict the next step an animal will take at any time point, given its movement history and current environment.
The following precisely defines this movement forecasting task (see Fig. 1 d), describing observed trajectories, forecast targets, and evaluation settings. 

Trajectory observations. We consider a spatiotemporal domain where $\mathcal{X}\subseteq\mathbb{R}^{2}$ and $\mathcal{T}\subseteq\mathbb{R}$ denote the spatial and temporal extents available to an animal, respectively.
For a single tracked animal, let
$\tau=\bigl((\ell_{n},t_{n})\bigr)_{n=1}^{N}$ denote an observed trajectory of length $N$ , where $\ell_{n}\in\mathcal{X}$ is the recorded location at observation time $t_{n}\in\mathcal{T}$ for $t_{1} 
Covariates. Each spatiotemporal point is associated with a set of covariates, i.e. a feature vector. These may include movement-, time-, and environment-derived features. Formally, we represent these features by a vector-valued spatiotemporal field
$c:\mathcal{X}\times\mathcal{T}\to\mathbb{R}^{K},$ 
where $K$ is the number of features. For any location–time pair $(\ell,t)\in\mathcal{X}\times\mathcal{T}$ , the vector $c(\ell,t)$ represents corresponding features.
$c$ 
can be evaluated for any observed point $c_{n}=c(\ell_{n},t_{n})$ with $n=1,\dots,N$ , or at any other location–time pair $(\tilde{\ell},\tilde{t})\in\mathcal{X}\times\mathcal{T}$ , including potential future locations.
See Tab. 2 for a summary of the covariates available in MoveBench . 

Forecasting task. We evaluate probabilistic movement forecasting at forecast horizons $\Delta>0$ . For a forecast origin $(\ell,t)$ , the prediction target at time horizon $\Delta$ is the animal’s location at time $t+\Delta$ , denoted $\ell_{t+\Delta}$ .
For an observed trajectory, define the history up to time $t$ by
$\tau_{\leq t}=\bigl((\ell_{i},t_{i})\bigr)_{i=1}^{n(t)}$ , with $n(t)=\max\{i:t_{i}\leq t\}$ representing the number of observed steps up to and including time $t$ .
Let $c_{\leq t}$ denote the covariate information available at forecast time $t$ , including environmental covariates at observed locations as well as potential future locations. 

Then, for a given forecast horizon $\Delta$ and origin time $t$ , a movement forecasting method estimates a conditional predictive spatial distribution
$P_{t,\Delta}(\,\cdot\mid\tau_{\leq t},c_{\leq t})$ 
over $\mathcal{X}$ representing the probability the animal will move to any spatial location at time $t+\Delta$ . 2 2 2 This is often referred to as a redistribution kernel in movement ecology [ 95 ] . In practice, for tractability, this is often defined over a reasonable spatial range surrounding the animal’s current location ( e.g. , within its 99th percentile displacement distance over the forecast horizon $\Delta$ ) rather than all of $\mathcal{X}$ .
Deterministic predictors are a special case where $P_{t,\Delta}$ is a point mass at a single predicted location. 

## 4 MoveBench 
MoveBench (see Fig. 1 ) contains 2.6 million GPS locations from 800 individuals of 110 wildlife species, accompanied by 1.7 billion environmental raster tiles. Here, we briefly describe how we select this data and construct the benchmark. More details can be found in Appendix appendix B . 

Trajectory curation. We aggregate trajectory data from: (1) the Movebank Data Repository [ 229 ] , a subset of data from Movebank [ 230 ] that have Creative Commons licensing, DOIs, and have already undergone some quality assurance and anomaly filtering, (2) a literature review of recent movement methods papers with empirical experiments on public data, and (3) a survey of domain experts through the Animal Movement Biodiversity Observation Network (Move BON) [ 228 ] .
This yields 147 raw trajectory datasets, from which we apply a coarse set of filtering criteria followed by manual curation (see Appendix appendix B for details and source acknowledgments). 

Table 2: Covariates in MoveBench . The benchmark includes 160 environmental layers representing context at observed trajectories and at candidate locations for future movement. Covariates are included as rasters, centered at observed GPS points and aligned across spatial and temporal scales. Resolution indicates the spatial extent represented by one pixel. Cadence indicates the temporal sampling rate. Movement- and time-derived covariates are also included for all observed and candidate locations. 
| Category | # Layers | Resolution | Cadence | Examples |
|---|---|---|---|---|
| Weather & climate | 51 | 30m – 28km | 1hr – 8d | Temperature, precipitation, wind, snow depth, land surface temperature, BioClim [ 221 , 93 , 359 ] |
| | | | | Temperature, precipitation, wind, snow depth, land surface temperature, BioClim [ 221 , 93 , 359 ] |
| Vegetation & land cover | 34 | 10m – 500m | 3d – 1yr | Vegetation cover, vegetation indices, land cover, distance to water [ 285 , 359 , 38 , 255 ] |
| | | | | Vegetation cover, vegetation indices, land cover, distance to water [ 285 , 359 , 38 , 255 ] |
| DEM | 4 | 30m | static | Elevation, slope, aspect, rugosity [ 89 ] |
| Marine | 6 | 250m – 28km | static – 30d | Bathymetry, distance to coast, sea surface temp, chlorophyll, surface current [ 52 , 157 , 62 ] |
| | | | | Bathymetry, distance to coast, sea surface temp, chlorophyll, surface current [ 52 , 157 , 62 ] |
| Human impact | 1 | 300m | annual | WCS Human Footprint Index [ 358 , 286 ] |
| Embeddings | 64 | 10m | annual | AlphaEarth Foundations [ 39 ] |
| Movement | 3 | – | – | Step length, turn angle [ 12 ] |
| Time | 4 | – | – | Time of day, day of year [ 104 ] | 
Covariate rasters. MoveBench contains 160 publicly-available environmental covariates that are known or hypothesized to influence movement (see Tab. 2 ). These include features from public environmental and climatic datasets [ 221 , 93 , 359 , 285 ] as well as learned geospatial embeddings from AlphaEarth [ 39 ] .
Covariates are included as $101\times 101$ pixel rasters, centered at observed GPS points and scaled to include appropriate spatial context for a given species and forecast horizon, as in previous raster-based work [ 105 ] (see Appendix appendix C ).
Because we evaluate each method at four different spatiotemporal scales (see Sec. 6 ), we include the full 160-layer raster stack at four different spatial resolutions for each of the 2.6M points in the dataset. In total, the benchmark therefore contains 10.4M raster stacks containing 1.6B individual raster layers representing over two trillion environmental measurements. This is at least four orders of magnitude larger than existing raster-based datasets for animal movement [ 105 ] , enabling evaluation of predictive methods at a drastically larger scale than was previously possible.
We also support raster-based versions of common movement- and time-derived covariates such as movement distance and time of movement. See Tab. 2 for a summary of all covariates and Appendix appendix C for the full set and acknowledgments. 

The use of rasters supports arbitrary definitions of candidate future movement locations (see Appendix appendix E ) as well as emerging raster-based methods [ 105 ] , but introduces significant engineering complexity. The key challenges involve querying, batching, aligning, and efficiently storing data of different spatial and temporal resolutions from large-scale satellite and climate reanalysis datasets, as well as efficiently loading data during training and evaluation.
Alongside the processed raster dataset, upon publication we release the MoveBench raster download and preparation pipeline as a Python package to support future research. 

Train and test splits. For each study, we construct one training set and two hold-out test sets representing a temporal split and an individual split, each capturing a distinct source of ecological variation.
The temporal split evaluates generalization to future time by testing on later observations from the same individuals in the training set, reflecting the challenge of predicting movement under changing environmental conditions and possibly different animal life stages.
The individual split evaluates generalization across animals by testing on individuals not seen during training, capturing behavioral and environmental heterogeneity among individuals of the same species but within the same population.
We select the held-out time points and individuals in order to mitigate train-test leakage; see Appendix Sec. B.3 .
In total, MoveBench contains 1,120,127 training points, 965,233 temporal test points, and 537,781 individual test points, with a per-study mean/std of
7,512 $\pm$ 10,819, 6,564 $\pm$ 10,148, and 3,612 $\pm$ 5,521 points, respectively. See Tab. 11 for a full breakdown. 

Figure 2 : Probabilistic forecasting metrics. (a) Consider an animal with two modes in its next-step movement distribution, i.e. it may travel to one of two regions with equal probability. A probabilistic forecast should try to reflect this, but L2-based metrics reward methods that instead deterministically predict the mean or median of the true movement distribution. (b) We see this empirically on MoveBench : according to expected L2 error, the best forecast is to always predict “don’t move”. This is not very useful in practice. (c) Proper scoring rules like the energy score reward accurate and calibrated probabilistic predictions. In (b) and (c), a “win” means that a method has the best score for the given metric on the temporal split for a single study at a particular time horizon. MoveBench -Mini. To enable quicker experimentation, we also make available a “mini” set of ten studies across taxonomic groups and movement types. MoveBench -Mini includes two migratory birds, two non-migratory birds, two migratory mammals, two non-migratory mammals, one marine species, and one terrestrial reptile. We report study specifics in Appendix Sec. B.5 . 

## 5 Metrics 
Animal movement is inherently probabilistic : future motion is often uncertain and multimodal, and thus forecasting methods are designed to return a distribution over possible next steps rather than a single best guess. To evaluate methods, we would ideally compare predicted distributions to the true distribution of the animal’s future movement, of which the observed movement is one realization. This is not possible with commonly used metrics for trajectory forecasting, such as average displacement error [ 306 , 307 , 256 ] , which evaluate each ground truth point against a single point prediction.
Further, it is well-known that optimizing distance-based point
prediction metrics rewards models that predict a central location
of the true distribution rather than its full shape
( e.g. , expected L2 error is minimized by
predicting a geometric median [ 73 ] ).
Thus, when several distinct future destinations are plausible, point prediction metrics can reward an averaged prediction that lies between modes, even if that location itself is implausible [ 332 , 125 ] . See Fig. 2 a. 

Proper scoring rules offer a robust framework for assessing the quality of probabilistic forecasts [ 343 , 124 ] . A scoring rule is a loss or utility function that can be used to compare predicted distributions with realized observations from a ground truth distribution. A scoring rule is proper if it is optimized by predicting the true target distribution rather than hedging toward the median or some otherwise strategically distorted forecast, addressing the problems of point prediction metrics described above (see Fig. 2 b and c). Negative log-likelihood (NLL) is one example of a proper scoring rule that is already used widely for comparing wildlife movement forecasts [ 105 , 60 ] .
However, a key limitation of NLL is that it requires access to predicted probability densities, preventing comparisons with deterministic baselines or more complex models where this is expensive or intractable to obtain. 

The energy score [ 124 ] is a proper scoring rule that is particularly well suited to evaluating trajectory forecasts for two reasons:
(1) It is multivariate, enabling evaluation on $\mathcal{X}\subseteq\mathbb{R}^{2}$ , and (2) it requires only samples from the predictive distribution, not access to the corresponding predictive density.
It is a popular choice for evaluating spatial probabilistic forecasts in other applications, such as weather forecasting [ 196 , 173 , 210 , 291 ] , and has recently been introduced for evaluating probabilistic vehicle trajectory predictions [ 304 ] .
We adopt it as the main evaluation criterion in MoveBench . 

For a given trajectory step $(\ell,t)$ 
and forecast distribution $P_{t,\Delta}$  (see Sec. 3 ), the energy score evaluated against $\ell_{t+\Delta}$ , the ground truth location at time $t+\Delta$ , is 

$\operatorname{ES}\!\left(P_{t,\Delta},\,\ell_{t+\Delta}\right)=\mathbb{E}_{X\sim P_{t,\Delta}}\bigl\|X-\ell_{t+\Delta}\bigr\|_{2}-\frac{1}{2}\mathbb{E}_{X,X^{\prime}\sim P_{t,\Delta}}\|X-X^{\prime}\|_{2},$ (1) 
where $X$ and $X^{\prime}$ are i.i.d. draws from the predictive distribution. Lower values are better. For a deterministic predictor, $P_{t,\Delta}$ is a point mass, so the $\operatorname{ES}$ reduces to the L2 error. 

Like many proper scoring rules, the energy score is a combination of two terms. The first can be interpreted as measuring the accuracy of a model, and is the average distance between the ground truth location and draws from the predictive distribution ( i.e. , the expected L2 distance). The second term can be interpreted as measuring the spread of a model, computed as half of the average distance between two separate draws from the predictive distribution, and encourages accurate representation of model uncertainty.
A model that is performing well will be both accurate and appropriately calibrated, resulting in a low energy score.
See Appendix appendix D for more details on its derivation. 

## 6 Experiments 
Baselines. We select a set of representative methods to benchmark on MoveBench , including both methods that are widely used in practice as well as recent methods incorporating deep learning. The methods are: (1) iSSF Linear , an integrated step selection function with a standard linear
combination of terms and their interactions [ 12 ] , (2) iSSF MLP , an iSSF with a multilayer perceptron to address nonlinearities and interactions, (3) deepSSF [ 105 ] , a CNN-based method that operates on spatial rasters, and (4) MoveFormer [ 60 ] , a transformer-based method that incorporates longer temporal context and is trained across studies/species.
As points of reference, we compare methods with two simple baselines: (1) don’t move , which always predicts that the animal does not move (i.e., $\hat{\ell}_{t,\Delta}=\ell_{t}$ );
and (2) correlated random walk (CRW) , which samples from the same parametric distributions used to select candidates for SSF-style methods.
We defer detailed descriptions to Appendix appendix E . 

Figure 3 : Main results. We report energy scores (lower is better, see Sec. 5 ), normalized by average movement distance at the study level to account for inter-study variation and aggregated by method (top) or taxonomic group and travel distance (bottom) (see Sec. 6 ). Top (Covariate comparison): For each model, we compare four different sets of input covariates on MoveBench -Mini: “env lite,” a small set of common covariates (NDVI and elevation for terrestrial studies, bathymetry and chlorophyll-a for marine studies); “env all,” the full set of 96 environmental covariates excluding AlphaEarth; AlphaEarth only; and AlphaEarth + “env all”.
We see that, on average across all methods, AlphaEarth covariates outperform environmental covariates, and that combining AlphaEarth with environmental covariates does not seem to add benefit for most methods.
These trends are not consistent across methods, however, and in particular iSSF MLP performs best when trained with environmental covariates. Bottom (Method comparison): We compare all methods across the entirety of MoveBench using AlphaEarth covariates (the best-performing set on average), aggregating studies by taxonomic group and median per-individual maximum movement distance. $n$ indicates the number of individuals in each panel. Most methods outperform simple baselines on the temporal split, but not on the individual split, indicating that it is more difficult to generalize to new individuals who were not present in the training set. deepSSF in particular shows a large generalization gap—it is the best-performing overall on the temporal split but worse than the CRW baseline on the individual split. More work is needed to develop methods that perform well across different generalization challenges. Figure 4 : Prediction probability surfaces. Qualitative examples of forecast distributions of
all four methods for all four timescales in our main experiments, for two sample points of two species (white stork [ 1 ] and jaguar [ 222 ] ).
The black dot represents the animals’ starting position and the black star represents their true end position at each time horizon.
The map (top row) shows Landsat RGB overlaid on Copernicus DEM for the spatial extent available at prediction time—notice that this varies with both study and timescale, and that data from some environmental layers is sometimes missing.
Heatmaps represent the log predicted probability that the animal moves to any spatial location at the next timestep.
Energy scores are displayed for each prediction, computed on the single sample (lower is better). Some methods’ predictions are highly influenced by environmental features ( e.g., iSSF, deepSSF), while others focus on broad spatial trends ( e.g., MoveFormer). Main results. We train and evaluate each baseline method at a fixed set of forecast horizons $\Delta~\in~\{\text{1 hour},\text{12 hours},\text{1 day},\text{7 days}\}$ , compute the energy score ( Eq. 1 ) for each test step at each forecast horizon, and compute a mean energy score for each time horizon for each study. 

We aggregate results across studies by either method ( Fig. 3 top) or species/range groups ( Fig. 3 bottom).
All reported results are macro-averages of per-study energy scores. However, because energy score scales with distance, animals that move longer distances on average would dominate a simple average energy score.
Before aggregating across studies we therefore first normalize each study by the average movement distance of the individuals in that study. We display the mean $\pm$ the standard deviation of these normalized energy scores over each grouping.
Note that normalizing by average movement distance is equivalent to normalizing by the energy score of the “don’t move” baseline (see Eq. 1 ), so “don’t move” always has a normalized ES of 1.
See Appendix appendix F for more details on evaluation methodology and complete hyperparameter settings. 

Covariate comparison. We first investigate performance of all methods on MoveBench -Mini using different sets of environmental covariates in Fig. 3 (top).
We compare the full set of covariates available in the benchmark (“alphaearth + env all”) with smaller sets to understand which covariates contribute positively or negatively toward forecasting performance for different models. We see that this is not consistent between models, and that more covariates is not always better, even for deep learning methods. For most methods, as well as on average, AlphaEarth features are the best-performing, while the MLP-based iSSF performs best with a combination of AlphaEarth and environmental covariates.
While it is not surprising that adding additional highly-correlated covariates to the linear model worsens performance,
The fact that combining both sources of covariates does not improve performance for other methods—in particular, the deep learning based methods deepSSF and MoveFormer—indicates that more work is needed to enable models to handle large complementary input sets, for instance with additional regularization.
Rankings of covariates remain fairly stable across the temporal and individual test splits.
Overall, this comparison and the lack of consistency across models point to the importance of covariate selection as a component of methods development. 

Method comparison. We then train and evaluate all methods on all 147 datasets in MoveBench using AlphaEarth features as covariates since they were the highest performing on average in the covariate comparison.
In Fig. 3 (bottom) we aggregate energy scores over studies based on broad taxonomic group and movement characteristics.
Distance-based groupings are based on the median per-individual maximum displacement of each study. See Appendix Tab. 11 for documentation of which study is assigned to which group. 

We see that no method is consistently best across all taxonomic-range groups or timescales. On in-sample individuals ( i.e. , the temporal split), most methods usually—but not always—outperform the simple correlated random walk (CRW) baseline, indicating they are leveraging environmental information to improve upon simple movement statistics.
deepSSF—the only method that makes use of full-raster spatial context during training—consistently performs the best on future points of training individuals, though MoveFormer is a very close second-best. All deep learning methods are inconsistent in whether or not they outperform a simple linear iSSF, indicating that deep learning on its own is not enough to guarantee better performance. 

We see that trained models generalize better to held-out points in time of individuals in the training set (top row of both plots) compared to held out individuals (bottom row of both plots).
For held out individuals, most methods do not consistently outperform the correlated random walk baseline.
Note that the movement parameters of the correlated random walk are also fit to individuals in the training data, so the CRW baseline faces distribution shift as well with held-out individuals. Therefore, methods that outperform CRW in-sample but underperform CRW out-of-sample appear to be leveraging environmental information in a way that is individual-specific and does not generalize well to new individuals. In particular, deepSSF experiences a large performance drop between the temporal and individual splits, making it the best performing for in-sample individuals but the worst performing for out-of-sample individuals.
This indicates that it has learned individual-specific features that are helpful in-distribution and harmful out-of-distribution. MoveFormer—the only method to condition on multiple past timesteps and to train across studies—has the best overall average performance across both hold-out sets. 

Qualitative analysis. In Fig. 4 we visualize example outputs from an iSSF model on two start points in the dataset to illustrate common qualities of predictive distributions. For each start point, we have a ground truth “next step” at each timescale {1 hour, 12 hours, 1 day, 7 days}. The plot shows methods’ predicted log probability of moving to any available location in the spatial extent. Notice that the spatial extent available to predictive methods increases with timescale according to the movement characteristics of the particular species—for white stork, a migratory bird, its 7 day spatial extent is $26\times$ its 1 hour spatial extent, covering a large swath of Northern African coastline.
We see that different methods incorporate environmental context as well as movement characteristics differently into their predictions—for instance, MoveFormer shows strong learned directionality in its predictions for both species, and most methods display a preference toward water for the jaguar. 

## 7 Discussion and Conclusion 
We introduce MoveBench , the first benchmark for global-scale probabilistic animal movement forecasting. The benchmark enables comparisons across the many axes of variation present in animal movement data, including diverse species, spatiotemporal scales, and movement types, and represents a key step towards advancing the state-of-the-art in animal movement forecasting. 

Research directions MoveBench highlights as key priorities. First, cross-individual generalization is a significant challenge across methods. Opportunities include adapting and developing OOD generalization methods, developing mechanisms to better capture individual variation across populations, and further investigating methods to learn movement patterns not just within but also across populations and species.
Additionally, there is potential to further improve prediction by incorporating additional biologically meaningful information into movement prediction, such as life history, individual ID, or inferred behavioral state, as suggested by recent ecology literature [ 277 , 278 ] .
We also show that covariate design and selection is a key component of performance. Opportunities include methods to automatically identify informative covariates per-species, further develop and improve environmental representations from geospatial foundation models with movement forecasting as a target, and address the tradeoffs between interpretability and predictive capacity when using black-box covariates.
Finally, investigating prediction with long context at any given time horizon could improve both accuracy and usability of forecasting models, by, e.g. , sharing information across spatial and temporal scales via memory (like MoveFormer) or spatial reasoning (like deepSSF). 

Opportunities to expand movement ecology benchmarking beyond MoveBench . We see several exciting future opportunities to build on MoveBench , including incorporating larger populations
to understand scaling laws in cross-individual generalization,
and expanding to cover an even broader set of species and regions.
In addition, expanding MoveBench to include additional target tasks such as behavior segmentation, corridor mapping, or home range estimation, would be particularly relevant for conservationists [ 244 ] . Finally, including additional modalities often captured concurrently, such as accelerometry, is an exciting avenue for the future of movement analysis. 

Limitations. MoveBench is designed for benchmarking probabilistic movement forecasting methods, and should not be used for drawing general ecological conclusions without further analysis.
Further, data is sourced from existing published movement studies, inheriting any existing taxonomic and geographical sampling biases, and some nuance is inherently lost when averaging across axes of biological variation in the data. 

## Acknowledgments 
We thank all data owners (see Appendix appendix B ), without whom none of this work would be possible. We also thank the organizers and members of Move BON for support and feedback; and Jonathan Potts, Johannes Signer, John Fieberg, Théo Michelot, Luca Borger, David Hofmann, and members of the Beery Lab at MIT for feedback on earlier drafts.
JK and SaB were supported by NSF award 2330423 and NSERC award 585136. JK was additionally supported by NSF fellowship award 2313998. ShB was supported by a CHE Fellowship for Marine Sciences. JKB was supported by NSF awards 1643532 and NSF 2333609. WR was supported by a Gruber Science Foundation Fellowship. NR was supported by the Harvard University Dean’s Fund for Competitive Scientific Research. RK was supported by National Aeronautics and Space Administration Award 80NSSC21K1182.
RYO was supported by the Kuni Endowed Junior Faculty Fellowship, Hellman Family Faculty Fellowship, and the University of California Early Career Faculty Research Excellence Award.
DT, GM, BK and EA were supported by the Wyoming Center for Wildlife, Technology and Computing (WyldTech).
MO was supported by the Smithsonian Didden Fellowship. CR acknowledges funding from the Gordon and Betty Moore Foundation (GBMF9881; GBMF 11414.01; GBMF12975), and CR and RP from the National Geographic Society (NGS-29784). SCD acknowledges funding from NASA’s Ecological Forecasting Program (80NSSC21K1182). 

## Appendix 

## Appendix A Additional related work 
Movement data. We focus on trajectory data, sequences of location-time tuples that record the movement of some object of interest over time. The most common trajectory datasets in machine learning are GPS “mobility traces” of vehicles and pedestrians, typically collected from onboard transmitters [ 247 , 205 , 365 ] , or social media check-ins [ 362 , 54 , 203 , 364 ] .
Locations are often projected onto a known transportation network/map, reducing the dimensionality of possible movement [ 242 , 348 ] . 

Animal movement data is difficult and costly to collect, clean, and prepare for analysis. Tag deployment often takes place in remote locations, may require veterinary expertise, and
typically requires government permits and approved ethical protocols.
Significant data cleaning is often required to deal with problems such as irregular or inaccurate data collection due to limited GPS reception [ 133 , 197 ] . Further, animal trajectory datasets are often analyzed together with environmental covariates such as land cover, elevation, temperature, precipitation,
or oceanographic variables, which must be derived and aligned from GIS layers, remote sensing products, or weather and climate reanalyses [ 327 , 246 ] . 

Analyzing and modeling movement. Advancements in machine-learning-based trajectory analysis have paralleled broader developments in sequence modeling. Early methods drew on statistical state-space and hidden Markov models, later adopting recurrent neural networks and LSTMs for direct sequence prediction [ 198 , 10 ] . More recent approaches use graph neural networks and transformer architectures to improve predictive performance on tasks such as next-step forecasting, multi-step trajectory prediction, and behavior classification [ 306 , 307 , 112 , 353 , 365 ] . 

In contrast, recent methods for wildlife movement have modeled the movement process as a function of habitat selection , whereby an individual chooses where to go next based in part on the environmental conditions at candidate future locations. Such methods are called step-selection functions [ 108 , 12 ] , and are most frequently implemented as a binary classification task where the objective is to differentiate between locations where an animal was actually observed and other nearby locations where it was not, based on environmental conditions.
A range of extensions have been proposed
for step-selection functions
to model additional movement processes, including changepoints and behavioral states [ 232 , 243 , 183 , 263 , 14 ] , individual differences or interactions between individuals [ 182 , 231 , 269 , 288 , 53 ] , irregular sampling [ 86 , 152 , 232 ] , and variation across time and space [ 334 , 182 , 82 , 104 ] . Newer methods have also proposed moving beyond linear models toward deep learning architectures [ 105 , 60 , 111 ] .
Recently, step-selection functions have been used to predict future movement and space use [ 311 , 280 , 309 , 270 , 153 , 66 , 354 ] , however analysis of their performance remains mostly qualitative and limited to a small number of case studies. Beyond step selection, there have been a small number of papers focused on forecasting movement for single studies, including southern elephant seals [ 215 ] , sika deer [ 178 ] , and migratory gulls [ 357 ] , though none have been assessed more broadly and compared across species. 

Evaluating predicted trajectories. Trajectory forecasting is commonly evaluated with point-prediction metrics such as the mean L2 distance between predicted points and their associated ground truth observation [ 306 , 307 , 256 ] .
However, when future movement is inherently stochastic, point prediction metrics are inappropriate and can reward models that hedge toward the mean or some otherwise strategically distorted forecast [ 124 , 125 , 316 , 126 ] . For this reason, probabilistic predictions are commonly evaluated with proper scoring rules , which assess the quality of an entire predictive distribution rather than only a single point forecast [ 125 ] .
For continuous outcomes, standard examples include the continuous ranked probability score (CRPS) [ 148 ] . 

Forecast evaluation in animal movement remains limited, often relying on qualitative inspection [ 311 ] or log loss [ 105 , 60 ] . While log loss is indeed a proper scoring rule, it requires a likelihood and therefore cannot be used across arbitrary model classes, including deterministic baselines. We therefore utilize the energy score [ 125 ] , a multivariate sample-based generalization of CRPS, as a probabilistic forecasting metric for wildlife movement data in MoveBench . 

Movement benchmarks. We provide a summary of existing trajectory benchmarks in Tab. 1 . Human and vehicle trajectory datasets including GeoLife [ 364 ] , Porto [ 247 ] , T-Drive [ 363 ] , and WorldTrace [ 365 ] have large numbers of GPS points, however apart from T-Drive they are quite short, spanning small distances and temporal extents. All human and vehicle trajectory datasets evaluate deterministic map-aligned predictions of future movement. The two existing benchmarks for animal movement data, BEBE [ 150 ] and Noonan et al. [245] , also do not support probabilistic forecasting. BEBE [ 150 ] focuses on behavior classification using animal-borne accelerometer tags and does not include GPS data, while Noonan et al. [245] anonymizes both GPS locations and timestamps. Neither includes environmental covariates. To our knowledge, MoveBench is the first benchmark that supports standardized evaluation of probabilistic animal movement forecasting with open-access GPS trajectories and environmental covariates. 

## Appendix B Trajectory datasets 
### B.1 Full list of included studies 
Table 3 : MoveBench studies included in the analysis. 
| Index | Study species | Authors | Data | License | N Indiv | GPS fixes | Median fix interval (min) |
|---|---|---|---|---|---|---|---|
| 1 | Mareca penelope | van Toor et al. [339] | Van Toor et al. [338] | CC0 | 6 | 42,660 | 61 |
| 2 | Anas platyrhynchos | Kleyheeg et al. [184] | Kleyheeg et al. [185] | CC0 | 6 | 3,740 | 60 |
| 3 | Anas platyrhynchos | van Toor et al. [337] | Matthes et al. [208] | CC0 | 6 | 3,987 | 360 |
| 4 | Anas platyrhynchos | van Toor et al. [336] | Van Toor et al. [340] | CC0 | 6 | 13,785 | 61 |
| 5 | Anser albifrons | Buitendijk et al. [41] | Buitendijk et al. [42] | CC0 | 6 | 22,337 | 60 |
| 6 | Anser albifrons | Kölzsch et al. [187] Kölzsch et al. [186] | Kölzsch et al. [192] Kölzsch et al. [191] | CC0 | 6 | 36,919 | 60 |
| 7 | Anser albifrons | Kölzsch et al. [187] | Müskens et al. [234] | CC0 | 6 | 13,297 | 60 |
| 8 | Anser anser | Buitendijk et al. [41] | Buitendijk et al. [42] | CC0 | 6 | 53,183 | 60 |
| 9 | Anser brachyrhynchus | Kölzsch et al. [189] | Kölzsch et al. [190] | CC0 | 6 | 9,149 | 60 |
| 10 | Anser fabalis | Piironen et al. [259] | Piironen et al. [260] | CC0 | 6 | 35,979 | 60 |
| 11 | Anthropoides virgo | Yanco et al. [361] | Batbayar et al. [23] | CC-BY-NC-4.0 | 2 | 12,826 | 67 |
| 12 | Anthropoides virgo | Yanco et al. [361] | Ilyashenko et al. [159] | CC-BY-4.0 | 1 | 374 | 1439 |
| 13 | Aquila nipalensis | Efrat et al. [81] | Efrat et al. [80] | CC0 | 6 | 60,623 | 60 |
| 14 | Ardea alba | Jennings et al. [171] | Jennings et al. [170] | CC0 | 6 | 44,661 | 60 |
| 15 | Ardea purpurea | Morganti et al. [225] | Morganti et al. [224] | CC0 | 1 | 1,969 | 60 |
| 16 | Branta leucopsis | Buitendijk et al. [41] | Buitendijk et al. [42] | CC0 | 6 | 29,165 | 60 |
| 17 | Branta leucopsis | Kölzsch et al. [188] | Cabot [46] | CC0 | 6 | 5,829 | 120 |
| 18 | Branta leucopsis | Kölzsch et al. [188] | Griffin [130] | CC0 | 6 | 7,509 | 120 |
| 19 | Branta leucopsis | Kölzsch et al. [189] | Kölzsch et al. [190] | CC0 | 6 | 6,299 | 60 |
| 20 | Branta leucopsis | Kölzsch et al. [188] | Van Der Jeugd et al. [335] | CC0 | 6 | 12,134 | 180 |
| 21 | Buceros bicornis | Naniwadekar et al. [236] | Naniwadekar et al. [235] | CC0 | 5 | 3,953 | 60 |
| 22 | Buteo lagopus | Pokrovsky et al. [264] | Pokrovsky et al. [265] | CC0 | 5 | 66,221 | 60 |
| 23 | Buteo rufinus | Friedemann et al. [110] | Friedemann et al. [109] | CC0 | 6 | 16,906 | 60 |
| 24 | Buteo swainsoni | Fleishman et al. [102] | Fleishman et al. [103] | CC0 | 6 | 7,305 | 60 |
| 25 | Cathartes aura | Mallon et al. [206] | Bildstein et al. [29] | CC-BY-4.0 | 11 | 131,764 | 60 |
| 26 | Cathartes aura | Dodge et al. [71] | Bildstein et al. [30] | CC0 | 5 | 22,506 | 180 |
| 27 | Cathartes melambrotus | Beirne et al. [26] | Christopher et al. [57] | CC0 | 4 | 23,145 | 60 |
| 28 | Ciconia ciconia | Acácio et al. [1] | Acácio et al. [2] | CC0 | 5 | 3,136 | 61 |
| 29 | Ciconia ciconia | Aikens et al. [7] | Fiedler et al. [98] Fiedler et al. [97] Fiedler et al. [96] | CC0 | 6 | 75,185 | 60 |
| 30 | Circaetus gallicus | Friedemann et al. [110] | Friedemann et al. [109] | CC0 | 6 | 26,302 | 60 |
| 31 | Coragyps atratus | Mallon et al. [206] | Bildstein et al. [29] | CC-BY-4.0 | 6 | 33,372 | 69 |
| 32 | Coragyps atratus | Holland et al. [154] | Holland and Byrne [155] | CC0 | 2 | 10,480 | 60 |
| 33 | Eudocimus albus | Kidd-Weaver et al. [181] | Kidd-Weaver et al. [180] | CC0 | 6 | 28,835 | 120 |
| 34 | Falco naumanni | Hernández-Pliego et al. [146] | Hernández-Pliego et al. [145] | CC0 | 6 | 1,967 | 60 |
| 35 | Grus grus | Yanco et al. [361] | Ilyashenko et al. [160] | CC-BY-4.0 | 6 | 3,960 | 1434 |
| 36 | Grus grus | Yanco et al. [361] | Žydelis et al. [366] | CC-BY-4.0 | 6 | 75,239 | 63 |
| 37 | Grus nigricollis | Yanco et al. [361] | Sherub and Wikelski [305] | CC-BY-4.0 | 4 | 22,830 | 60 |
| 38 | Grus vipio | Yanco et al. [361] | Batbayar et al. [24] | CC-BY-NC-4.0 | 3 | 31,731 | 61 |
| 39 | Gyps africanus | Spiegel et al. [318] | Spiegel et al. [320] | CC0 | 6 | 24,953 | 60 |
| 40 | Gyps africanus | Spiegel et al. [319] | Spiegel et al. [321] | CC0 | 2 | 9,858 | 60 |
| 41 | Gyps fulvus | Harel and Nathan [137] | Harel and Nathan [136] | CC0 | 4 | 13,239 | 60 |
| 42 | Hydroprogne caspia | Byholm et al. [43] | Byholm et al. [44] | CC0 | 5 | 27,655 | 60 |
| 43 | Larus argentatus | Anderson et al. [11] | Fifield et al. [99] | CC0 | 6 | 30,519 | 62 |
| 44 | Larus argentatus | Anderson et al. [11] | Ronconi and Taylor [283] | CC0 | 6 | 30,732 | 120 |
| 45 | Larus argentatus | Anderson et al. [11] | Ronconi and Shlepr [281] | CC0 | 6 | 28,174 | 63 |
| 46 | Larus canus | Garthe et al. [114] | Garthe et al. [113] | CC0 | 6 | 2,452 | 60 |
| 47 | Larus fuscus | Garthe et al. [116] | Garthe et al. [115] | CC0 | 6 | 1,713 | 59 |
| 48 | Larus marinus | Borrmann et al. [36] | Borrmann et al. [35] | CC0 | 6 | 10,613 | 60 |
| 49 | Larus smithsonianus | Gutowsky et al. [134] | Mallory et al. [207] | CC0 | 6 | 52,359 | 60 |
| 50 | Milvus milvus | Škrábal et al. [314] | Škrábal et al. [313] | CC0 | 6 | 2,329 | 120 |
| 51 | Morus bassanus | Jeglinski et al. [167] | Jeglinski et al. [168] | CC-BY-NC-4.0 | 6 | 8,970 | 60 |
| 52 | Morus bassanus | Warwick-Evans et al. [351] | Warwick-Evans et al. [352] | CC0 | 6 | 2,150 | 60 |
| 53 | Morus bassanus | d’Entremont et al. [76] | D’Entremont et al. [77] | CC0 | 6 | 3,384 | 61 |
| 54 | Mycteria americana | | Schweitzer et al. [292] | CC0 | 1 | 13,481 | 60 |
| 55 | Nucifraga caryocatactes | Sorensen et al. [317] | Graf et al. [128] | CC0 | 6 | 1,488 | 60 |
| 56 | Numenius arquata | Schwemmer et al. [294] | Schwemmer and Garthe [293] | CC0 | 6 | 31,290 | 60 |
| 57 | Pelecanus occidentalis | Geary et al. [119] | Geary et al. [120] | CC0 | 6 | 5,558 | 60 |
| 58 | Pelecanus occidentalis | Lamb et al. [194] | Lamb et al. [195] | CC0 | 6 | 27,725 | 90 |
| 59 | Pernis apivorus | Mirski et al. [220] | Byholm et al. [45] | CC-BY-NC-4.0 | 5 | 27,577 | 120 |
| 60 | Phoebastria irrorata | Dodge et al. [72] | Cruz et al. [69] | CC0 | 10 | 11,564 | 90 |
| 61 | Puffinus puffinus | Padget et al. [249] | Padget et al. [248] | CC0 | 6 | 3,486 | 60 |
| 62 | Puffinus yelkouan | Gatt et al. [117] | Lago et al. [193] | CC0 | 6 | 2,572 | 60 |
| 63 | Puffinus yelkouan | Pezzo et al. [258] | Pezzo et al. [257] | CC0 | 2 | 667 | 60 |
| 64 | Rhyticeros undulatus | Naniwadekar et al. [236] | Naniwadekar et al. [235] | CC0 | 1 | 1,266 | 60 |
| 65 | Sarcoramphus papa | Beirne et al. [26] | Christopher et al. [57] | CC0 | 3 | 20,434 | 60 |
| 66 | Thalassoica antarctica | Tarroux et al. [325] | Tarroux et al. [324] | CC0 | 6 | 2,274 | 60 |
| 67 | Tockus deckeni | Mertes et al. [216] | Mertes et al. [217] | CC0 | 6 | 68,753 | 64 |
| 68 | Torgos tracheliotus | Spiegel et al. [318] | Spiegel et al. [320] | CC0 | 3 | 13,691 | 60 |
| 69 | Tyto furcata | Wagner et al. [344] | Wagner et al. [345] | CC0 | 1 | 231 | 60 |
| 70 | Uria lomvia | Eby et al. [78] | Eby et al. [79] | CC0 | 4 | 967 | 60 |
| 71 | Acinonyx jubatus | Power et al. [272] | Power and Dell [271] | CC0 | 1 | 1,182 | 360 |
| 72 | Antilocapra americana | Aikens et al. [6] | Aikens et al. [4] | CC-BY-4.0 | 6 | 73,328 | 120 |
| 73 | Antilocapra americana | Aikens et al. [8] | Aikens et al. [9] | CC0 | 6 | 50,729 | 120 |
| 74 | Antilocapra americana | Hennig et al. [144] | Beck et al. [25] | CC0 | 6 | 25,845 | 240 |
| 75 | Ateles geoffroyi | Kays et al. [176] | Kays et al. [177] | CC0 | 6 | 8,191 | 60 |
| 76 | Brachylagus idahoensis | McMahon et al. [211] | McMahon et al. [212] | CC0 | 4 | 964 | 60 |
| 77 | Bubalus bubalis | Forrest et al. [104] | Forrest [107] | CC-BY-4.0 | 6 | 53,931 | 60 |
| 78 | Canis latrans | Prugh et al. [275] | Prugh [276] | CC0 | 12 | 42,045 | 240 |
| 79 | Canis lupus | Hebblewhite and Merrill [141] | Hebblewhite [143] | CC-BY-4.0 | 6 | 28,362 | 120 |
| 80 | Canis lupus | Latham and Boutin [201] | Latham and Boutin [202] | CC0 | 6 | 8,615 | 120 |
| 81 | Canis mesomelas | Borchering et al. [34] | Bellan and Getz [27] | CC0 | 6 | 60,475 | 60 |
| 82 | Capra hircus | Chynoweth et al. [58] | Chynoweth [59] | CC0 | 6 | 16,101 | 120 |
| 83 | Capreolus capreolus | – | EURODEER, Bondone | Not specified | 6 | 11,103 | 240 |
| 84 | Caracal caracal | Serieys et al. [295] | Serieys and Bishop [296] | CC0 | 6 | 11,743 | 180 |
| 85 | Cebus capucinus | Kays et al. [176] | Kays et al. [177] | CC0 | 6 | 6,091 | 60 |
| 86 | Cervus elaphus | Signer et al. [310] | | Not specified | 1 | 826 | 360 |
| 87 | Cervus elaphus | Ciuti et al. [61] | Boyce and Ciuti [37] | CC-BY-4.0 | 6 | 66,401 | 120 |
| 88 | Cervus elaphus | Eggeman et al. [85] | Hebblewhite et al. [142] | CC0 | 6 | 88,391 | 120 |
| 89 | Cervus elaphus | – | EURODEER, Alta Val di Non | Not specified | 6 | 51,666 | 60 |
| 90 | Capreolus capreolus | – | EURODEER, Val Rendena | Not specified | 6 | 17,075 | 180 |
| 91 | Connochaetes taurinus | Stabach et al. [322] | Stabach et al. [323] | CC0 | 15 | 177,521 | 60 |
| 92 | Crocuta crocuta | Cozzi et al. [67] | | CC0 | 6 | 19,996 | 120 |
| 93 | Equus burchellii | Bartlam-Brooks et al. [15] | Bartlam-Brooks and Harris [16] | CC0 | 6 | 36,766 | 60 |
| 94 | Equus ferus | Hennig et al. [144] | Scasta et al. [287] | CC0 | 6 | 25,628 | 240 |
| 95 | Gulo gulo | Glass et al. [122] | Glass and Robards [123] | CC0 | 3 | 6,584 | 80 |
| 96 | Hypsignathus monstrosus | Schloesing et al. [289] | Schloesing et al. [290] | CC0 | 6 | 1,426 | 60 |
| 97 | Leopardus pardalis | Wicks et al. [355] | Wicks et al. [356] | CC0 | 1 | 695 | 300 |
| 98 | Loxodonta africana | Benitez et al. [28] | | Not specified | 13 | 222,624 | 60 |
| 99 | Loxodonta africana | Thaker et al. [326] | Slotow et al. [315] | CC0 | 6 | 65,747 | 60 |
| 100 | Loxodonta africana | Wall et al. [347] | Wall et al. [346] | CC0 | 1 | 381 | 60 |
| 101 | Lynx rufus | Prugh et al. [275] | Prugh [276] | CC0 | 12 | 25,643 | 240 |
| 102 | Lynx rufus | Serieys et al. [297] | Serieys and Wong [301] | CC0 | 6 | 15,706 | 60 |
| 103 | Lynx rufus | Serieys et al. [300] | Serieys et al. [299] | CC0 | 10 | 48,201 | 60 |
| 104 | Martes pennanti | LaPoint et al. [199] | LaPoint et al. [200] | CC0 | 6 | 3,320 | 60 |
| 105 | Nasua narica | Kays et al. [176] | Kays et al. [177] | CC0 | 6 | 7,546 | 60 |
| 106 | Nyctereutes procyonoides | Toivonen et al. [331] | Toivonen et al. [330] | CC-BY-4.0 | 6 | 4,406 | 240 |
| 107 | Odocoileus virginianus | Egan et al. [83] | Egan et al. [84] | Not specified | 11 | 24,475 | 60 |
| 108 | Odocoileus virginianus | Newman et al. [241] | Newman et al. [240] | CC0 | 6 | 2,889 | 60 |
| 109 | Panthera leo | Patterson et al. [251] | | CC-BY | 3 | 2,099 | 420 |
| 110 | Panthera onca | Morato et al. [222] | Morato et al. [223] | CC0 | 6 | 19,363 | 60 |
| 111 | Panthera pardus | Power et al. [273] | Power and Venter [274] | CC0 | 3 | 1,067 | 1440 |
| 112 | Papio anubis | Isbell et al. [166] | Isbell and Bidner [165] | CC-BY-4.0 | 6 | 38,758 | 60 |
| 113 | Pecari tajacu | Kays et al. [176] | Kays et al. [177] | CC0 | 1 | 555 | 60 |
| 114 | Potos flavus | Kays et al. [176] | Kays et al. [177] | CC0 | 6 | 4,202 | 60 |
| 115 | Prionailurus viverrinus | Serieys et al. [298] | Khaewphakdee et al. [179] | CC0 | 6 | 8,908 | 60 |
| 116 | Pteropus lylei | Choden et al. [56] | Choden et al. [55] | CC0 | 1 | 295 | 60 |
| 117 | Pteropus melanotus | Todd et al. [328] | Todd et al. [329] | CC0 | 2 | 477 | 60 |
| 118 | Pteropus poliocephalus | Boardman et al. [33] | Roshier and Boardman [284] | CC0 | 3 | 2,456 | 60 |
| 119 | Puma concolor | Hooten et al. [156] | | GNU General Public License v3.0 | 1 | 825 | 181 |
| 120 | Rangifer tarandus | | Ágústsdóttir and Þórisson [3] | CC0 | 6 | 15,723 | 180 |
| 121 | Sus scrofa | Potts et al. [269] | | CC-BY-4.0 | 6 | 17,446 | 120 |
| 122 | Syncerus caffer | Getz et al. [121] | Cross et al. [68] | CC0 | 6 | 24,153 | 60 |
| 123 | Tapirus terrestris | Medici et al. [213] | Medici [214] | CC0 | 12 | 125,278 | 60 |
| 124 | Tremarctos ornatus | Pillco Huarcaya et al. [261] | Pillco Huarcaya et al. [262] | CC-BY-NC-4.0 | 1 | 830 | 61 |
| 125 | Urocyon cinereoargenteus | Serieys et al. [300] | Serieys et al. [299] | CC0 | 1 | 909 | 60 |
| 126 | Vulpes lagopus | Warret Rodrigues and Roth [349] | Warret Rodrigues and Roth [350] | CC0 | 6 | 3,769 | 90 |
| 127 | Vulpes vulpes | Carter et al. [50] | Carter and David A. [49] | CC0 | 6 | 12,457 | 60 |
| 128 | Vulpes vulpes | Porteus et al. [267] | Porteus et al. [268] | CC0 | 12 | 16,409 | 60 |
| 129 | Vulpes vulpes | Warret Rodrigues and Roth [349] | Warret Rodrigues and Roth [350] | CC0 | 6 | 6,239 | 90 |
| 130 | Wallabia bicolor | Fischer et al. [100] | Fischer et al. [101] | CC0 | 6 | 1,277 | 66 |
| 131 | Chelonia mydas | Esteban et al. [88] | Hays et al. [138] | CC0 | 6 | 12,560 | 119 |
| 132 | Chelonia mydas | Mestre et al. [218] | Patrício et al. [250] | CC-BY-NC-4.0 | 6 | 2,252 | 173 |
| 133 | Eretmochelys imbricata | Hays et al. [140] | Hays et al. [139] | CC0 | 6 | 24,017 | 64 |
| 134 | Eumetopias jubatus | Wilson et al. [360] | | Not specified | 3 | 2,146 | 103 |
| 135 | Halichoerus grypus | Baker et al. [13] | Lidgard et al. [204] | CC0 | 6 | 20,819 | 61 |
| 136 | Halichoerus grypus | Michelot and Blackwell [219] | McConnell [209] | CC0 | 1 | 1,949 | 88 |
| 137 | Mirounga angustirostris | Costa et al. [65] | Costa et al. [64] | CC0 | 6 | 26,595 | 72 |
| 138 | Mobula alfredi | Setyawan et al. [302] | Setyawan et al. [303] | CC-BY-NC-4.0 | 5 | 1,296 | 123 |
| 139 | Physeter macrocephalus | Irvine et al. [164] | Irvine et al. [162] | CC0 | 4 | 1,388 | 62 |
| 140 | Physeter macrocephalus | Irvine et al. [163] | Irvine et al. [161] | CC0 | 5 | 2,767 | 62 |
| 141 | Chelonoidis donfaustoi | Bastille-Rousseau et al. [22] | Bastille-Rousseau et al. [21] | CC0 | 6 | 78,733 | 60 |
| 142 | Chelonoidis hoodensis | Bastille-Rousseau et al. [18] | Bastille-Rousseau et al. [17] | CC0 | 1 | 8,791 | 60 |
| 143 | Chelonoidis hoodensis | Bastille-Rousseau et al. [22] | Bastille-Rousseau et al. [21] | CC0 | 6 | 11,147 | 720 |
| 144 | Chelonoidis porteri | Bastille-Rousseau et al. [18] | Bastille-Rousseau et al. [17] | CC0 | 3 | 31,017 | 60 |
| 145 | Chelonoidis porteri | Bastille-Rousseau et al. [22] | Bastille-Rousseau et al. [21] | CC0 | 6 | 60,011 | 60 |
| 146 | Gopherus berlandieri | Chambers et al. [51] Guerra et al. [131] | Guerra et al. [132] | CC-BY-NC-4.0 | 6 | 50,641 | 61 |
| 147 | Chelonoidis spp. | Bastille-Rousseau et al. [19] | Bastille-Rousseau et al. [20] | CC0 | 6 | 73,524 | 60 | 
Table 3 : MoveBench studies included in the analysis (continued). 
### B.2 Trajectory curation and filtering details 
We start by aggregating movement studies —single datasets that have been previously released by movement researchers ( i.e. , a row in Tab. 3 ). A single study contains GPS trajectory data for one or more individuals of one or more species. Because different species exhibit different movement patterns, they are often tracked using different hardware with different settings. If a single dataset contained multiple species, we split the dataset and consider each species a separate “study” for all data aggregation and analysis, and refer to these as so in the main text. 

We begin with the 215 studies containing GPS data on the Movebank Data Repository [ 229 ] , a subset of data from Movebank [ 230 ] that have Creative Commons licensing, DOIs, and have already undergone some quality assurance and anomaly filtering. We then add an additional 14 studies sourced from a literature review of recent movement methods papers that performed some kind of empirical study, as well as 5 additional suggested studies from domain experts in the Movement Biodiversity Observation Network (Move BON) [ 228 ] Working Group on AI. In total this results in 234 studies and 89M raw GPS points that we filter down to the final set as follows. 

To make this more tractable for benchmarking, we apply a set of coarse filtering criteria followed by manual inspection of all points. We log all dataset operations for reproducibility and report the full set of modifications in the dataset Croissant file (see Sec. B.4 ). 

We first thin the GPS points to a maximum of one point per hour, matching the minimum forecast horizon we evaluate (see Sec. 5 ), leaving us with 14M points. We then filter out individuals with $ < 200$ GPS points, and keep a maximum of $17,520$ GPS points per individual. We chose the latter number as the number of hours in two years, allowing for a temporal train/test split to contain a full annual cycle of behavioral patterns in both train and test (see “Train and test splits” below). If an individual has more than the maximum number of points, we keep the most recent $17,520$ . Many datasets did not meet these criteria; our final set for the benchmark includes 147 studies. 

We then inspect the remaining data by hand with the goal of selecting six individuals per species per study.
To do this, we use a custom web application we developed called Scrub Data [ 174 ] , which visualizes trajectories spatially (on a map) and temporally (on a timeline). We inspect for remaining anomalous data, such as trajectories that are stationary for extended periods of time due to falling off the animal, and remove affected individuals.
We then keep all individuals whose temporal coverage allows for a temporal train/test split (see below). Finally, if there are more than six individuals remaining, we randomly sample six to keep, discarding the rest. 

Note that these decisions were made specifically to keep the dataset of a tractable size. In the future, users may choose to train on larger, less filtered raw datasets. 

### B.3 Additional details on train/test split 
Train and test splits. For each study, we aim to create one training set and two hold-out test sets representing a temporal split and an individual split.
We report the sizes of each split for each study in Tab. 11 . 

The temporal split defines a hold-out test set that includes test data that comes from future points in time with respect to the training data. We define a single split timestamp for each individual—any observations before that time goes in the training set, and any observations after go in the temporal test set. We aim for this split to be roughly 50/50. When individuals have overlapping spatial and temporal ranges, we avoid train-test leakage by enforcing that every individual in the study population has the same split time, so that models cannot leverage memorized information from nearby individuals during test time. For some studies, observations did not cover a large enough temporal range that would allow movement patterns to appear in both the training and temporal test set—for instance, splitting the data from long-distance migrants with only one recorded migration would mean that training data may come from completely disjoint countries (or even continents) than temporal test data. For these individuals, we only include an individual test set, and do not include a temporal test set. 

The individual split defines a hold-out test set containing individuals that do not appear in the training set. We select one-third of the individuals from each study to be held-out, rounding down if there are an odd number of individuals. To avoid train-test leakage, for hold-out individuals we test on data from the same time range that would otherwise be in their temporal hold-out set— i.e. , any data for hold-out individuals that occurs before the temporal split point remains unused during both training and testing. 

To avoid two training sets per study, the final training set is the intersection of the training data that would result from either split being created on its own—that is, it includes all data before the temporal split point for all individuals not in the held-out individuals set. 

### B.4 Data modification records 
We built a custom application for inspecting and processing data from its raw state into the version in MoveBench [ 174 ] . The application logs atomic records of every data modification operation to maintain full data provenance. We include the complete set of data modification records alongside the release in the Croissant file. 

### B.5 MoveBench -Mini 
The studies in MoveBench -Mini are: Forrest et al. [104] , Borchering et al. [34] , Garthe et al. [114] , Aikens et al. [8] , Costa et al. [65] , Acácio et al. [1] , Bartlam-Brooks et al. [15] , Gatt et al. [117] , Dodge et al. [71] , and Bastille-Rousseau et al. [22] . 

## Appendix C Environmental covariates 
### C.1 Full list of included covariates 
#### Weather & climate 
Table 4 : MoveBench environmental covariates in the Weather & climate group, with data source, resolution, temporal coverage, and license. ERA5 entries cite Hersbach et al. [147] and were downloaded from Copernicus Climate Change Service [63] . The results contain modified Copernicus Climate Change Service information 2020. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains. 
| Source | Covariate | Spatial | Temporal | Coverage | License |
|---|---|---|---|---|---|
| ERA5-Land ( Muñoz-Sabater et al. [233] ) | Hourly Temperature 2 m | 11km | 1 hour | 1950-2026 | CC-BY-4.0 |
| | Daily Temperature 2 m | 11km | 1 day | 1950-2026 | |
| | Hourly Total Precipitation | 11km | 1 hour | 1950-2026 | |
| | Daily Total Precipitation | 11km | 1 day | 1950-2026 | |
| | Hourly Dewpoint Temperature 2 m | 11km | 1 hour | 1950-2026 | |
| | Daily Dewpoint Temperature 2 m | 11km | 1 day | 1950-2026 | |
| | Hourly Surface Pressure | 11km | 1 hour | 1950-2026 | |
| | Daily Surface Pressure | 11km | 1 day | 1950-2026 | |
| | Hourly U Component of Wind 10 m | 11km | 1 hour | 1950-2026 | |
| | Daily U Component of Wind 10 m | 11km | 1 day | 1950-2026 | |
| | Hourly V Component of Wind 10 m | 11km | 1 hour | 1950-2026 | |
| | Daily V Component of Wind 10 m | 11km | 1 day | 1950-2026 | |
| | Hourly Surface Solar Radiation Downwards | 11km | 1 hour | 1950-2026 | |
| | Daily Surface Solar Radiation Downwards | 11km | 1 day | 1950-2026 | |
| | Hourly Surface Thermal Radiation Downwards | 11km | 1 hour | 1950-2026 | |
| | Daily Surface Thermal Radiation Downwards | 11km | 1 day | 1950-2026 | |
| | Hourly Surface Net Solar Radiation | 11km | 1 hour | 1950-2026 | |
| | Daily Surface Net Solar Radiation | 11km | 1 day | 1950-2026 | |
| | Hourly Surface Net Thermal Radiation | 11km | 1 hour | 1950-2026 | |
| | Daily Surface Net Thermal Radiation | 11km | 1 day | 1950-2026 | |
| | Hourly Surface Latent Heat Flux | 11km | 1 hour | 1950-2026 | |
| | Daily Surface Latent Heat Flux | 11km | 1 day | 1950-2026 | |
| | Hourly Surface Sensible Heat Flux | 11km | 1 hour | 1950-2026 | |
| | Daily Surface Sensible Heat Flux | 11km | 1 day | 1950-2026 | |
| | Hourly Snow Depth | 11km | 1 hour | 1950-2026 | |
| | Daily Snow Depth | 11km | 1 day | 1950-2026 | |
| ERA5 ( Hersbach et al. [147] ; downloaded from Copernicus Climate Change Service [63] ) | Boundary Layer Height | 28km | 1 hour | 1950-2026 | CC-BY-4.0 |
| | Total Cloud Cover | 28km | 1 hour | 1950-2026 | |
| | Mean Sea Level Pressure | 28km | 1 hour | 1950-2026 | |
| | Thermal uplift | 11km | Hourly | 1950-2026 (derived) | |
| Landsat ( U.S. Geological Survey [333] ) | Land surface temperature | 30m | 8 day | 1984-2026 | public domain |
| Bioclim ( Fick and Hijmans [94] ) | BIO1: Annual Mean Temperature | 1km | Static | 1970-2000 climatology; static layer | CC-BY-4.0 |
| | BIO2: Mean Diurnal Range | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO3: Isothermality | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO4: Temperature Seasonality | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO5: Max Temperature of Warmest Month | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO6: Min Temperature of Coldest Month | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO7: Temperature Annual Range | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO8: Mean Temperature of Wettest Quarter | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO9: Mean Temperature of Driest Quarter | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO10: Mean Temperature of Warmest Quarter | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO11: Mean Temperature of Coldest Quarter | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO12: Annual Precipitation | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO13: Precipitation of Wettest Month | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO14: Precipitation of Driest Month | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO15: Precipitation Seasonality | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO16: Precipitation of Wettest Quarter | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO17: Precipitation of Driest Quarter | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO18: Precipitation of Warmest Quarter | 1km | Static | 1970-2000 climatology; static layer | |
| | BIO19: Precipitation of Coldest Quarter | 1km | Static | 1970-2000 climatology; static layer | |
| Copernicus DEM GLO-30 ( European Space Agency [90] ) + ERA5-Land ( Muñoz-Sabater et al. [233] ) | Orographic uplift | 30m | Hourly | 1950-2026 (derived from ERA5-Land) | Copernicus DEM GLO-30 & Free and open Copernicus WorldDEM-30 licence; attribution required.; CC-BY-4.0 | 
Table 4 : MoveBench environmental covariates in the Weather & climate group (continued). 
#### Vegetation & land cover 
Table 5 : MoveBench environmental covariates in the Vegetation & land cover group, with data source, resolution, temporal coverage, and license. 
| Source | Covariate | Spatial | Temporal | Coverage | License |
|---|---|---|---|---|---|
| Landsat ( U.S. Geological Survey [333] ) | NDVI | 30m | 8 day | 1984-2026 | public domain |
| | EVI | 30m | 8 day | 1984-2026 | |
| | NDSI (snow) | 30m | 8 day | 1984-2026 | |
| | BAI (burn) | 30m | 8 day | 1984-2026 | |
| MODIS MOD44B.061 ( NASA LP DAAC [238] ) | Percent Tree Cover | 250m | 1 year | 2000-2024 | CC0 |
| | Percent Non-tree Vegetation | 250m | 1 year | 2000-2024 | |
| | Percent Non-vegetated | 250m | 1 year | 2000-2024 | |
| MODIS MCD12Q1.061 LC_Type1 ( NASA LP DAAC [237] ) | LC Type1 01: Evergreen Needleleaf Forests | 500m | 1 year | 2001-2024 | CC0 |
| | LC Type1 02: Evergreen Broadleaf Forests | 500m | 1 year | 2001-2024 | |
| | LC Type1 03: Deciduous Needleleaf Forests | 500m | 1 year | 2001-2024 | |
| | LC Type1 04: Deciduous Broadleaf Forests | 500m | 1 year | 2001-2024 | |
| | LC Type1 05: Mixed Forests | 500m | 1 year | 2001-2024 | |
| | LC Type1 06: Closed Shrublands | 500m | 1 year | 2001-2024 | |
| | LC Type1 07: Open Shrublands | 500m | 1 year | 2001-2024 | |
| | LC Type1 08: Woody Savannas | 500m | 1 year | 2001-2024 | |
| | LC Type1 09: Savannas | 500m | 1 year | 2001-2024 | |
| | LC Type1 10: Grasslands | 500m | 1 year | 2001-2024 | |
| | LC Type1 11: Permanent Wetlands | 500m | 1 year | 2001-2024 | |
| | LC Type1 12: Cropland. | 500m | 1 year | 2001-2024 | |
| | LC Type1 13: Urban and Built-up Lands | 500m | 1 year | 2001-2024 | |
| | LC Type1 14: Cropland/Natural Vegetation Mosaics | 500m | 1 year | 2001-2024 | |
| | LC Type1 15: Permanent Snow and Ice | 500m | 1 year | 2001-2024 | |
| | LC Type1 16: (sand, rock, soil) areas with less than 10% vegetation. | 500m | 1 year | 2001-2024 | |
| | LC Type1 17: Water Bodies | 500m | 1 year | 2001-2024 | |
| Dynamic World ( Brown et al. [40] ) | Water | 10m | 3 to 5 days | 2015-2026 | CC-BY-4.0 |
| | Trees | 10m | 3 to 5 days | 2015-2026 | |
| | Grass | 10m | 3 to 5 days | 2015-2026 | |
| | Flooded Vegetation | 10m | 3 to 5 days | 2015-2026 | |
| | Crops | 10m | 3 to 5 days | 2015-2026 | |
| | Shrub and Scrub | 10m | 3 to 5 days | 2015-2026 | |
| | Built | 10m | 3 to 5 days | 2015-2026 | |
| | Bare | 10m | 3 to 5 days | 2015-2026 | |
| | Snow and Ice | 10m | 3 to 5 days | 2015-2026 | |
| JRC Global Surface Water ( Pekel et al. [254] ) | Distance to water | 30m | Mostly static | 1984-2021 source observations; derived layer used as static | JRC Global Surface Water & Free and open use under Copernicus / European Commission reuse terms; attribution required. | 
Table 5 : MoveBench environmental covariates in the Vegetation & land cover group (continued). 
#### DEM 
Table 6 : MoveBench environmental covariates in the DEM group, with data source, resolution, temporal coverage, and license. 
| Source | Covariate | Spatial | Temporal | Coverage | License |
|---|---|---|---|---|---|
| Copernicus DEM GLO-30 ( European Space Agency [90] ) | Elevation | 30m | Static | 2010-2015 acquisition window; static layer | Copernicus DEM GLO-30 & Free and open Copernicus WorldDEM-30 licence; attribution required. |
| | Slope | 30m | Static | 2010-2015 acquisition window; static layer | |
| | Aspect | 30m | Static | 2010-2015 acquisition window; static layer | |
| | Rugosity/ruggedness | 30m | Static | 2010-2015 acquisition window; static layer | | 
Table 6 : MoveBench environmental covariates in the DEM group (continued). 
#### Human impact 
Table 7 : MoveBench environmental covariates in the Human impact group, with data source, resolution, temporal coverage, and license. 
| Source | Covariate | Spatial | Temporal | Coverage | License |
|---|---|---|---|---|---|
| WCS ( Wildlife Conservation Society (WCS) and Center for International Earth Science Information Network (CIESIN), Columbia University [358] ; Sanderson et al. [286] ) | Human impact index | 300m | Annual | 2001-2020 | CC BY-NC-SA 3.0 | 
Table 7 : MoveBench environmental covariates in the Human impact group (continued). 
#### Marine 
Table 8 : MoveBench environmental covariates in the Marine group, with data source, resolution, temporal coverage, and license. 
| Source | Covariate | Spatial | Temporal | Coverage | License |
|---|---|---|---|---|---|
| Copernicus Global Ocean Waves ( European Union-Copernicus Marine Service [91] ) | Bathymetry (sea floor depth) | 0.9km | Static | 2022-2026 | Copernicus Marine Service & Free and open use under Copernicus Marine Service licence; attribution required. |
| MOD44W.006 ( Carroll et al. [48] ) | Distance to coast | 250m | Static | 2000-2015 source observations; derived layer used as static | CC0 |
| NOAA CDR ( Huang et al. [158] ) | Sea surface temperature | 28km | 30 day | 1981-2026 | NOAA OISST v2.1 & Free NOAA/NCEI data; citation requested; no warranty |
| Copernicus Satellite Ocean Color ( European Union-Copernicus Marine Service [92] ) | Ocean surface chlorophyll | 4000m | 30 day | 1997-2026 | Global Ocean Colour & Free Copernicus Marine Service licence; redistribution and derivative products permitted. |
| HYCOM ( Cummings and Smedstad [70] ) | Surface current eastward | 8900m | 1 day | 1992-2024 | Freely available with no restrictions |
| | Surface current northward | 8900m | 1 day | 1992-2024 | | 
Table 8 : MoveBench environmental covariates in the Marine group (continued). 
#### Embeddings 
Table 9 : MoveBench environmental covariates in the Embeddings group, with data source, resolution, temporal coverage, and license. 
| Source | Covariate | Spatial | Temporal | Coverage | License |
|---|---|---|---|---|---|
| AlphaEarth ( Brown et al. [39] ) | AlphaEarth - 64 bands | 10m | Annual | 2017-2025 | CC-BY 4.0 | 
Table 9 : MoveBench environmental covariates in the Embeddings group (continued). 
#### Derived 

Table 10: Direct source bands for each derived layer. 
| Derived layer | Source bands |
|---|---|
| Aspect, Slope, Rugosity | DEM |
| Landsat BAI | Landsat red, Landsat NIR |
| Landsat EVI | Landsat blue, Landsat red, Landsat NIR |
| Landsat LST | Landsat thermal |
| Landsat NDSI | Landsat green, Landsat SWIR1 |
| Landsat NDVI | Landsat NIR, Landsat red |
| Landsat NDWI | Landsat green, Landsat NIR |
| Orographic uplift | Slope, Aspect, ERA5 U wind, V wind |
| Thermal uplift | ERA5 temp, surface sensible heat flux, boundary layer height | 
Table 11 : Train and test details for every study in MoveBench . Panel column denotes which taxonomic/range group each study is assigned to in Fig. 3 . Codes are B $ < $ 650 (Bird $ < $ 650 km), B $>$ 650 (Bird $>$ 650 km), M $ < $ 25 (Mammal $ < $ 25 km), M $>$ 25 (Mammal $>$ 25 km), Marine, and Rept. (Terrestrial reptile). Also shown are the number of train and test points for each study at each timescale, and the relevant step-length quantiles at each time step for computing the spatial extent for raster chips and predictions. 
| Study | Panel | 1h | 1h | 1h | 1h | 1h | 1h | 12h | 12h | 12h | 12h | 12h | 12h | 1d | 1d | 1d | 1d | 1d | 1d | 7d | 7d | 7d | 7d | 7d | 7d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | N Train | N Test temporal | N Test indiv | $q_{50}$ (m/k) | $q_{95}$ (m/k) | $q_{99}$ (m/k) | N Train | N Test temporal | N Test indiv | $q_{50}$ (m/k) | $q_{95}$ (m/k) | $q_{99}$ (m/k) | N Train | N Test temporal | N Test indiv | $q_{50}$ (m/k) | $q_{95}$ (m/k) | $q_{99}$ (m/k) | N Train | N Test temporal | N Test indiv | $q_{50}$ (m/k) | $q_{95}$ (m/k) | $q_{99}$ (m/k) |
| Signer et al. [310] | M $ | – | – | – | – | – | – | 461 | 340 | 0 | 235m | 1.41k | 2.28k | 459 | 334 | 0 | 359m | 1.94k | 2.73k | 435 | 308 | 0 | 1.41k | 5k | 7.59k |
| Acácio et al. [1] | B $>$ 650 | 1113 | 873 | 214 | 2.22k | 43.7k | 59.2k | 1230 | 948 | 241 | 49k | 286k | 437k | 1191 | 854 | 224 | 146k | 393k | 497k | 843 | 377 | 89 | 949k | 1465k | 1530k |
| Wilson et al. [360] | Marine | 290 | 241 | 116 | 1.41k | 6.65k | 10.8k | 596 | 543 | 280 | 6.57k | 53k | 67.9k | 650 | 573 | 281 | 7.81k | 62.7k | 93.9k | 635 | 483 | 231 | 19.1k | 120k | 141k |
| Tarroux et al. [325] | B $>$ 650 | 1020 | 0 | 1202 | 5.97k | 47.1k | 57.1k | 1005 | 0 | 1187 | 58.2k | 419k | 580k | 988 | 0 | 1165 | 113k | 691k | 927k | 774 | 0 | 966 | 841k | 1484k | 1504k |
| Forrest et al. [104] | M $ | 15961 | 20059 | 6366 | 115m | 924m | 1.75k | 16652 | 20910 | 7909 | 1.18k | 4.45k | 6.7k | 16494 | 20735 | 7680 | 879m | 4.62k | 8.04k | 15657 | 19016 | 5911 | 1.14k | 7.21k | 11.6k |
| Bartlam-Brooks et al. [15] | M $>$ 25 | 11599 | 10743 | 6841 | 252m | 2.11k | 3.23k | 11523 | 10346 | 6740 | 2.82k | 12.3k | 23k | 11397 | 10116 | 6596 | 3.96k | 18.5k | 39.6k | 10470 | 9078 | 5295 | 13.6k | 82.1k | 128k |
| Bastille-Rousseau et al. [18] ( Chelonoidis hoodensis ) | Rept. | 4048 | 4063 | 0 | 9.44m | 78.3m | 150m | 4301 | 4346 | 0 | 15.4m | 225m | 501m | 4286 | 4324 | 0 | 30.7m | 388m | 752m | 4079 | 4105 | 0 | 62m | 1.15k | 1.47k |
| Bastille-Rousseau et al. [18] ( Chelonoidis porteri ) | Rept. | 5382 | 2216 | 0 | 10.6m | 42.7m | 70.7m | 5515 | 2288 | 0 | 17.1m | 77.3m | 201m | 5528 | 2272 | 0 | 16.2m | 104m | 217m | 5480 | 2029 | 0 | 27.8m | 200m | 317m |
| Bastille-Rousseau et al. [22] ( Chelonoidis donfaustoi ) | Rept. | 32862 | 22243 | 8846 | 8.07m | 49.1m | 96.8m | 33969 | 23097 | 8239 | 17.8m | 173m | 328m | 33770 | 22728 | 7070 | 43.3m | 256m | 458m | 32019 | 20195 | 4792 | 156m | 1.13k | 1.99k |
| Bastille-Rousseau et al. [22] ( Chelonoidis hoodensis ) | Rept. | – | – | – | – | – | – | 3469 | 3554 | 2077 | 7.36m | 100m | 204m | 3476 | 3520 | 2048 | 11.3m | 148m | 240m | 3453 | 3335 | 2034 | 51.2m | 260m | 447m |
| Bastille-Rousseau et al. [22] ( Chelonoidis porteri ) | Rept. | 17702 | 21555 | 6782 | 8.68m | 47.4m | 94.1m | 19597 | 21572 | 7000 | 17.9m | 165m | 452m | 19605 | 20375 | 7040 | 28.9m | 276m | 644m | 18790 | 19458 | 6859 | 78.7m | 1.45k | 2.61k |
| Bastille-Rousseau et al. [19] | Rept. | 22393 | 22335 | 11061 | 7.42m | 62.4m | 140m | 23972 | 23720 | 11874 | 14m | 271m | 608m | 23906 | 23541 | 11864 | 37.9m | 465m | 907m | 22763 | 21812 | 11583 | 130m | 2.27k | 4.42k |
| Yanco et al. [361] ( Grus vipio ) | B $>$ 650 | 9020 | 10541 | 3542 | 136m | 9.41k | 49k | 9412 | 11834 | 3490 | 1.26k | 60.7k | 323k | 9969 | 12092 | 3448 | 857m | 193k | 425k | 9673 | 11698 | 3137 | 3.65k | 901k | 1416k |
| Yanco et al. [361] ( Anthropoides virgo ) | B $>$ 650 | 1993 | 1914 | 2501 | 171m | 29.9k | 57.4k | 2867 | 2731 | 3805 | 1.51k | 154k | 334k | 2942 | 2832 | 3813 | 800m | 283k | 479k | 2900 | 2736 | 3758 | 3.07k | 1518k | 1902k |
| Hennig et al. [144] ( Antilocapra americana ) | M $>$ 25 | – | – | – | – | – | – | 8524 | 8475 | 4197 | 1.06k | 3.6k | 6.07k | 8521 | 8463 | 4166 | 1.49k | 4.91k | 8.4k | 8486 | 8284 | 4023 | 3.23k | 11.6k | 21k |
| Borchering et al. [34] | M $ | 19237 | 15653 | 9522 | 28.4m | 2.11k | 4.71k | 20504 | 16208 | 10475 | 815m | 6.24k | 11.1k | 20378 | 14823 | 10055 | 773m | 6.82k | 11.5k | 19563 | 9476 | 8529 | 826m | 6.87k | 11.2k |
| Mallon et al. [206] ( Cathartes aura ) | B $>$ 650 | 23122 | 18290 | 14088 | 426m | 24.5k | 37.5k | 40202 | 33906 | 23127 | 2k | 93.2k | 228k | 41069 | 34481 | 23472 | 3.14k | 183k | 300k | 40495 | 33244 | 23093 | 4.63k | 1061k | 1542k |
| Mallon et al. [206] ( Coragyps atratus ) | B $>$ 650 | 9896 | 5489 | 1 | 139m | 16.1k | 32.8k | 13599 | 7841 | 2472 | 1.9k | 42.7k | 8600k | 13817 | 7833 | 2337 | 5.01k | 43.6k | 8597k | 13805 | 7603 | 2096 | 11k | 49.6k | 8594k |
| Dodge et al. [71] | B $>$ 650 | 1 | 3 | 0 | 494m | 925m | 964m | 6907 | 7277 | 2545 | 2.51k | 116k | 261k | 6892 | 7203 | 2568 | 7.2k | 208k | 381k | 6843 | 7093 | 2363 | 12.6k | 1178k | 1947k |
| Borrmann et al. [36] | B $ | 3406 | 3551 | 1826 | 28.5m | 10.5k | 17.3k | 3391 | 3488 | 1813 | 49.5m | 17.3k | 19.4k | 3368 | 3427 | 1802 | 40.3m | 16.8k | 19.2k | 3084 | 2804 | 1657 | 45.4m | 17.1k | 19.4k |
| Cozzi et al. [67] | M $ | – | – | – | – | – | – | 7243 | 6212 | 2711 | 3.64k | 22.3k | 28.4k | 7374 | 6236 | 2730 | 5.65k | 27.1k | 33.2k | 7170 | 5694 | 2577 | 6.58k | 30.2k | 40.8k |
| Ciuti et al. [61] | M $ | – | – | – | – | – | – | 31214 | 11983 | 3476 | 697m | 2.81k | 4.36k | 31172 | 11650 | 3374 | 977m | 3.98k | 6.19k | 30646 | 9177 | 2388 | 2.65k | 8.66k | 13.6k |
| Buitendijk et al. [41] ( Anser albifrons ) | B $ | 7073 | 4430 | 3164 | 48.6m | 3.38k | 10.7k | 8639 | 5483 | 3693 | 3.01k | 15.3k | 24.7k | 8579 | 5414 | 3678 | 1.89k | 20.3k | 29.5k | 7991 | 4608 | 3452 | 9.82k | 36.5k | 48.1k |
| Buitendijk et al. [41] ( Anser anser ) | B $ | 12678 | 14430 | 6152 | 34m | 1.47k | 2.7k | 17923 | 19041 | 7601 | 628m | 2.79k | 5.36k | 17938 | 18955 | 7551 | 196m | 2.67k | 5.57k | 17144 | 18241 | 6995 | 654m | 3.71k | 9.67k |
| Buitendijk et al. [41] ( Branta leucopsis ) | B $>$ 650 | 9645 | 0 | 13610 | 58.4m | 2.43k | 8.06k | 9819 | 0 | 13492 | 1.77k | 9.66k | 32.1k | 9661 | 0 | 12948 | 723m | 10.8k | 252k | 8870 | 0 | 11549 | 1.85k | 514k | 1371k |
| Byholm et al. [43] | B $>$ 650 | 8408 | 11451 | 3974 | 77.2m | 34.4k | 59.5k | 8516 | 11354 | 3972 | 19.5k | 233k | 586k | 8502 | 11266 | 3948 | 2.6k | 436k | 1006k | 7798 | 10411 | 3876 | 20.8k | 1624k | 3771k |
| Mirski et al. [220] | B $>$ 650 | 2007 | 2572 | 40 | 59.7m | 28.5k | 51.1k | 10804 | 9554 | 2164 | 656m | 135k | 278k | 10911 | 9662 | 2217 | 1.27k | 213k | 415k | 11144 | 9532 | 2114 | 8.79k | 1133k | 2112k |
| Kölzsch et al. [188] ( Branta leucopsis ) | B $>$ 650 | 632 | 0 | 14 | 70m | 20.2k | 68.2k | 1968 | 0 | 2597 | 659m | 87.7k | 255k | 1982 | 0 | 2587 | 987m | 192k | 480k | 1953 | 0 | 2583 | 6.25k | 1086k | 1497k |
| Carter et al. [50] | M $ | 3344 | 3336 | 1450 | 328m | 2.25k | 3.36k | 4241 | 4071 | 1838 | 1.62k | 4.91k | 7.22k | 4216 | 4011 | 1817 | 1.72k | 5.2k | 8.43k | 3796 | 3648 | 1580 | 1.77k | 5.84k | 9.61k |
| Choden et al. [56] | M $>$ 25 | 129 | 121 | 0 | 144m | 8.05k | 8.92k | 142 | 107 | 0 | 7.77k | 19.5k | 28.6k | 137 | 81 | 0 | 206m | 15k | 28k | 92 | 0 | 0 | 8k | 28.4k | 28.6k |
| Beirne et al. [26] ( Cathartes melambrotus ) | B $ | 7277 | 8418 | 2894 | 157m | 8.37k | 13.4k | 7750 | 9090 | 3055 | 1.52k | 20.9k | 29.2k | 7868 | 9169 | 3068 | 7.4k | 26.4k | 34.1k | 7524 | 8838 | 2724 | 11k | 33.3k | 42.5k |
| Beirne et al. [26] ( Sarcoramphus papa ) | B $ | 4765 | 4050 | 3233 | 29m | 10.8k | 19.4k | 5470 | 4653 | 3465 | 312m | 31.7k | 55.6k | 5528 | 4649 | 3440 | 6.77k | 42k | 63.5k | 5220 | 4247 | 3355 | 29.5k | 105k | 124k |
| Chynoweth et al. [58] | M $ | – | – | – | – | – | – | 4670 | 5298 | 3012 | 477m | 1.85k | 2.76k | 4707 | 5274 | 2911 | 411m | 2.19k | 2.52k | 4625 | 5096 | 2958 | 558m | 2.4k | 6.89k |
| Hooten et al. [156] | M $>$ 25 | – | – | – | – | – | – | 449 | 298 | 0 | 786m | 5.25k | 7.58k | 447 | 289 | 0 | 1.36k | 8.81k | 12.2k | 426 | 114 | 0 | 3.58k | 25.7k | 27.7k |
| Getz et al. [121] | M $ | 8266 | 4992 | 3531 | 160m | 1.29k | 2.31k | 8360 | 5600 | 3563 | 1.72k | 5.75k | 8.69k | 8384 | 5249 | 3542 | 2.57k | 8.04k | 10.6k | 8052 | 4436 | 3425 | 5.53k | 17.6k | 23.5k |
| Dodge et al. [72] | B $>$ 650 | 1564 | 2081 | 1132 | 308m | 33.4k | 54.7k | 3098 | 3974 | 2213 | 6.92k | 187k | 349k | 3081 | 3937 | 2207 | 11.9k | 356k | 621k | 2899 | 3202 | 2146 | 42.4k | 1382k | 1430k |
| Aikens et al. [6] | M $>$ 25 | – | – | – | – | – | – | 24176 | 24124 | 12130 | 1.14k | 4.8k | 8.91k | 24164 | 24079 | 12129 | 1.42k | 5.67k | 10.5k | 24128 | 23804 | 11969 | 3.06k | 17.2k | 31.3k |
| Eby et al. [78] | Marine | 222 | 459 | 143 | 357m | 18.9k | 30.4k | 189 | 402 | 132 | 9.54k | 39.1k | 50.9k | 153 | 339 | 120 | 132m | 27.3k | 39.5k | – | – | – | – | – | – |
| Efrat et al. [81] | B $>$ 650 | 18437 | 16798 | 8854 | 502m | 35.6k | 55.6k | 18917 | 17489 | 9454 | 2.33k | 186k | 335k | 19766 | 17834 | 9591 | 11.1k | 245k | 395k | 19184 | 16760 | 9034 | 92.5k | 1076k | 1600k |
| Costa et al. [65] | Marine | 7645 | 2476 | 1281 | 3k | 8.65k | 54.1k | 10328 | 4520 | 3176 | 29k | 55.1k | 96.6k | 10306 | 4394 | 3164 | 53.7k | 97.5k | 122k | 9618 | 3450 | 2682 | 270k | 587k | 670k |
| Aikens et al. [7] Aikens et al. [7] Aikens et al. [7] | B $>$ 650 | 17794 | 14424 | 12887 | 37.7m | 7.61k | 26.2k | 21289 | 16758 | 13619 | 1.49k | 46.8k | 164k | 21599 | 16487 | 13876 | 848m | 99.3k | 224k | 21202 | 13799 | 13787 | 5.19k | 497k | 903k |
| Anderson et al. [11] ( Larus argentatus ) | B $>$ 650 | 5453 | 0 | 13744 | 107m | 13.7k | 28.3k | 9162 | 0 | 15200 | 5.6k | 40.8k | 75.4k | 9089 | 0 | 14721 | 3.42k | 41.9k | 115k | 8766 | 0 | 12450 | 4.3k | 91.9k | 168k |
| Fischer et al. [100] | M $>$ 25 | 400 | 403 | 210 | 26.5m | 157m | 1911k | 387 | 375 | 201 | 120m | 354m | 1911k | 371 | 354 | 190 | 95.9m | 307m | 1911k | 252 | 97 | 60 | 122m | 218m | 641m |
| Fleishman et al. [102] | B $ | 2654 | 2256 | 256 | 263m | 3.33k | 11.2k | 2869 | 2344 | 470 | 298m | 3.75k | 17.7k | 2867 | 2257 | 221 | 295m | 5.11k | 20.7k | 2727 | 1815 | 156 | 332m | 4.35k | 12.9k |
| Friedemann et al. [110] ( Buteo rufinus ) | B $ | 5351 | 5050 | 2125 | 404m | 11.5k | 25.8k | 5684 | 5247 | 2080 | 853m | 20.5k | 122k | 5639 | 5154 | 1945 | 859m | 29.9k | 212k | 5322 | 4500 | 1486 | 1.05k | 284k | 795k |
| Friedemann et al. [110] ( Circaetus gallicus ) | B $>$ 650 | 7359 | 7375 | 4083 | 853m | 20k | 46.9k | 8055 | 8075 | 4520 | 1.45k | 61.7k | 286k | 8178 | 8125 | 4613 | 2.23k | 148k | 378k | 7942 | 7556 | 4535 | 3.59k | 966k | 1556k |
| Garthe et al. [116] | B $ | 485 | 606 | 280 | 173m | 22k | 37.8k | 467 | 550 | 259 | 16.6k | 70.2k | 77.4k | 446 | 499 | 238 | 8.15k | 64.1k | 92.2k | 245 | 100 | 33 | 171m | 47.1k | 52.2k |
| Garthe et al. [114] | B $ | 799 | 799 | 398 | 22.7m | 11.7k | 17.4k | 777 | 790 | 384 | 3.19k | 25.9k | 35.9k | 753 | 738 | 367 | 417m | 23.9k | 28.4k | 527 | 423 | 172 | 8.32m | 23.9k | 24.5k |
| Geary et al. [119] | B $ | 1404 | 2187 | 678 | 139m | 23.9k | 37.1k | 1481 | 2297 | 717 | 14.4k | 69k | 123k | 1457 | 2262 | 716 | 14.5k | 104k | 145k | 1275 | 1896 | 605 | 26.8k | 113k | 170k |
| Glass et al. [122] | M $>$ 25 | 1481 | 1141 | 457 | 40.2m | 3.82k | 5.68k | 1651 | 1625 | 581 | 4.55k | 15.6k | 20.7k | 1644 | 1677 | 568 | 8.75k | 19.2k | 25.8k | 1486 | 1442 | 480 | 13k | 24.7k | 30.4k |
| Sorensen et al. [317] | B $ | 380 | 349 | 145 | 378m | 3.65k | 4.35k | 147 | 114 | 110 | 946m | 3.97k | 4.51k | 429 | 378 | 194 | 612m | 3.84k | 4.32k | 364 | 259 | 147 | 888m | 4.4k | 4.74k |
| Kölzsch et al. [188] ( Branta leucopsis ) | B $>$ 650 | 643 | 0 | 36 | 56.1m | 22.9k | 69.1k | 2026 | 0 | 3917 | 1.04k | 70.8k | 537k | 2088 | 0 | 4012 | 890m | 212k | 770k | 2068 | 0 | 3992 | 2.6k | 1445k | 1575k |
| Chambers et al. [51] Guerra et al. [131] | Rept. | 15047 | 15525 | 9549 | 4.84m | 22.7m | 47.5m | 15276 | 15729 | 9666 | 9.69m | 53.2m | 97.2m | 15179 | 15632 | 9477 | 11.8m | 64.5m | 109m | 14002 | 14494 | 8568 | 22.9m | 93.3m | 138m |
| Harel and Nathan [137] | B $ | 7090 | 1272 | 1337 | 382m | 26.1k | 39.5k | 7752 | 1380 | 1461 | 1.97k | 42.2k | 68.8k | 8245 | 1544 | 1579 | 8.22k | 55.7k | 82.3k | 7967 | 1408 | 1507 | 16.4k | 58.3k | 80k |
| Hays et al. [140] | Marine | 5867 | 6132 | 2766 | 78.1m | 500m | 1.03k | 7341 | 7823 | 3496 | 306m | 1.14k | 3.24k | 7222 | 7536 | 3452 | 126m | 1.06k | 4.56k | 6926 | 6128 | 3260 | 328m | 1.24k | 13.7k |
| Esteban et al. [88] | Marine | 2099 | 0 | 1495 | 157m | 2.81k | 4.68k | 4629 | 0 | 3963 | 955m | 33.7k | 49.7k | 4839 | 0 | 4368 | 408m | 68.6k | 96.5k | 4776 | 0 | 4011 | 627m | 467k | 614k |
| Eggeman et al. [85] | M $>$ 25 | 10438 | 0 | 5 | 95m | 787m | 1.48k | 40789 | 18410 | 11404 | 954m | 2.88k | 4.87k | 40797 | 18321 | 11404 | 1.12k | 3.82k | 7.2k | 39668 | 17207 | 11348 | 2.17k | 9.08k | 22.4k |
| Hebblewhite and Merrill [141] | M $>$ 25 | 3446 | 2483 | 423 | 94.1m | 3.2k | 4.9k | 7322 | 6134 | 6271 | 3.18k | 14.7k | 20.4k | 7293 | 5950 | 6287 | 5.23k | 19.2k | 29.1k | 6904 | 4249 | 5367 | 10.5k | 32.8k | 44.7k |
| Hernández-Pliego et al. [146] | B $ | 612 | 490 | 404 | 627m | 8.58k | 13k | 589 | 442 | 398 | 2.28k | 11.4k | 16.4k | 570 | 408 | 373 | 1.3k | 10.8k | 13.1k | 231 | 304 | 293 | 1.24k | 11.8k | 16.5k |
| Holland et al. [154] | B $ | 932 | 947 | 5953 | 28.5m | 859m | 2.67k | 981 | 956 | 6600 | 405m | 6.25k | 14.9k | 976 | 958 | 6935 | 488m | 9.05k | 17.9k | 838 | 787 | 5430 | 1.3k | 11k | 11.6k |
| Egan et al. [83] | M $ | 9069 | 7684 | 3051 | 54.8m | 304m | 519m | 9360 | 7963 | 3103 | 321m | 914m | 1.65k | 9312 | 7808 | 3078 | 272m | 1.15k | 2.12k | 8799 | 6159 | 2739 | 293m | 1.6k | 3.09k |
| Yanco et al. [361] ( Anthropoides virgo ) | B $>$ 650 | 69 | 0 | 0 | 86.5m | 2.98k | 6.87k | 45 | 0 | 0 | 4.52k | 23.1k | 24.2k | 153 | 23 | 0 | 6.72k | 40k | 373k | 172 | 74 | 0 | 14.8k | 445k | 1431k |
| Yanco et al. [361] ( Grus grus ) | B $>$ 650 | 683 | 0 | 0 | 155m | 4.9k | 19.5k | 877 | 0 | 0 | 3.1k | 22.3k | 35.9k | 1387 | 202 | 146 | 2.09k | 29.4k | 288k | 1591 | 438 | 193 | 7.07k | 948k | 1453k |
| Irvine et al. [164] | Marine | 553 | 441 | 140 | 3.06k | 6.68k | 8.01k | 579 | 468 | 233 | 14.3k | 53.8k | 65.2k | 560 | 448 | 242 | 19.1k | 82k | 103k | 341 | 263 | 218 | 15.2k | 46.8k | 59.4k |
| Irvine et al. [163] | Marine | 883 | 1078 | 29 | 3.12k | 4.99k | 19.3k | 952 | 1065 | 25 | 26.6k | 42.1k | 58.7k | 943 | 1004 | 19 | 40.2k | 72.6k | 80.6k | 833 | 503 | 0 | 52.9k | 118k | 180k |
| Isbell et al. [166] | M $ | 4984 | 9013 | 3744 | 49.8m | 1.41k | 2.15k | 4985 | 9111 | 3731 | 1.14k | 5.04k | 10.1k | 4951 | 9059 | 3707 | 518m | 8.64k | 10.8k | 4613 | 8644 | 3419 | 1.95k | 10.8k | 15.6k |
| Jeglinski et al. [167] | B $ | 1656 | 4453 | 1448 | 40m | 41.3k | 56.1k | 1629 | 3977 | 1399 | 11.6k | 214k | 341k | 1600 | 3716 | 1362 | 77.1k | 322k | 463k | 1338 | 2403 | 888 | 78.4k | 343k | 399k |
| Jennings et al. [171] | B $ | 12510 | 11453 | 13419 | 38.5m | 2.69k | 6.94k | 12466 | 11457 | 13420 | 2.08k | 10.9k | 30.9k | 12296 | 11348 | 13219 | 286m | 12.5k | 49.5k | 11635 | 10465 | 12391 | 2.38k | 67.7k | 188k |
| Kays et al. [176] ( Ateles geoffroyi ) | M $ | 2047 | 2877 | 1222 | 93.6m | 379m | 586m | 2175 | 3061 | 1306 | 343m | 913m | 2.27k | 2182 | 3054 | 1337 | 470m | 1.78k | 2.74k | 2028 | 2711 | 1247 | 502m | 2.61k | 3.03k |
| Kays et al. [176] ( Cebus capucinus ) | M $ | 1502 | 2098 | 1189 | 158m | 364m | 469m | 1613 | 2136 | 1193 | 354m | 773m | 873m | 1600 | 2127 | 1240 | 371m | 784m | 969m | 1518 | 1956 | 1165 | 399m | 828m | 1.01k |
| Kays et al. [176] ( Nasua narica ) | M $ | 2135 | 2741 | 1052 | 139m | 405m | 583m | 2282 | 2902 | 1127 | 241m | 993m | 1.41k | 2262 | 2857 | 1113 | 332m | 1.2k | 1.61k | 2094 | 2482 | 1036 | 358m | 1.15k | 1.61k |
| Kays et al. [176] ( Pecari tajacu ) | M $ | 236 | 260 | 0 | 77.3m | 369m | 494m | 256 | 264 | 0 | 283m | 592m | 649m | 249 | 262 | 0 | 295m | 604m | 661m | 198 | 193 | 0 | 354m | 689m | 706m |
| Kays et al. [176] ( Potos flavus ) | M $ | 1332 | 1531 | 497 | 129m | 352m | 463m | 1346 | 1488 | 482 | 198m | 530m | 597m | 1410 | 1556 | 531 | 204m | 537m | 689m | 1287 | 1162 | 462 | 249m | 568m | 702m |
| Stabach et al. [322] | M $>$ 25 | 40381 | 46297 | 23188 | 123m | 1.12k | 2.51k | 54053 | 61510 | 30905 | 951m | 4.99k | 9.2k | 53873 | 60873 | 30751 | 742m | 6.99k | 13.5k | 51697 | 55983 | 28734 | 1.52k | 23k | 42.4k |
| Serieys et al. [298] | M $ | 1416 | 1195 | 0 | 33.2m | 479m | 745m | 1732 | 1405 | 0 | 124m | 1.1k | 1.95k | 1723 | 1352 | 0 | 125m | 1.48k | 2.37k | 1562 | 927 | 0 | 339m | 2.86k | 4.78k |
| Kidd-Weaver et al. [181] | B $ | 1297 | 4281 | 309 | 70.6m | 2.77k | 4.17k | 6745 | 11381 | 4828 | 822m | 6.52k | 28.7k | 6903 | 11449 | 4828 | 161m | 9.37k | 57.2k | 6778 | 10921 | 4658 | 526m | 79k | 177k |
| Kleyheeg et al. [184] | B $ | 1207 | 1180 | 717 | 37m | 941m | 2.52k | 1191 | 1124 | 676 | 178m | 3.22k | 5.11k | 1153 | 1055 | 635 | 134m | 3.19k | 13.7k | 796 | 619 | 292 | 326m | 13.8k | 14.1k |
| Kölzsch et al. [187] Kölzsch et al. [186] | B $>$ 650 | 5848 | 0 | 17989 | 72.4m | 6.14k | 53.3k | 5822 | 0 | 17668 | 1.97k | 47.5k | 368k | 5845 | 0 | 17849 | 1.19k | 163k | 549k | 5568 | 0 | 17709 | 8.58k | 905k | 2028k |
| Kölzsch et al. [189] ( Anser brachyrhynchus ) | B $ | 3398 | 2769 | 682 | 37.2m | 3.73k | 21k | 3453 | 2868 | 922 | 2.12k | 32.3k | 87.1k | 3412 | 2760 | 892 | 754m | 51.3k | 113k | 3163 | 1635 | 762 | 4.9k | 117k | 173k |
| Kölzsch et al. [189] ( Branta leucopsis ) | B $ | 1659 | 1816 | 812 | 50.1m | 2.26k | 6.6k | 1629 | 1510 | 740 | 1.93k | 9.98k | 33.8k | 1610 | 1190 | 635 | 1.1k | 9.94k | 42.9k | 1320 | 450 | 432 | 2.25k | 16.3k | 43.6k |
| LaPoint et al. [199] | M $ | 981 | 1078 | 502 | 43.2m | 1.25k | 1.73k | 1022 | 1112 | 533 | 845m | 2.38k | 4.62k | 1024 | 1107 | 551 | 1.47k | 3.29k | 4.84k | 904 | 920 | 461 | 1.39k | 3.12k | 6.1k |
| Gatt et al. [117] | B $ | 877 | 993 | 319 | 1.5k | 28.7k | 36.3k | 879 | 1005 | 327 | 22.5k | 184k | 238k | 855 | 975 | 311 | 43.4k | 222k | 280k | 577 | 638 | 213 | 175k | 301k | 308k |
| Lamb et al. [194] | B $>$ 650 | 2880 | 3560 | 502 | 440m | 14.8k | 30.3k | 7934 | 10716 | 1174 | 4.18k | 32.7k | 88.3k | 7933 | 10830 | 1262 | 5.21k | 62.2k | 185k | 7828 | 10885 | 1224 | 10.9k | 361k | 818k |
| Latham and Boutin [201] | M $>$ 25 | 1054 | 206 | 160 | 79.1m | 3.23k | 5.91k | 3394 | 2579 | 824 | 2.25k | 14.2k | 19.6k | 3441 | 2574 | 880 | 4.15k | 19.1k | 25.3k | 3397 | 2259 | 827 | 7.25k | 25k | 36.2k |
| Baker et al. [13] | Marine | 4539 | 8056 | 3719 | 914m | 3.84k | 5.07k | 4864 | 8388 | 3840 | 5.68k | 30.8k | 40.3k | 4955 | 8275 | 3736 | 7.53k | 44k | 60.5k | 4612 | 7219 | 3564 | 32k | 79.1k | 177k |
| Gutowsky et al. [134] | B $ | 13764 | 23960 | 5810 | 481m | 4.57k | 11.3k | 13465 | 23892 | 5790 | 3.84k | 14.4k | 73.9k | 13340 | 23845 | 5766 | 1.93k | 15.6k | 83.4k | 12706 | 23284 | 5486 | 3.09k | 29.5k | 123k |
| van Toor et al. [337] | B $ | – | – | – | – | – | – | 1064 | 0 | 2020 | 783m | 8.83k | 89.8k | 1069 | 0 | 2187 | 157m | 15.1k | 131k | 1124 | 0 | 2176 | 812m | 263k | 346k |
| Michelot and Blackwell [219] | Marine | 767 | 303 | 0 | 2.13k | 5.71k | 7.1k | 1286 | 559 | 0 | 7.32k | 54.4k | 60.6k | 1292 | 563 | 0 | 13.7k | 98.1k | 109k | 1243 | 413 | 0 | 115k | 315k | 359k |
| McMahon et al. [211] | M $ | 295 | 313 | 96 | 10.4m | 71.2m | 137m | 275 | 263 | 96 | 31.3m | 90.5m | 150m | 319 | 276 | 83 | 20.1m | 91.8m | 129m | 212 | 142 | 50 | 40.6m | 86.5m | 149m |
| Medici et al. [213] | M $ | 36579 | 36403 | 20303 | 65.2m | 846m | 1.34k | 40104 | 39599 | 22034 | 840m | 2.14k | 3.62k | 39802 | 39124 | 22033 | 709m | 2.4k | 5.78k | 37495 | 35932 | 21578 | 748m | 2.58k | 8.28k |
| Mertes et al. [216] | B $ | 13546 | 19694 | 5364 | 98.1m | 614m | 993m | 16047 | 25203 | 6518 | 340m | 921m | 1.43k | 16623 | 24739 | 6500 | 213m | 858m | 1.38k | 15931 | 20653 | 6245 | 260m | 951m | 1.47k |
| Potts et al. [269] | M $ | – | – | – | – | – | – | 5269 | 4789 | 3090 | 607m | 2.12k | 3.1k | 5368 | 4882 | 3179 | 464m | 2.26k | 3.66k | 5322 | 4421 | 3218 | 816m | 2.71k | 4.12k |
| Morato et al. [222] | M $ | 3693 | 6234 | 3551 | 16.9m | 765m | 1.32k | 4024 | 6562 | 3598 | 557m | 2.99k | 4.13k | 4034 | 6473 | 3530 | 1.16k | 3.92k | 5.45k | 3823 | 5899 | 3540 | 2.59k | 7.21k | 11.3k |
| Morganti et al. [225] | B $ | 863 | 1042 | 0 | 36.1m | 175m | 288m | 856 | 1001 | 0 | 107m | 485m | 640m | 855 | 984 | 0 | 157m | 614m | 837m | 784 | 803 | 0 | 247m | 727m | 844m |
| Aikens et al. [8] | M $>$ 25 | – | – | – | – | – | – | 16688 | 16649 | 8386 | 977m | 3.78k | 7.49k | 16611 | 16610 | 8389 | 1.44k | 5.51k | 11.8k | 16255 | 16284 | 8179 | 3.73k | 17.4k | 33.6k |
| Kölzsch et al. [187] | B $>$ 650 | 5180 | 0 | 7 | 105m | 9.99k | 71.5k | 5975 | 0 | 1883 | 1.57k | 190k | 551k | 6005 | 0 | 1882 | 1.54k | 353k | 883k | 5946 | 0 | 1837 | 53.3k | 1398k | 2505k |
| Benitez et al. [28] | M $>$ 25 | 76969 | 73518 | 31624 | 287m | 1.94k | 3.03k | 77809 | 74118 | 32071 | 2.83k | 10.8k | 17.4k | 77353 | 73692 | 31894 | 4.07k | 16.6k | 27k | 72223 | 68370 | 29627 | 8.96k | 45.4k | 75.7k |
| Naniwadekar et al. [236] ( Buceros bicornis ) | B $ | 1220 | 1650 | 243 | 136m | 792m | 1.38k | 1283 | 1695 | 260 | 606m | 1.74k | 4.82k | 1270 | 1656 | 261 | 279m | 3.78k | 8.9k | 1151 | 1317 | 217 | 370m | 14.9k | 19.7k |
| Naniwadekar et al. [236] ( Rhyticeros undulatus ) | B $ | 600 | 557 | 0 | 746m | 4.54k | 5.96k | 631 | 548 | 0 | 2.39k | 4.97k | 7.28k | 628 | 510 | 0 | 1.58k | 5.5k | 6.82k | 579 | 418 | 0 | 2.16k | 6.17k | 8.36k |
| Newman et al. [241] | M $ | 861 | 962 | 507 | 35.2m | 375m | 574m | 822 | 947 | 517 | 411m | 937m | 1.98k | 776 | 884 | 501 | 357m | 1.23k | 1.87k | 363 | 396 | 349 | 476m | 1.56k | 1.62k |
| Padget et al. [249] | B $ | 1066 | 1382 | 597 | 2.43k | 26.9k | 49.2k | 1037 | 1339 | 572 | 19.5k | 185k | 374k | 1008 | 1285 | 542 | 28k | 342k | 507k | 697 | 745 | 277 | 100k | 796k | 823k |
| Mestre et al. [218] | Marine | 99 | 78 | 34 | 232m | 9.78k | 40.5k | 644 | 609 | 289 | 1.12k | 11.9k | 38k | 706 | 637 | 305 | 883m | 9.65k | 41.9k | 711 | 594 | 277 | 2.09k | 12.7k | 47.4k |
| Pezzo et al. [258] | B $ | 104 | 153 | 181 | 2.15k | 31.5k | 37.5k | 96 | 141 | 177 | 26k | 132k | 133k | 85 | 127 | 149 | 67.5k | 139k | 140k | – | – | – | – | – | – |
| Piironen et al. [259] | B $>$ 650 | 10816 | 13704 | 5500 | 81.1m | 2.26k | 62.2k | 10754 | 13454 | 5433 | 845m | 39.1k | 532k | 10721 | 13158 | 5381 | 739m | 91.3k | 845k | 10210 | 11796 | 5348 | 2.6k | 1180k | 2280k |
| Pillco Huarcaya et al. [261] | M $ | 275 | 217 | 0 | 24.1m | 489m | 987m | 382 | 320 | 0 | 649m | 4.78k | 6.52k | 413 | 366 | 0 | 1.23k | 6.4k | 9.53k | 411 | 300 | 0 | 6.25k | 13.3k | 13.9k |
| Pokrovsky et al. [264] | B $>$ 650 | 23401 | 26170 | 4546 | 37.1m | 6.77k | 33.4k | 25943 | 28476 | 4768 | 833m | 83.7k | 209k | 26058 | 28517 | 4749 | 872m | 139k | 333k | 25885 | 28467 | 4534 | 1.74k | 640k | 1191k |
| Porteus et al. [267] | M $ | 4340 | 5016 | 2369 | 42.4m | 640m | 974m | 4528 | 4934 | 2507 | 289m | 1.03k | 2.71k | 4506 | 4593 | 2483 | 176m | 1.05k | 2.61k | 4089 | 3423 | 2209 | 230m | 1.05k | 2.82k |
| Power et al. [273] | M $ | – | – | – | – | – | – | – | – | – | – | – | – | 264 | 252 | 182 | 1.41k | 6.16k | 8.28k | 302 | 282 | 191 | 2.98k | 10.3k | 13.2k |
| Power et al. [272] | M $ | – | – | – | – | – | – | 584 | 576 | 0 | 907m | 4.93k | 7.14k | 584 | 571 | 0 | 1.83k | 7k | 10.4k | 587 | 556 | 0 | 5.52k | 16.9k | 21.7k |
| Prugh et al. [275] ( Canis latrans ) | M $ | 0 | 0 | 0 | 28.7m | 28.7m | 28.7m | 12072 | 13760 | 7595 | 1.29k | 4.28k | 5.91k | 12119 | 13836 | 7535 | 1.39k | 4.78k | 7.07k | 11980 | 13311 | 6975 | 1.42k | 4.92k | 8.03k |
| Prugh et al. [275] ( Lynx rufus ) | M $ | – | – | – | – | – | – | 9357 | 8038 | 3751 | 1.4k | 4.88k | 6.77k | 9633 | 8278 | 4131 | 2.11k | 7.21k | 10.6k | 9526 | 8054 | 3917 | 3.21k | 12.2k | 22.9k |
| Anderson et al. [11] ( Larus argentatus ) | B $>$ 650 | 2728 | 2266 | 683 | 247m | 17.3k | 41.6k | 10027 | 9848 | 4335 | 1.98k | 72.4k | 179k | 10030 | 9880 | 4332 | 1.47k | 106k | 285k | 10192 | 10009 | 4338 | 3.85k | 414k | 1235k |
| Ronconi and Shlepr [282] | B $>$ 650 | 10028 | 6087 | 1557 | 85.2m | 20.6k | 34.1k | 11286 | 7773 | 2309 | 9.57k | 37.7k | 53.1k | 11329 | 7671 | 2406 | 513m | 37.5k | 66.3k | 11024 | 6144 | 1704 | 1.74k | 52k | 518k |
| Boardman et al. [33] | M $ | 638 | 630 | 470 | 323m | 6.09k | 9k | 736 | 718 | 505 | 4.19k | 9.16k | 9.98k | 730 | 712 | 496 | 42.7m | 4.66k | 8.95k | 640 | 579 | 383 | 387m | 8.93k | 9.76k |
| Hennig et al. [144] ( Equus ferus ) | M $ | – | – | – | – | – | – | 8457 | 8495 | 4170 | 1.29k | 5.42k | 8.67k | 8448 | 8492 | 4158 | 1.32k | 6.03k | 10.8k | 8367 | 8328 | 4007 | 2.03k | 9.23k | 13.2k |
| Schloesing et al. [289] | M $ | 390 | 434 | 261 | 62.2m | 5.43k | 9.19k | 388 | 414 | 254 | 275m | 9.33k | 9.44k | 375 | 398 | 245 | 90.8m | 6.83k | 9.54k | 282 | 199 | 130 | 6.85k | 9.6k | 9.63k |
| Schweitzer et al. [292] | B $>$ 650 | 6168 | 6379 | 0 | 35.8m | 5.13k | 22k | 6414 | 6556 | 0 | 919m | 30.5k | 80.3k | 6515 | 6608 | 0 | 1.45k | 48.2k | 157k | 6468 | 6306 | 0 | 10.4k | 113k | 271k |
| Schwemmer et al. [294] | B $>$ 650 | 11028 | 7992 | 5342 | 122m | 9.91k | 60.4k | 11232 | 8026 | 5342 | 608m | 194k | 492k | 11144 | 7896 | 5252 | 492m | 333k | 864k | 10270 | 6971 | 4559 | 2.95k | 1637k | 2244k |
| Serieys et al. [297] | M $ | 3711 | 4460 | 2543 | 135m | 725m | 1.31k | 4378 | 5336 | 2109 | 870m | 2.2k | 2.74k | 4387 | 5237 | 2041 | 1.19k | 2.55k | 3.14k | 4247 | 4248 | 2051 | 1.26k | 2.52k | 3.09k |
| Serieys et al. [300] ( Lynx rufus ) | M $ | 18044 | 14000 | 8675 | 147m | 802m | 1.18k | 19631 | 15539 | 9332 | 893m | 2.57k | 3.64k | 19501 | 15373 | 9220 | 1.03k | 3.13k | 4.03k | 18205 | 13670 | 8216 | 934m | 3.01k | 3.95k |
| Serieys et al. [300] ( Urocyon cinereoargenteus ) | M $ | 207 | 464 | 0 | 113m | 589m | 714m | 351 | 540 | 0 | 468m | 1.07k | 1.4k | 348 | 526 | 0 | 463m | 1.04k | 1.55k | 324 | 448 | 0 | 401m | 936m | 1.09k |
| Serieys et al. [295] | M $ | 1727 | 1099 | 582 | 43.6m | 879m | 1.8k | 4081 | 4444 | 1581 | 782m | 5.77k | 8.92k | 4080 | 4444 | 1579 | 1.18k | 8.52k | 11.9k | 3997 | 4280 | 1509 | 3.37k | 17.6k | 21.6k |
| Setyawan et al. [302] | Marine | 276 | 161 | 62 | 833m | 3.21k | 4.31k | 409 | 268 | 133 | 2.79k | 16k | 27.2k | 570 | 380 | 133 | 2.91k | 21.5k | 31.1k | 563 | 314 | 100 | 7.16k | 40.8k | 47k |
| Yanco et al. [361] ( Grus nigricollis ) | B $ | 8343 | 2913 | 838 | 109m | 2.46k | 10.3k | 8541 | 3272 | 722 | 1.11k | 8.69k | 82.5k | 8942 | 3947 | 976 | 591m | 10.5k | 125k | 9037 | 3862 | 1013 | 1.26k | 138k | 159k |
| Thaker et al. [326] | M $>$ 25 | 31664 | 14432 | 6118 | 247m | 1.22k | 2.15k | 33145 | 15258 | 6332 | 2.29k | 6.33k | 9.21k | 32961 | 14802 | 6147 | 3.11k | 9.13k | 12.6k | 30950 | 11380 | 4925 | 7.16k | 21.6k | 33.4k |
| Spiegel et al. [318] ( Gyps africanus ) | B $ | 6921 | 9852 | 2891 | 119m | 32.3k | 47.7k | 7380 | 10539 | 3118 | 6.96k | 108k | 177k | 7377 | 10495 | 3125 | 25.3k | 139k | 195k | 6992 | 9521 | 3008 | 57.5k | 219k | 309k |
| Spiegel et al. [318] ( Torgos tracheliotus ) | B $ | 4490 | 6063 | 971 | 957m | 32.5k | 45.7k | 4813 | 6367 | 1037 | 9.25k | 119k | 136k | 4817 | 6208 | 1047 | 24.3k | 127k | 149k | 4699 | 5447 | 1008 | 31.7k | 145k | 303k |
| Spiegel et al. [319] | B $>$ 650 | 2077 | 2561 | 2037 | 303m | 32.4k | 46.4k | 2222 | 2685 | 2054 | 8.24k | 87.7k | 118k | 2224 | 2612 | 1907 | 21.5k | 96.8k | 122k | 2147 | 2097 | 1308 | 37.6k | 121k | 144k |
| Todd et al. [328] | M $ | 106 | 97 | 70 | 11m | 86.9m | 111m | 108 | 77 | 37 | 48.8m | 314m | 334m | 103 | 62 | 28 | 65.2m | 319m | 330m | 57 | 17 | 8 | 54.1m | 324m | 328m |
| Toivonen et al. [331] | M $ | 1 | 15 | 0 | 213m | 356m | 369m | 1076 | 1517 | 670 | 548m | 2.58k | 4.88k | 1205 | 1617 | 690 | 518m | 3.35k | 6.69k | 1150 | 1470 | 679 | 706m | 3.93k | 11.8k |
| Patterson et al. [251] | M $ | – | – | – | – | – | – | 701 | 856 | 7 | 1.99k | 10.4k | 16.7k | 748 | 850 | 3 | 5.04k | 15k | 20.7k | 736 | 594 | 0 | 8.43k | 24.6k | 34.3k |
| Wagner et al. [344] | B $ | 129 | 56 | 0 | 36.8m | 217m | 272m | 124 | 23 | 0 | 111m | 264m | 291m | 115 | 25 | 0 | 38.9m | 259m | 380m | 18 | 0 | 0 | 44.6m | 246m | 251m |
| Wall et al. [347] | M $ | 186 | 179 | 0 | 163m | 1.19k | 1.68k | 181 | 161 | 0 | 2.03k | 4.95k | 5.62k | 175 | 143 | 0 | 1.74k | 5.26k | 5.57k | 64 | 10 | 0 | 6.52k | 7.43k | 7.54k |
| Warret Rodrigues and Roth [349] ( Vulpes lagopus ) | Marine | 1317 | 1135 | 158 | 455m | 3.89k | 5.26k | 1380 | 1199 | 377 | 2.04k | 6.72k | 8.44k | 1368 | 1157 | 393 | 1.97k | 5.57k | 7.16k | 1250 | 830 | 321 | 2.29k | 5.39k | 6.85k |
| Warret Rodrigues and Roth [349] ( Vulpes vulpes ) | M $ | 1194 | 952 | 1467 | 101m | 2.61k | 4.29k | 1513 | 1311 | 1890 | 1.79k | 8.07k | 9.74k | 1514 | 1292 | 1975 | 2.55k | 8.68k | 10.8k | 1318 | 969 | 1922 | 3.24k | 10k | 12.9k |
| Warwick-Evans et al. [351] | B $ | 674 | 740 | 347 | 1.14k | 35k | 58k | 652 | 665 | 274 | 30.1k | 139k | 152k | 629 | 632 | 219 | 76.3k | 145k | 163k | 325 | 286 | 68 | 74.4k | 112k | 181k |
| Wicks et al. [355] | M $ | – | – | – | – | – | – | 276 | 359 | 0 | 507m | 2.57k | 4.44k | 313 | 369 | 0 | 1.05k | 3.43k | 5.31k | 307 | 362 | 0 | 3.54k | 10k | 11.3k |
| EURODEER: Alta Val di Non ( Cervus elaphus ) | M $ | 25277 | 25136 | 0 | 50.7m | 392m | 704m | 25436 | 25091 | 0 | 435m | 1.32k | 2.21k | 25256 | 24846 | 0 | 270m | 1.37k | 2.82k | 23073 | 21896 | 0 | 383m | 2.59k | 10.4k |
| EURODEER: Bondone ( Capreolus capreolus ) | M $ | 191 | 252 | 0 | 30.9m | 284m | 354m | 5468 | 5239 | 0 | 218m | 711m | 1.46k | 5476 | 5192 | 0 | 181m | 775m | 2.62k | 5415 | 4832 | 0 | 239m | 2.49k | 4.65k |
| EURODEER: Val Rendena ( Cervus elaphus ) | M $ | 5 | 0 | 0 | 202m | 351m | 361m | 8519 | 8139 | 0 | 185m | 676m | 1.42k | 8508 | 8043 | 0 | 156m | 821m | 1.84k | 8077 | 6933 | 0 | 206m | 1.27k | 6.04k |
| d’Entremont et al. [76] | B $ | 844 | 1135 | 477 | 1.19k | 36.9k | 46.6k | 912 | 1163 | 472 | 37.9k | 112k | 154k | 925 | 1099 | 476 | 45.9k | 116k | 151k | 695 | 542 | 206 | 43.9k | 130k | 171k |
| Ágústsdóttir and Þórisson [3] | M $>$ 25 | 22 | 28 | 20 | 47.9m | 245m | 633m | 4350 | 6198 | 2586 | 1.78k | 7.47k | 11.9k | 4336 | 6158 | 2544 | 2.77k | 12.6k | 19.9k | 4211 | 5600 | 2082 | 8.33k | 40.7k | 56.3k |
| Škrábal et al. [314] | B $>$ 650 | 290 | 427 | 82 | 806m | 27.3k | 40.8k | 601 | 851 | 213 | 16.8k | 167k | 228k | 581 | 801 | 208 | 84.3k | 224k | 304k | 379 | 394 | 98 | 437k | 716k | 739k |
| van Toor et al. [336] | B $ | 1789 | 0 | 6720 | 25.7m | 1.1k | 4.34k | 2395 | 0 | 7765 | 474m | 5.88k | 29.1k | 2490 | 0 | 7819 | 236m | 13.6k | 146k | 2424 | 0 | 7439 | 2.03k | 24.7k | 306k |
| van Toor et al. [339] | B $>$ 650 | 8839 | 0 | 20835 | 35.9m | 1.81k | 39.8k | 9585 | 0 | 22518 | 655m | 11.7k | 284k | 9678 | 0 | 22893 | 418m | 85k | 469k | 9833 | 0 | 22860 | 2.42k | 672k | 1219k |
| Kölzsch et al. [188] ( Branta leucopsis ) | B $>$ 650 | 10 | 13 | 8 | 875m | 54.3k | 61k | 3726 | 3272 | 1883 | 822m | 20.2k | 286k | 3843 | 3438 | 2153 | 1.08k | 106k | 554k | 3975 | 3589 | 2247 | 4.23k | 964k | 2176k |
| Yanco et al. [361] ( Grus grus ) | B $>$ 650 | 24479 | 17645 | 14529 | 160m | 6.06k | 33.9k | 24923 | 17843 | 14911 | 2.08k | 22k | 168k | 25769 | 17756 | 14768 | 774m | 37.8k | 235k | 25507 | 15994 | 13858 | 2.52k | 352k | 855k | 
Table 11 : Train and test details for every study in MoveBench (continued). 

### C.2 Details on raster preparation 
Raster sources and layer families. Most layers are downloaded from Google Earth Engine. The layers that are not available on Google Earth Engine—Human Footprint Index and BioClim—are downloaded in full as local GeoTIFF archives. 

Timescale-specific extent and scale. We determine both raster extent and raster scale from movement statistics in the training split at the target forecast horizon. We first identify valid interval steps after partitioning each
trajectory into temporally coherent “bursts” (segments of uninterrupted movement). By default, we treat inter-fix gaps above the 0.999 quantile of an individual’s revisit-time distribution as burst boundaries, so very large
temporal gaps do not create artificial long-distance steps. We then compute a conservative spatial radius $b$ from the valid training-step lengths $L$ : 

$b=\min\!\left(2.0\times Q_{0.95}(L),\;Q_{0.99}(L)\right),$ 
where $Q_{q}(L)$ denotes the $q$ -quantile step length. This is the spatial range we consider as “available” to the animal during its next step, and is equal to the minimum of double its 95th percentile step length and its 99th percentile step length.
This ensures that nearly all observed steps will have raster coverage while reducing the influence of any outliers. We use $b$ as the half-width of the
square spatial context around a focal point, so each local raster patch covers a square of side length $2b$ .
We report the quantiles computed for each study in Tab. 11 . 

We choose the stored resolution according to a target downloaded chip size of $101\times 101$ pixels to match prior work [ 105 ] .
If a chip has half-width $b$ , then a $101\times 101$ grid
spans the full width $2b$ with 101 pixels across each side, so the corresponding pixel size is $2b/101$ .
For a layer with native resolution $s_{\mathrm{native}}$ , we
therefore store it at 

$s=\mathrm{clip}\!\left(s_{\mathrm{native}},\;\frac{2b}{101},\;\frac{2b}{3}\right).$ 
The lower clamp, $2b/101$ , prevents fine-resolution products such as AlphaEarth (10m resolution) or DEM (30m resolution) from producing source chips that are much denser than the eventual $101\times 101$ grid at long horizons, which would waste storage.
The upper clamp, $2b/3$ , prevents coarse products such as ERA5 fields (11–28km resolution) from collapsing to one or two pixels across the chip at short horizons. We apply this rule independently to each layer because their native resolutions differ by orders of magnitude. 

We use two storage modes, depending on how a layer varies in time and how much reuse we expect across points: (1) We store chips for every observed point for layers with high temporal resolution, such as ERA5, Landsat, Dynamic World probabilities, and time-varying marine layers.
Each chip is a square crop centered on the observed location with half-width $b$ . (2) For layers that are static or annual and can therefore serve many points within the same study, we instead construct and store study-level tiles , reusable larger rasters. These are constructed by grouping points into coarse longitude-latitude buckets, separately within each data split, then expanding each group of points by the movement radius $b$ , handling antimeridian crossing explicitly when needed, and converting the resulting buffered rectangles into a regular global tile grid whose cell size is $350\times s$ square meters.
We keep only tiles that intersect at least one buffered rectangle. For annual layers, we reuse the same spatial tile plan for each resolved year.
Tiled layers include DEM, distance-to-water, bathymetry, distance-to-shore, MODIS, and AlphaEarth.
The Human Footprint Index and BioClim layers are also study-level in this sense, but we read them from local global raster archives rather than downloading study-specific copies from Earth Engine. 

Earth Engine query logic. We query different layers with source-specific temporal rules.
For ERA5-Land hourly layers, we select the nearest image within $\pm 1$ hour of the focal timestamp. If ERA5-Land leaves any pixels masked, we fill those masked pixels from the
corresponding bands in the ERA5 hourly collection. For ERA5-Land daily aggregates, we select the nearest image within $\pm 1$ day. If the daily aggregate is masked, we fill the six
meteorological bands that also exist in the ERA5 daily collection—2 m air temperature, 2 m dewpoint temperature, total precipitation, surface pressure, and the two 10 m wind
components—from ERA5 daily. The radiative flux bands and snow depth remain missing when no ERA5-Land daily aggregate is available. 

For layers that are composites over some time range $T$ ( e.g. for Landsat, $T=$ 8-days), we query the most recent composite in the interval $[t-T\text{},t]$ . For Landsat, if the 8-day composite is missing or
masked at some pixels, we fill the missing pixels from the most recent 32-day composite in $[t-32\text{ days},t]$ . We then derive NDVI, EVI, NDWI, NDSI, and BAI from the multispectral bands after loading. 

For NOAA OISST, we compute a 30-day mean and a 30-day standard deviation of sea-surface temperature over
the interval $[t-30\text{ days},t]$ . For Copernicus chlorophyll, we compute a 30-day mean over the same interval. For HYCOM currents, we select the latest image in $[t-1\text{ day},t]$ and derive current speed as $\sqrt{u^{2}+v^{2}}$ from the eastward and northward surface components. 

Dynamic World requires special handling because the product begins on 2015-06-23 and because cloud-free daily coverage is irregular. If the focal timestamp is earlier than 2015-06-23, we
use the median Dynamic World probability image over the first year of product availability, 2015-06-23 through 2016-06-23. Otherwise, we compute a median over a $\pm 15$ -day window around
the focal timestamp, and if that window contains no imagery we widen it to $\pm 30$ days. 

For annual shared layers, we resolve the year from the focal timestamp and then snap to the nearest available year in the source archive when the exact year is missing. This rule applies to
annual MODIS land cover, annual MODIS vegetation fractions, and annual AlphaEarth embeddings. Within the resolved year, we use a earliest available annual image.
AlphaEarth’s coverage is limited to 2017–2025. For studies outside this time range, we use the nearest year. 

For shared static layers, we query fixed products directly. We obtain elevation by mosaicking the Copernicus GLO-30 DEM. We derive distance to water from the JRC Global Surface Water max_extent mask using cumulative geodesic cost and clip the result at 30 km. We derive distance to shore from the latest MOD44W water_mask , computing cumulative cost
from land and clipping the result at 100 km. We read bathymetric depth from the static Copernicus marine layer. 

Reading windows and aligning layers. Downloads from different sources do not share a common grid, CRS, or resolution, so we align them when we build model inputs. For shared tiles, we identify all stored tiles whose
bounding boxes intersect the requested lat-lon window and merge them on demand.
For raster-based datasets, we reproject all layers for each sample onto a shared grid in a WGS84 azimuthal equidistant (AEQD) projection centered on the step’s starting location.
We warp every other layer onto the
same extent, affine transform, and output array shape.
We use bilinear interpolation for continuous layers and nearest-neighbor interpolation for categorical layers. 

Model-specific data preparation and storage. We store raster data in three layers.
First is the raw rasters including chips and tiles, separated by studies and timescales. 

Second, to improve the efficiency of training and evaluating SSF-style models, we pre-compute covariate feature vectors for observed and candidate points, and store them as dense arrays in dedicated files.
For each layer, we store one floating-point array of sampled values and one boolean array of
sampled validity flags.
We also store one structured shared array containing candidate coordinates, timestamps, step lengths, turn angles, individual identifiers, burst identifiers, and
point identifiers.
We memory-map these arrays during reading so that later stages can load only the needed rows and bands. 

Third, for deepSSF, which trains on rasters, we store fully aligned raster tensors in streaming tar shards to reduce data loading time during training and evaluation, as loading many small GeoTIFF files for every forward pass is otherwise extremely slow. Each sample contains the spatial tensor, scalar time features, start bearing, target grid, and the start-point identifier. We use the WebDataset library to create these Polosukhin and Contributors [266] . 

## Appendix D Metrics 
Here we provide some additional information about the energy score ( Sec. 5 ) and its derivation. 3 3 3 Thanks to Johannes Signer for contributing to this exposition. Recall that, for a given trajectory step $(\ell,t)$ 
and forecast distribution $P_{t,\Delta}$  (see Sec. 3 ), the energy score evaluated against $\ell_{t+\Delta}$ , the ground truth location at time $t+\Delta$ , is: 

$\operatorname{ES}\!\left(P_{t,\Delta},\,\ell_{t+\Delta}^{\mathrm{obs}}\right)=\underbrace{\mathbb{E}_{X\sim P_{t,\Delta}}\bigl\|X-\ell_{t+\Delta}^{\mathrm{obs}}\bigr\|_{2}}_{\text{expected $L_{2}$ error of forecast}}-\frac{1}{2}\underbrace{\mathbb{E}_{X,X^{\prime}\sim P_{t,\Delta}}\|X-X^{\prime}\|_{2}}_{\text{spread of forecast}}.$ (2) 

The energy score judges how well a forecast distribution of an animal’s next location matches the location the animal actually moved to. Lower values are better; a perfect, fully certain forecast at the observed location has $ES=0$ . 

### D.1 Definitions 
The terms in Eq. 2 are: 

• $t$ : the time of the current location of the animal. 

• $\Delta$ : the forecast horizon, i.e., how far ahead we forecast (e.g., one step). 

• $P_{t,\Delta}$ : the forecast distribution , i.e. , the model’s probability distribution of where the animal will be at time $t+\Delta$ , given everything known at time $t$ . A model does not predict a single point, but a whole cloud of possible next locations with different probabilities. 

• $\ell^{\mathrm{obs}}_{t+\Delta}$ : the observed location of the animal at time $t+\Delta$ (a 2D vector of $x$ and $y$ coordinates). 

• $X\sim P_{t,\Delta}$ : $X$ is one random location drawn from the forecast distribution. 

• $X,X^{\prime}\sim P_{t,\Delta}$ : two locations drawn independently from the forecast distribution. 

• $\mathbb{E}$ : the expected value, i.e. , the average over all possible draws. 

• $\lVert a-b\rVert_{2}$ : the Euclidean ( $L_{2}$ ) distance between two points $a$ and $b$ : $\sqrt{(a_{x}-b_{x})^{2}+(a_{y}-b_{y})^{2}}$ . 

The two parts of the energy score are: 

• Expected error $=\mathbb{E}\lVert X-\ell^{\mathrm{obs}}_{t+\Delta}\rVert_{2}$ : the average distance between a forecast location and the observed location. Small if the forecast puts its mass close to where the animal actually went. 

• Spread $=\mathbb{E}\lVert X-X^{\prime}\rVert_{2}$ : the average distance between two forecast locations. Small if the forecast is sharp (confident), large if it is wide (uncertain). 

Then, 

$\mathrm{ES}=\text{expected error}-\frac{1}{2}\,\text{spread}$ 

The spread is subtracted, so a forecast is not punished for honest uncertainty. At the same time, a wide forecast always also has a larger expected error, so spreading out “just in case” does not pay off either. The energy score is a proper scoring rule: on average, the best score is achieved by the forecast distribution that matches the true distribution of the animal’s next location. 

Because the ES is a distance, it has the same units as the coordinates ( e.g. , meters). 

### D.2 Calculating the ES from samples 
For most movement models we cannot compute the expectations analytically. Instead, we draw $m$ forecast locations $x_{1},\dots,x_{m}$ from $P_{t,\Delta}$ and replace the expectations by averages. Writing $y=\ell^{\mathrm{obs}}_{t+\Delta}$ for the observed location: 

$\widehat{\mathrm{ES}}\left(\{x_{i}\}_{i=1}^{m},\,y\right)=\underbrace{\frac{1}{m}\sum_{i=1}^{m}\left\lVert x_{i}-y\right\rVert_{2}}_{\text{expected error}}-\frac{1}{2}\,\underbrace{\frac{1}{m^{2}}\sum_{i=1}^{m}\sum_{j=1}^{m}\left\lVert x_{i}-x_{j}\right\rVert_{2}}_{\text{spread}}$ 

where 
• $m$ is the number of forecast points drawn from the model, 

• $x_{i}$ is one forecast point (a 2D location), 

• $y$ is the observed location. 

The two terms are: 

1. $\frac{1}{m}\sum_{i=1}^{m}\lVert x_{i}-y\rVert_{2}$ is the mean distance between each of the $m$ forecast points $x_{i}$ and the observed point $y$ (the expected error). 

2. $\frac{1}{m^{2}}\sum_{i=1}^{m}\sum_{j=1}^{m}\lVert x_{i}-x_{j}\rVert_{2}$ is the mean distance between all pairs of forecast points (the spread). Half of it is subtracted. 

### D.3 A remark on the functional form 
To see why ES takes the form that it does, consider the energy distance [ 279 ] between a predicted distribution $P$ and a true distribution $Q$ : $D^{2}(P,Q)=2\mathbb{E}\|X-Y\|-\mathbb{E}\|X-X^{\prime}\|-\mathbb{E}\|Y-Y^{\prime}\|$ , with $X,X^{\prime}\sim P$ and $Y,Y^{\prime}\sim Q.$ If we had access to the target distribution $Q$ ( i.e. , the true conditional distribution of an animal’s future location), we could compute and try to minimize the energy distance between $Q$ and our predicted distribution $P$ . However, for any given forecast instance we only observe a single realization $y$ , which we treat as a draw from $Q$ . In expectation, the energy score satisfies $\mathbb{E}_{Y\sim Q}\operatorname{ES}(P,Y)=\tfrac{1}{2}D^{2}(P,Q)+\tfrac{1}{2}\mathbb{E}\|Y-Y^{\prime}\|$ , i.e. , in expectation over $Q$ the energy score is the energy distance between $P$ and $Q$ up to a term that does not depend on $P$ . Therefore, minimizing the expected energy score is equivalent to minimizing the energy distance. 

## Appendix E Method details 
Integrated step-selection functions (iSSF). iSSFs [ 12 ] and their extensions model the probability of an animal’s next step as a function of both movement features ( e.g. velocity) and environmental features (see Tab. 2 ). In practice this is implemented as a conditional logistic regression. At training time, a set of future candidates $C_{t,\Delta}=\{\ell_{t+\Delta},t+\Delta\}_{i=1}^{n_{cand}}\in\mathcal{X}$ is sampled from parametric distributions fit to the training data. A model then predicts movement probabilities $P_{t,\Delta}$ over the discrete set of candidates $C_{t,\Delta}$ . 

In our experiments, we benchmark two iSSF baselines: (1) iSSF Linear uses a simple linear layer as the prediction function, matching prior work. Depending on the experiment, inputs may include movement-derived, time-derived, and environmental covariates, as well as linear “interactions” between them. (2) iSSF MLP uses a multilayer perceptron (MLP) in place of the linear layer used by standard SSFs. We include the same set of covariates, but no interaction terms, instead allowing the MLP to learn any linear or nonlinear interactions between input variables. 

MoveFormer. MoveFormer [ 60 ] utilizes the same candidate-scoring framework as iSSFs, but incorporates several attention-based [ 341 ] components. First, it adds additional trajectory history before the most recent step by summarizing past steps using a transformer encoder, with one token per historical step. It then embeds the current set of candidates, performs dot-product attention between the historical embedding and each candidate embedding, and outputs candidate selection probabilities over the same discrete support as iSSFs. MoveFormer also includes token representing the taxonomy of the species of interest, and is the only baseline designed to be trained across studies and across species. 

deepSSF. deepSSF [ 105 ] replaces the candidate scoring of iSSFs with raster inputs processed by (1) a convolutional habitat-selection head, which captures spatial structure over the range of possible next steps, and (2) a movement head with convolutional, pooling, and fully connected layers that predicts the parameters of a step-length and turn-angle movement kernel. The resulting habitat-selection and movement surfaces are then combined to produce a predicted next-step probability surface. 

### E.1 Implementation 
We implement iSSFs in PyTorch. For each valid step start, we construct one discrete choice set containing
$n_{\text{cand}}$ sampled candidates plus the observed endpoint, so each training example has $P=n_{\text{cand}}+1$ alternatives. We fit candidate proposal distributions on the
training split only. Step lengths are sampled from a Gamma distribution fit to valid training-step lengths (with location fixed at zero), and turn angles are sampled from a von Mises
distribution fit to valid training turn angles, matching prior work [ 12 ] . If either parametric fit fails, we fall back to empirical resampling from the corresponding training distribution. 

For each candidate, we compute three movement features—step length, log step length, and $\cos(\text{turn angle})$ —and we sample all environmental covariates at the candidate endpoint. We standardize environmental covariates with training-split means and standard deviations, and we standardize the three movement features using the corresponding training-split
moments. When time covariates are enabled, we encode time of year and time of day as four cyclic features $(\sin,\cos)$ ; when individual identity is enabled, we include an indexed individual-specific effect. 

For iSSF Linear , we use a linear utility function with three groups of terms: (i) one coefficient for each environmental covariate at the candidate endpoint, (ii) one coefficient for each movement feature (step length, log step length, and $\cos(\text{turn angle})$ ), and (iii) one coefficient for each pairwise product between a movement feature and an environmental covariate. When time covariates are present, we also include time main effects
together with time-by-environment and time-by-movement interactions. The resulting choice probability is 

$\Pr(y_{i}=p\mid C_{i})=\frac{\exp(\eta_{ip})}{\sum_{j=1}^{P}\exp(\eta_{ij})}.$ 
We train this model with cross-entropy loss over the $P$ alternatives in each choice set, taking the observed endpoint as the target class. This is algebraically the same likelihood as conditional logistic regression.
Standard R implementations typically fit the same model by reshaping the data into one row per alternative, defining one stratum per step, and optimizing the equivalent conditional logit /
Cox partial likelihood with clogit . Our implementation differs in data layout and optimizer. We use tensorized batches of whole choice sets and optimize the same conditional likelihood with Adam, which lets us share one training and evaluation pipeline across the PyTorch baselines and scale to repeated large-benchmark runs. 

For iSSF MLP , we keep the same candidate-generation procedure, feature construction, and conditional choice loss, but we replace the linear score $\eta_{ip}$ with an multi-layer perceptron applied
candidate-wise to the concatenated feature vector. For iSSF-MLP we do not manually specify interaction terms. Instead, the network receives the base movement, environmental, temporal, and optional individual-level inputs and learns linear and nonlinear interactions directly. We train both iSSF variants with the same PyTorch training scaffold, using minibatches of choice sets, Adam optimization, checkpointing, and early stopping on held-out negative log-likelihood. 

## Appendix F Hyperparameters 
Covariates. For all experiments we include some experiment-specific set of the environmental covariates in Tab. 2 , as well as movement and time-derived covariates for all methods, which have been shown to improve performance in prior work [ 12 , 104 , 105 ] .
First, for two locations $\ell$ and $\ell^{\prime}$ , we define a step beginning at $\ell$ and ending at $\ell^{\prime}$ with displacement vector $\delta\ell^{\prime}=\ell^{\prime}-\ell$ . Then, the corresponding step length is $d^{\prime}=\|\delta\ell^{\prime}\|_{2}$ . When $d^{\prime}>0$ , we define the corresponding bearing as the angle
$\theta^{\prime}=\operatorname{atan2}\!\bigl((\delta\ell^{\prime})_{2},(\delta\ell^{\prime})_{1}\bigr)\in(-\pi,\pi]$ .
Finally the turn angle is the signed angular increment between successive bearings,
$\alpha^{\prime}=\operatorname{wrap}\!\bigl(\theta^{\prime}-\theta\bigr)\in(-\pi,\pi]$ . 

We then include as covariates for each observed and candidate step: (1) step length, (2) log step length, (3) cosine of turn angle, (4-5) sine and cosine of normalized day-of-year, and (6-7) sine and cosine of normalized time-of-day [ 12 , 104 ] . For iSSF Linear, we include linear interaction terms between all movement- and time-derived variables and all environmental variables, following prior work [ 12 ] . That is, for each movement- or time-derived variable and each environmental variable, we construct an additional feature equal to their product. This results in $(7+1)\times 160=1280$ input features for iSSF Linear and $7+160=167$ input features for the other methods.
We z-score normalize environmental and movement covariates using training set statistics. 

Candidate selection. To be consistent with prior work, we fit a gamma distribution for step-lengths and a Von Mises distribution to turn-angles for all experiments. We use $n_{cand}=100$ candidates for all steps for all experiments. 

Time horizons. We evaluate forecasting methods at a fixed set of forecast horizons $\Delta\in\{\text{1 hour},\text{12 hours},\text{1 day},\text{7 days}\}$ . For each horizon $\Delta$ , we evaluate Eq. 1 at every test-set observation $(\ell_{n},t_{n})$ for which a valid target location is available within a tolerance of time $t_{n}+\Delta$ . We call this set of observations $\tau_{\Delta}$ .
We then average these scores over forecast origins for each individual to obtain a per-individual per-timescale mean score $\operatorname{ES}_{\Delta}=\frac{1}{|\tau_{\Delta}|}\ \sum_{i=1}^{|\tau_{\Delta}|}\operatorname{ES}(P_{t_{i},\Delta},\ell_{t_{i}+\Delta})$ . For our experiments, we set this tolerance to $\pm\Delta/2$ to accommodate heterogeneity in sampling rates across studies when aggregating results. 

There are a small number of studies that have no valid test set observations for a given timescale due to either no matching end steps within this tolerance or a native sample rate larger than the specified timescale ( e.g. studies that were originally sampled with fix rates longer than one hour). During evaluation, we simply skip these study-timescale pairs. Any relevant aggregations ( e.g. Fig. 3 ) do not consider skipped study-timescale pairs in their mean and variance calculations. 

Evaluation extent. To standardize evaluation, we generate predictions for each method over the entire $101\times 101$ pixel raster of every test point at every time horizon, and compute energy scores on this $101\times 101$ discrete domain. For methods that are trained with candidate points sampled from parametric distributions ( i.e. iSSF and MoveFormer), we first compute the renormalized probability assigned to each raster cell under the fitted step-length and turn-angle distributions and then combine this with the model output for each cell to obtain the final predictive surface. This corrects for the mismatch between training on non-uniformly sampled candidate locations and evaluating on a fixed uniform grid. In Sec. G.4 we compare evaluating SSF-style methods on the full grid vs. only on subsampled candidate points. 

Hyperparameters. We first perform a small hyperparameter sweep of all methods on MoveBench -Mini for fair comparison.
For iSSF linear, we swept over two batch sizes and three learning rates; for iSSF MLP, we swept over batch size, learning rate, number of hidden layers, and hidden layer size; for deepSSF, we swept over learning rate, output channels, and hidden dimension; for MoveFormer, we swept over learning rate, number of transformer layers, number of transformer heads, and context length. We used the best setting from each method for all of our main results.
We train the iSSF methods on CPU and deepSSF and MoveFormer on a GPU cluster.
We use the temporal hold-out sets as validation during training. We evaluate methods during training roughly every $10,000$ training samples and perform early stopping if validation loss has not decreased in $10$ evaluation runs. We then evaluate the best checkpoint according to validation loss on both test sets. 

## Appendix G Additional experiment details 
### G.1 All experimental results 
Table 12 : Raw energy scores for each study and method. Lower is better. Dashes indicate unavailable results. 
| Study | Method | ES, Temporal split $\downarrow$ | ES, Temporal split $\downarrow$ | ES, Temporal split $\downarrow$ | ES, Temporal split $\downarrow$ | ES, Individual split $\downarrow$ | ES, Individual split $\downarrow$ | ES, Individual split $\downarrow$ | ES, Individual split $\downarrow$ |
|---|---|---|---|---|---|---|---|---|---|
| | | 1h | 12h | 1d | 7d | 1h | 12h | 1d | 7d |
| Signer et al. [310] | don’t move | – | 686 | 878 | 1482 | – | – | – | – |
| | crw | – | 538 | 682 | 1100 | – | – | – | – |
| | issf linear | – | 537 | 668 | 1071 | – | – | – | – |
| | issf mlp | – | 522 | 662 | 1056 | – | – | – | – |
| | deepssf | – | 529 | 664 | 1153 | – | – | – | – |
| | moveformer | – | 496 | 627 | 1124 | – | – | – | – |
| Acácio et al. [1] | don’t move | 14709 | 102696 | 185534 | 1150541 | 15027 | 114012 | 188756 | 1098839 |
| | crw | 11345 | 79685 | 130827 | 776299 | 11635 | 88671 | 134543 | 735285 |
| | issf linear | 10693 | 72715 | 98796 | 431919 | 11223 | 82599 | 111520 | 502535 |
| | issf mlp | 10133 | 69791 | 91115 | 381937 | 10847 | 80573 | 102372 | 578088 |
| | deepssf | 7924 | 60409 | 117259 | 396321 | 8408 | 71629 | 122539 | 639376 |
| | moveformer | 6610 | 56057 | 94750 | 422788 | 6055 | 68048 | 112552 | 817330 |
| Wilson et al. [360] | don’t move | 2470 | 17918 | 23475 | 25343 | 2276 | 14058 | 19956 | 35036 |
| | crw | 1913 | 13968 | 18544 | 19991 | 1823 | 11476 | 16371 | 29322 |
| | issf linear | 1842 | 12980 | 17145 | 18195 | 1696 | 10464 | 15184 | 29658 |
| | issf mlp | 1853 | 12711 | 17231 | 17059 | 1696 | 10422 | 15359 | 30897 |
| | deepssf | 1846 | 13700 | 18682 | 20175 | 1707 | 11645 | 17946 | 29853 |
| | moveformer | 1902 | 13736 | 18486 | 19139 | 1788 | 11634 | 16123 | 29929 |
| Tarroux et al. [325] | don’t move | – | – | – | – | 11422 | 102081 | 163748 | 651097 |
| | crw | – | – | – | – | 8327 | 83602 | 136743 | 511375 |
| | issf linear | – | – | – | – | 8269 | 81923 | 130108 | 634303 |
| | issf mlp | – | – | – | – | 8167 | 82158 | 135286 | 452419 |
| | deepssf | – | – | – | – | 8151 | 80929 | 123860 | 689207 |
| | moveformer | – | – | – | – | 5638 | 66264 | 127909 | 429473 |
| Forrest et al. [104] | don’t move | 182 | 1194 | 1028 | 1747 | 131 | 1395 | 956 | 1154 |
| | crw | 156 | 878 | 823 | 1430 | 124 | 1062 | 785 | 983 |
| | issf linear | 157 | 895 | 829 | 1436 | 123 | 1146 | 845 | 979 |
| | issf mlp | 166 | 840 | 869 | 1409 | 137 | 1053 | 843 | 986 |
| | deepssf | 153 | 837 | 814 | 1403 | 118 | 986 | 1161 | 1296 |
| | moveformer | 144 | 675 | 774 | 1518 | 120 | 871 | 726 | 1170 |
| Bartlam-Brooks et al. [15] | don’t move | 451 | 3455 | 4911 | 15903 | 433 | 3308 | 4295 | 12271 |
| | crw | 352 | 2637 | 3795 | 12912 | 336 | 2535 | 3395 | 10518 |
| | issf linear | 348 | 2922 | 4145 | 13661 | 331 | 2682 | 3473 | 10780 |
| | issf mlp | 352 | 2620 | 3823 | 13734 | 336 | 2481 | 3309 | 11319 |
| | deepssf | 344 | 2608 | 3907 | 12587 | 327 | 2458 | 3360 | 10793 |
| | moveformer | 317 | 2524 | 3993 | 13852 | 300 | 2399 | 3480 | 10877 |
| Bastille-Rousseau et al. [18] ( Chelonoidis hoodensis ) | don’t move | 15.4 | 33.8 | 61.7 | 125 | – | – | – | – |
| | crw | 12.3 | 29.2 | 52.9 | 116 | – | – | – | – |
| | issf linear | 12.1 | 28.3 | 49.4 | 96 | – | – | – | – |
| | issf mlp | 11.8 | 27.2 | 47.8 | 87.5 | – | – | – | – |
| | deepssf | 11.9 | 26.5 | 43.2 | 81.6 | – | – | – | – |
| | moveformer | 11.6 | 27.9 | 50.7 | 118 | – | – | – | – |
| Bastille-Rousseau et al. [18] ( Chelonoidis porteri ) | don’t move | 15 | 33.3 | 41.1 | 80.8 | – | – | – | – |
| | crw | 11.2 | 25.1 | 32.6 | 65.7 | – | – | – | – |
| | issf linear | 11.1 | 24.4 | 32 | 61.9 | – | – | – | – |
| | issf mlp | 11.2 | 23.7 | 32 | 61 | – | – | – | – |
| | deepssf | 11.3 | 23.3 | 30.3 | 59.7 | – | – | – | – |
| | moveformer | 10.7 | 22.3 | 31.6 | 69.7 | – | – | – | – |
| Bastille-Rousseau et al. [22] ( Chelonoidis donfaustoi ) | don’t move | 13.5 | 36.6 | 64.6 | 230 | 16.7 | 49.5 | 79.2 | 302 |
| | crw | 10.6 | 30.6 | 53.4 | 195 | 13 | 40.3 | 64.3 | 253 |
| | issf linear | 10.7 | 30.2 | 52.8 | 192 | 13 | 40.2 | 65 | 260 |
| | issf mlp | 10.5 | 30 | 52.4 | 192 | 13 | 40 | 63.4 | 256 |
| | deepssf | 10.5 | 29.6 | 53.4 | 283 | 13 | 39.7 | 69.3 | 519 |
| | moveformer | 9.97 | 29 | 50.8 | 223 | 12.7 | 39.4 | 64.3 | 367 |
| Bastille-Rousseau et al. [22] ( Chelonoidis hoodensis ) | don’t move | – | 23.2 | 39.2 | 105 | – | 26.8 | 49.6 | 128 |
| | crw | – | 20 | 32.8 | 84.1 | – | 23 | 41.2 | 102 |
| | issf linear | – | 20 | 32.7 | 80.3 | – | 24.6 | 43.7 | 111 |
| | issf mlp | – | 19.7 | 32.3 | 77 | – | 22.9 | 41.4 | 101 |
| | deepssf | – | 19.3 | 32.1 | 78.3 | – | 22.1 | 40.5 | 99.7 |
| | moveformer | – | 19 | 33.2 | 91.5 | – | 22 | 41 | 109 |
| Bastille-Rousseau et al. [22] ( Chelonoidis porteri ) | don’t move | 14.7 | 42 | 74.8 | 383 | 11.7 | 30.8 | 50.6 | 182 |
| | crw | 11.3 | 34.5 | 62.5 | 330 | 9.13 | 25.6 | 42.7 | 157 |
| | issf linear | 11.3 | 34.3 | 61.9 | 330 | 9.75 | 26.4 | 45 | 177 |
| | issf mlp | 11.2 | 33.3 | 61 | 323 | 9.07 | 26.1 | 44.8 | 180 |
| | deepssf | 11.2 | 33.5 | 61.5 | 325 | 9.11 | 28.3 | 45 | 154 |
| | moveformer | 10.6 | 32.7 | 59.8 | 426 | 8.59 | 25.4 | 43.5 | 182 |
| Bastille-Rousseau et al. [19] | don’t move | 14.1 | 45.1 | 95.7 | 404 | 16 | 51.7 | 107 | 502 |
| | crw | 11.4 | 39.8 | 83 | 370 | 13.3 | 44.9 | 91.6 | 447 |
| | issf linear | 11.3 | 39 | 79 | 350 | 13.1 | 44.1 | 89.6 | 436 |
| | issf mlp | 11.2 | 38.2 | 78 | 348 | 13 | 43.5 | 91.6 | 485 |
| | deepssf | 11 | 36.5 | 75.5 | 303 | 12.9 | 43.8 | 97.8 | 522 |
| | moveformer | 10.5 | 36.8 | 74.6 | 415 | 12.3 | 42.2 | 85.5 | 499 |
| Yanco et al. [361] ( Grus vipio ) | don’t move | 723 | 2611 | 8714 | 66096 | 528 | 4048 | 13736 | 70021 |
| | crw | 704 | 2664 | 10894 | 78447 | 556 | 3740 | 14914 | 76633 |
| | issf linear | 718 | 2631 | 10056 | 75157 | 561 | 3968 | 13886 | 72646 |
| | issf mlp | 763 | 2908 | 20730 | 154404 | 634 | 3947 | 27104 | 183411 |
| | deepssf | 665 | 2311 | 10383 | 86162 | 522 | 3738 | 17134 | 47692 |
| | moveformer | 665 | 3359 | 12250 | 77812 | 489 | 3814 | 24228 | 79664 |
| Yanco et al. [361] ( Anthropoides virgo ; 26c82518 ) | don’t move | 2878 | 14508 | 24895 | 153212 | 2126 | 10729 | 19061 | 120209 |
| | crw | 2993 | 14374 | 26894 | 160346 | 2308 | 10735 | 20603 | 130433 |
| | issf linear | 2416 | 13664 | 21357 | 130317 | 3483 | 12105 | 21275 | 118599 |
| | issf mlp | 2642 | 13987 | 28710 | 273745 | 2987 | 10994 | 28628 | 248380 |
| | deepssf | 2469 | 12204 | 23979 | 76281 | 2059 | 10566 | 19069 | 143504 |
| | moveformer | 2262 | 17350 | 24338 | 127266 | 2251 | 12008 | 29656 | 107292 |
| Hennig et al. [144] ( Antilocapra americana ) | don’t move | – | 1347 | 1964 | 4774 | – | 1098 | 1545 | 3276 |
| | crw | – | 1010 | 1468 | 3584 | – | 845 | 1201 | 2637 |
| | issf linear | – | 1010 | 1467 | 3592 | – | 848 | 1208 | 2716 |
| | issf mlp | – | 1004 | 1458 | 3553 | – | 846 | 1203 | 2646 |
| | deepssf | – | 988 | 1460 | 3549 | – | 842 | 1212 | 2664 |
| | moveformer | – | 1001 | 1466 | 3679 | – | 800 | 1153 | 2589 |
| Borchering et al. [34] | don’t move | 458 | 1691 | 1726 | 1867 | 492 | 2029 | 1732 | 1933 |
| | crw | 416 | 1380 | 1438 | 1532 | 442 | 1647 | 1417 | 1557 |
| | issf linear | 416 | 1370 | 1420 | 1510 | 446 | 1672 | 1435 | 1585 |
| | issf mlp | 460 | 1330 | 1406 | 1496 | 501 | 1603 | 1500 | 1539 |
| | deepssf | 402 | 1282 | 1378 | 1481 | 445 | 2186 | 2061 | 1580 |
| | moveformer | 406 | 1208 | 1298 | 1445 | 438 | 1306 | 1232 | 1407 |
| Mallon et al. [206] ( Cathartes aura ) | don’t move | 3643 | 14843 | 30107 | 162001 | 3223 | 10709 | 22685 | 119029 |
| | crw | 3486 | 13930 | 27807 | 155217 | 3080 | 10207 | 21749 | 122251 |
| | issf linear | 3370 | 13809 | 26201 | 140192 | 3043 | 10031 | 21774 | 114165 |
| | issf mlp | 3589 | 14036 | 26351 | 167281 | 3266 | 12185 | 32572 | 260620 |
| | deepssf | 3007 | 13086 | 25329 | 127195 | 2812 | 16918 | 33140 | 144993 |
| | moveformer | 2558 | 10990 | 20137 | 112809 | 2453 | 8610 | 16205 | 94851 |
| Mallon et al. [206] ( Coragyps atratus ) | don’t move | 1189 | 3735 | 6025 | 14106 | 6006 | 6325 | 8962 | 12001 |
| | crw | 1289 | 3720 | 5718 | 12244 | 4329 | 5613 | 7889 | 9960 |
| | issf linear | 1228 | 3526 | 5826 | 12184 | 4448 | 6647 | 7816 | 9923 |
| | issf mlp | 1521 | 3921 | 6179 | 11599 | 4820 | 7789 | 9349 | 13917 |
| | deepssf | 1056 | 3230 | 5178 | 12137 | 5153 | 5577 | 8989 | 10925 |
| | moveformer | 1067 | 3305 | 6154 | 11472 | 3907 | 6006 | 8071 | 10989 |
| Dodge et al. [71] | don’t move | 123 | 13632 | 25986 | 127958 | – | 11197 | 18583 | 88166 |
| | crw | 119 | 12979 | 24505 | 129894 | – | 10849 | 18677 | 101220 |
| | issf linear | 119 | 12818 | 23200 | 111820 | – | 11560 | 19451 | 104428 |
| | issf mlp | 119 | 13649 | 24150 | 135738 | – | 12810 | 20398 | 94295 |
| | deepssf | 91.3 | 11080 | 28284 | 120875 | – | 10543 | 19727 | 94188 |
| | moveformer | 119 | 11129 | 19836 | 106666 | – | 9309 | 14309 | 80871 |
| Borrmann et al. [36] | don’t move | 1912 | 5355 | 4453 | 7265 | 2312 | 4131 | 3203 | 4483 |
| | crw | 1824 | 4680 | 3955 | 6209 | 2011 | 3314 | 2642 | 3545 |
| | issf linear | 1823 | 4500 | 3861 | 5785 | 2020 | 3394 | 2774 | 3586 |
| | issf mlp | 2139 | 4562 | 4185 | 5680 | 2299 | 4037 | 3472 | 4136 |
| | deepssf | 1692 | 4043 | 3800 | 5836 | 2070 | 3177 | 2861 | 3964 |
| | moveformer | 2410 | 3676 | 3649 | 5127 | 2266 | 2636 | 2767 | 3446 |
| Cozzi et al. [67] | don’t move | – | 3579 | 5391 | 8582 | – | 4145 | 5907 | 7785 |
| | crw | – | 2902 | 4230 | 6642 | – | 3268 | 4543 | 6012 |
| | issf linear | – | 2844 | 4141 | 6454 | – | 3267 | 4558 | 5845 |
| | issf mlp | – | 2845 | 4119 | 8031 | – | 3330 | 4521 | 7257 |
| | deepssf | – | 2913 | 4055 | 6414 | – | 3728 | 4948 | 6137 |
| | moveformer | – | 2838 | 4008 | 6054 | – | 3252 | 4200 | 5603 |
| Ciuti et al. [61] | don’t move | – | 951 | 1350 | 3361 | – | 1002 | 1293 | 3002 |
| | crw | – | 727 | 1039 | 2540 | – | 760 | 989 | 2225 |
| | issf linear | – | 737 | 1052 | 2525 | – | 763 | 996 | 2248 |
| | issf mlp | – | 719 | 1021 | 2397 | – | 753 | 980 | 2172 |
| | deepssf | – | 707 | 1016 | 2289 | – | 750 | 1020 | 2736 |
| | moveformer | – | 698 | 1046 | 2580 | – | 714 | 996 | 2243 |
| Buitendijk et al. [41] ( Anser albifrons ) | don’t move | 431 | 4162 | 4043 | 10255 | 305 | 2912 | 2547 | 5714 |
| | crw | 413 | 3235 | 3377 | 8288 | 302 | 2518 | 2390 | 5274 |
| | issf linear | 414 | 3144 | 3325 | 7989 | 313 | 2592 | 2445 | 5120 |
| | issf mlp | 449 | 3128 | 3310 | 8040 | 332 | 2479 | 2633 | 5768 |
| | deepssf | 362 | 2918 | 3264 | 8380 | 264 | 2573 | 2965 | 6902 |
| | moveformer | 361 | 2720 | 3346 | 8096 | 292 | 2353 | 2376 | 7992 |
| Buitendijk et al. [41] ( Anser anser ) | don’t move | 163 | 748 | 427 | 773 | 152 | 871 | 510 | 869 |
| | crw | 159 | 626 | 391 | 678 | 147 | 701 | 449 | 732 |
| | issf linear | 152 | 604 | 374 | 649 | 143 | 679 | 444 | 698 |
| | issf mlp | 168 | 623 | 400 | 677 | 154 | 687 | 452 | 719 |
| | deepssf | 148 | 515 | 382 | 667 | 137 | 594 | 450 | 809 |
| | moveformer | 143 | 385 | 354 | 663 | 133 | 441 | 416 | 675 |
| Buitendijk et al. [41] ( Branta leucopsis ) | don’t move | – | – | – | – | 377 | 2981 | 2426 | 28188 |
| | crw | – | – | – | – | 344 | 2342 | 2032 | 29501 |
| | issf linear | – | – | – | – | 344 | 2280 | 2094 | 30219 |
| | issf mlp | – | – | – | – | 359 | 2261 | 2012 | 34154 |
| | deepssf | – | – | – | – | 327 | 2244 | 2328 | 28645 |
| | moveformer | – | – | – | – | 320 | 1794 | 2087 | 43477 |
| Byholm et al. [43] | don’t move | 5008 | 35676 | 40293 | 205251 | 3181 | 28272 | 26795 | 216145 |
| | crw | 4779 | 29832 | 42184 | 207371 | 3365 | 24647 | 31974 | 224411 |
| | issf linear | 4650 | 29799 | 41279 | 194589 | 3096 | 25041 | 27414 | 183623 |
| | issf mlp | 5647 | 28434 | 49286 | 220742 | 4674 | 25272 | 36811 | 198411 |
| | deepssf | 4573 | 36180 | 36643 | 157740 | 2996 | 32143 | 29063 | 201837 |
| | moveformer | 4060 | 23480 | 42025 | 245204 | 2843 | 20129 | 30754 | 198982 |
| Mirski et al. [220] | don’t move | 6462 | 40770 | 94905 | 513749 | 10364 | 35663 | 83577 | 429162 |
| | crw | 6150 | 37229 | 83172 | 445432 | 9665 | 32406 | 72183 | 368096 |
| | issf linear | 6099 | 35397 | 76265 | 432178 | 9600 | 31570 | 67520 | 367457 |
| | issf mlp | 7682 | 38112 | 75552 | 409089 | 10511 | 34312 | 65428 | 336234 |
| | deepssf | 6101 | 35243 | 79282 | 472710 | 9993 | 30422 | 71474 | 356192 |
| | moveformer | 3537 | 29220 | 62453 | 400605 | 7569 | 24800 | 52287 | 296514 |
| Kölzsch et al. [188] ( Branta leucopsis ; 2769c15e ) | don’t move | – | – | – | – | 2663 | 3505 | 7918 | 154158 |
| | crw | – | – | – | – | 2784 | 4157 | 10578 | 150882 |
| | issf linear | – | – | – | – | 2039 | 4459 | 9026 | 104694 |
| | issf mlp | – | – | – | – | 2502 | 5596 | 18843 | 142402 |
| | deepssf | – | – | – | – | 2297 | 4125 | 9582 | 94533 |
| | moveformer | – | – | – | – | 2480 | 3702 | 10912 | 143962 |
| Carter et al. [50] | don’t move | 631 | 1920 | 1980 | 2335 | 400 | 1194 | 1264 | 1319 |
| | crw | 518 | 1423 | 1521 | 1806 | 339 | 932 | 994 | 1045 |
| | issf linear | 514 | 1446 | 1536 | 1810 | 338 | 943 | 1001 | 1027 |
| | issf mlp | 534 | 1371 | 1523 | 1806 | 399 | 945 | 1020 | 1046 |
| | deepssf | 502 | 1406 | 1450 | 1818 | 348 | 995 | 1178 | 1045 |
| | moveformer | 501 | 1273 | 1367 | 1724 | 343 | 808 | 805 | 985 |
| Choden et al. [56] | don’t move | 1686 | 5752 | 1592 | – | – | – | – | – |
| | crw | 1530 | 4416 | 1549 | – | – | – | – | – |
| | issf linear | 1463 | 2358 | 1524 | – | – | – | – | – |
| | issf mlp | 1734 | 1342 | 2270 | – | – | – | – | – |
| | deepssf | 1460 | 511 | 1491 | – | – | – | – | – |
| | moveformer | 1446 | 3009 | 1534 | – | – | – | – | – |
| Beirne et al. [26] ( Cathartes melambrotus ) | don’t move | 1493 | 4340 | 8141 | 10870 | 1669 | 4088 | 8024 | 11345 |
| | crw | 1353 | 3766 | 6337 | 8307 | 1511 | 3563 | 6231 | 8518 |
| | issf linear | 1339 | 3749 | 6357 | 8001 | 1497 | 3552 | 6362 | 8683 |
| | issf mlp | 1476 | 3973 | 6169 | 7896 | 1611 | 3879 | 6407 | 8604 |
| | deepssf | 1244 | 3525 | 6218 | 7810 | 1404 | 3332 | 6356 | 8607 |
| | moveformer | 1251 | 3494 | 6105 | 8377 | 1369 | 3352 | 6146 | 10098 |
| Beirne et al. [26] ( Sarcoramphus papa ) | don’t move | 1459 | 6764 | 12986 | 41183 | 1320 | 6917 | 12662 | 37614 |
| | crw | 1457 | 6123 | 10665 | 29754 | 1338 | 6293 | 10454 | 27362 |
| | issf linear | 1448 | 6134 | 10610 | 27707 | 1330 | 6345 | 10393 | 24667 |
| | issf mlp | 1811 | 6726 | 10731 | 29163 | 1713 | 6859 | 10488 | 26418 |
| | deepssf | 1297 | 5760 | 10630 | 28512 | 1186 | 5847 | 10410 | 26013 |
| | moveformer | 1268 | 5827 | 11574 | 30638 | 1171 | 6026 | 11026 | 29280 |
| Chynoweth et al. [58] | don’t move | – | 1006 | 628 | 959 | – | 908 | 783 | 1228 |
| | crw | – | 781 | 507 | 758 | – | 695 | 622 | 968 |
| | issf linear | – | 739 | 495 | 729 | – | 687 | 617 | 958 |
| | issf mlp | – | 780 | 499 | 730 | – | 712 | 612 | 939 |
| | deepssf | – | 687 | 517 | 745 | – | 744 | 644 | 970 |
| | moveformer | – | 571 | 491 | 761 | – | 577 | 602 | 936 |
| Hooten et al. [156] | don’t move | – | 1474 | 2791 | 12136 | – | – | – | – |
| | crw | – | 1219 | 2313 | 9215 | – | – | – | – |
| | issf linear | – | 1239 | 2332 | 10187 | – | – | – | – |
| | issf mlp | – | 1218 | 2304 | 9115 | – | – | – | – |
| | deepssf | – | 1215 | 2327 | 8930 | – | – | – | – |
| | moveformer | – | 1259 | 2396 | 9323 | – | – | – | – |
| Getz et al. [121] | don’t move | 281 | 1948 | 2848 | 8471 | 229 | 1448 | 2138 | 5186 |
| | crw | 225 | 1422 | 2111 | 6195 | 188 | 1084 | 1588 | 3751 |
| | issf linear | 225 | 1423 | 2098 | 5833 | 188 | 1087 | 1583 | 3963 |
| | issf mlp | 229 | 1404 | 2093 | 5796 | 201 | 1082 | 1624 | 4714 |
| | deepssf | 216 | 1409 | 2093 | 5351 | 188 | 1134 | 1820 | 10758 |
| | moveformer | 201 | 1430 | 2247 | 6246 | 182 | 1082 | 1753 | 3757 |
| Dodge et al. [72] | don’t move | 5353 | 34587 | 62573 | 280107 | 6607 | 43497 | 65811 | 286256 |
| | crw | 4826 | 30316 | 56025 | 246481 | 5821 | 36262 | 57045 | 250505 |
| | issf linear | 4342 | 28181 | 57592 | 231380 | 5384 | 34584 | 61173 | 229734 |
| | issf mlp | 5260 | 29365 | 55301 | 227068 | 6005 | 34634 | 56091 | 224691 |
| | deepssf | 4100 | 27690 | 51053 | 212281 | 5304 | 34457 | 57276 | 216689 |
| | moveformer | 4532 | 27214 | 50692 | 237828 | 5758 | 33513 | 55062 | 249763 |
| Aikens et al. [6] | don’t move | – | 1318 | 1580 | 4205 | – | 1477 | 1735 | 3683 |
| | crw | – | 1020 | 1237 | 3416 | – | 1118 | 1321 | 2917 |
| | issf linear | – | 1022 | 1238 | 3388 | – | 1113 | 1329 | 2951 |
| | issf mlp | – | 1014 | 1226 | 3363 | – | 1115 | 1322 | 2943 |
| | deepssf | – | 1007 | 1221 | 3338 | – | 1105 | 1341 | 2836 |
| | moveformer | – | 922 | 1210 | 3538 | – | 1005 | 1277 | 2911 |
| Eby et al. [78] | don’t move | 3066 | 20725 | 9704 | – | 1627 | 8116 | 3739 | – |
| | crw | 2914 | 16668 | 8374 | – | 1697 | 6088 | 3381 | – |
| | issf linear | 2987 | 11879 | 8380 | – | 1797 | 4996 | 3413 | – |
| | issf mlp | 3178 | 11620 | 8489 | – | 2057 | 4095 | 4377 | – |
| | deepssf | 2705 | 16013 | 7516 | – | 1440 | 6018 | 3144 | – |
| | moveformer | 2963 | 12259 | 8081 | – | 1581 | 4475 | 3183 | – |
| Efrat et al. [81] | don’t move | 5959 | 30718 | 52850 | 248370 | 6853 | 36989 | 65163 | 259212 |
| | crw | 5510 | 28702 | 46733 | 215023 | 6287 | 34047 | 56827 | 224338 |
| | issf linear | 5389 | 28169 | 45107 | 198791 | 6314 | 34800 | 56663 | 214723 |
| | issf mlp | 5554 | 29808 | 45488 | 195210 | 6419 | 35923 | 56517 | 233247 |
| | deepssf | 4938 | 26666 | 44358 | 204936 | 5652 | 33400 | 56523 | 225518 |
| | moveformer | 4178 | 26550 | 39034 | 196523 | 4724 | 32044 | 50285 | 203906 |
| Costa et al. [65] | don’t move | 4841 | 31827 | 55339 | 307797 | 4599 | 22654 | 37745 | 168978 |
| | crw | 3039 | 20943 | 35263 | 205351 | 3915 | 16767 | 28432 | 135987 |
| | issf linear | 3029 | 20876 | 35151 | 199787 | 3910 | 16519 | 28135 | 135558 |
| | issf mlp | 4841 | 31693 | 54079 | 197181 | 4599 | 22542 | 36800 | 140227 |
| | deepssf | 2999 | 20214 | 32596 | 240515 | 3931 | 16179 | 29177 | 221675 |
| | moveformer | 2837 | 17389 | 27430 | 165246 | 3974 | 16053 | 26556 | 138921 |
| Aikens et al. [7] | don’t move | 808 | 5506 | 10795 | 67780 | 719 | 4931 | 11354 | 71754 |
| | crw | 787 | 4881 | 10506 | 65843 | 718 | 4582 | 11259 | 67626 |
| | issf linear | 819 | 5024 | 10645 | 69071 | 733 | 4792 | 11434 | 67676 |
| | issf mlp | 889 | 4930 | 11328 | 73088 | 826 | 4795 | 12494 | 70328 |
| | deepssf | 753 | 4774 | 10203 | 66530 | 678 | 4544 | 11578 | 68617 |
| | moveformer | 781 | 4981 | 10559 | 83443 | 697 | 4828 | 12313 | 70387 |
| Anderson et al. [11] ( Larus argentatus ; 4362d62f ) | don’t move | – | – | – | – | 2165 | 13498 | 13949 | 21607 |
| | crw | – | – | – | – | 2070 | 11443 | 12318 | 18874 |
| | issf linear | – | – | – | – | 2067 | 12105 | 13136 | 19266 |
| | issf mlp | – | – | – | – | 2383 | 11570 | 12665 | 18721 |
| | deepssf | – | – | – | – | 1937 | 12436 | 11989 | 17901 |
| | moveformer | – | – | – | – | 1942 | 9559 | 11708 | 17833 |
| Fischer et al. [100] | don’t move | 42.7 | 156 | 109 | 134 | 46.1 | 193 | 144 | 165 |
| | crw | 33.8 | 112 | 78.4 | 96 | 37.4 | 138 | 107 | 123 |
| | issf linear | 33.7 | 97.2 | 75.8 | 74.2 | 38.2 | 147 | 104 | 134 |
| | issf mlp | 33.5 | 78 | 76.4 | 36.5 | 37.4 | 142 | 105 | 166 |
| | deepssf | 32.7 | 106 | 74.6 | 29.3 | 36.9 | 108 | 104 | 256 |
| | moveformer | 32.9 | 66.7 | 68 | 97.3 | 36.5 | 97.4 | 101 | 144 |
| Fleishman et al. [102] | don’t move | 708 | 797 | 978 | 912 | 984 | 1269 | 1745 | 2935 |
| | crw | 585 | 653 | 825 | 754 | 856 | 1076 | 1517 | 2655 |
| | issf linear | 584 | 629 | 798 | 723 | 881 | 1088 | 1504 | 2536 |
| | issf mlp | 605 | 652 | 742 | 727 | 886 | 1133 | 1453 | 2684 |
| | deepssf | 541 | 655 | 699 | 628 | 1118 | 1078 | 1725 | 2892 |
| | moveformer | 563 | 651 | 752 | 735 | 885 | 1115 | 1458 | 2673 |
| Friedemann et al. [110] ( Buteo rufinus ) | don’t move | 1028 | 2025 | 2830 | 13611 | 664 | 1332 | 1794 | 15917 |
| | crw | 955 | 1757 | 2572 | 15212 | 728 | 1340 | 1892 | 17952 |
| | issf linear | 947 | 1933 | 2717 | 16778 | 986 | 1825 | 2203 | 28653 |
| | issf mlp | 992 | 1514 | 2544 | 18566 | 914 | 2680 | 2318 | 27992 |
| | deepssf | 943 | 1524 | 2995 | 25396 | 2307 | 3149 | 3591 | 88155 |
| | moveformer | 936 | 2172 | 2658 | 15843 | 659 | 1645 | 1711 | 19499 |
| Friedemann et al. [110] ( Circaetus gallicus ) | don’t move | 2661 | 4879 | 11011 | 55817 | 2488 | 4716 | 13515 | 70319 |
| | crw | 2472 | 4519 | 11116 | 65167 | 2405 | 4632 | 13696 | 79131 |
| | issf linear | 2270 | 3722 | 9585 | 53301 | 2160 | 4276 | 11124 | 66584 |
| | issf mlp | 2327 | 3482 | 9923 | 130847 | 4222 | 8442 | 14390 | 166910 |
| | deepssf | 2223 | 3417 | 9731 | 34528 | 5538 | 12806 | 29388 | 163309 |
| | moveformer | 2186 | 4333 | 8784 | 57907 | 3408 | 8916 | 10553 | 74879 |
| Garthe et al. [116] | don’t move | 3779 | 25219 | 24103 | 18892 | 3214 | 18151 | 18754 | 5819 |
| | crw | 3466 | 20319 | 19777 | 15689 | 3039 | 15036 | 15594 | 5227 |
| | issf linear | 3276 | 19554 | 18928 | 15809 | 2830 | 14741 | 15401 | 8230 |
| | issf mlp | 3644 | 17444 | 17842 | 15618 | 3226 | 13349 | 14328 | 10611 |
| | deepssf | 3089 | 19231 | 19076 | 14826 | 2660 | 14623 | 15570 | 5919 |
| | moveformer | 3324 | 16591 | 16532 | 16355 | 2832 | 12957 | 15410 | 4935 |
| Garthe et al. [114] | don’t move | 2279 | 10575 | 5399 | 4822 | 1710 | 4426 | 3668 | 4468 |
| | crw | 2102 | 8816 | 4685 | 4161 | 1633 | 3853 | 3259 | 3908 |
| | issf linear | 1970 | 8387 | 4359 | 3520 | 1558 | 4170 | 3150 | 2979 |
| | issf mlp | 2493 | 8508 | 5422 | 4169 | 2115 | 5255 | 4623 | 3775 |
| | deepssf | 1906 | 6379 | 4424 | 3465 | 1480 | 3112 | 2996 | 2959 |
| | moveformer | 2151 | 5169 | 4063 | 4192 | 1641 | 3006 | 2786 | 4295 |
| Geary et al. [119] | don’t move | 5112 | 18980 | 24054 | 25301 | 4042 | 19343 | 29067 | 35798 |
| | crw | 4574 | 15706 | 19901 | 20945 | 3773 | 16452 | 24698 | 30099 |
| | issf linear | 4336 | 14438 | 17731 | 18786 | 3491 | 14912 | 21420 | 26141 |
| | issf mlp | 5027 | 13782 | 16803 | 18506 | 4396 | 14899 | 20579 | 23426 |
| | deepssf | 4328 | 14484 | 17691 | 15609 | 3415 | 15010 | 21933 | 22956 |
| | moveformer | 4374 | 15215 | 18772 | 20458 | 3543 | 16228 | 22638 | 28152 |
| Glass et al. [122] | don’t move | 854 | 5205 | 7613 | 10142 | 716 | 6028 | 8949 | 11309 |
| | crw | 718 | 3860 | 5580 | 7309 | 626 | 4547 | 6563 | 7918 |
| | issf linear | 710 | 3870 | 5594 | 7478 | 623 | 4512 | 6446 | 7983 |
| | issf mlp | 831 | 4012 | 6597 | 7379 | 798 | 4714 | 7807 | 7942 |
| | deepssf | 712 | 3838 | 5568 | 7114 | 615 | 4512 | 6582 | 8042 |
| | moveformer | 690 | 3972 | 5652 | 6884 | 596 | 4915 | 6695 | 8662 |
| Sorensen et al. [317] | don’t move | 959 | 1332 | 1137 | 1129 | 1201 | 1731 | 1123 | 1765 |
| | crw | 798 | 1048 | 939 | 925 | 1031 | 1394 | 952 | 1438 |
| | issf linear | 733 | 945 | 851 | 820 | 962 | 1191 | 874 | 1339 |
| | issf mlp | 681 | 977 | 719 | 746 | 911 | 1194 | 817 | 1415 |
| | deepssf | 798 | 1082 | 944 | 879 | 1028 | 1429 | 1010 | 1772 |
| | moveformer | 736 | 1015 | 923 | 1171 | 921 | 1297 | 904 | 1682 |
| Kölzsch et al. [188] ( Branta leucopsis ; 644e46c6 ) | don’t move | – | – | – | – | 2939 | 2838 | 6778 | 120881 |
| | crw | – | – | – | – | 2900 | 2807 | 8142 | 132570 |
| | issf linear | – | – | – | – | 2920 | 2983 | 8471 | 104223 |
| | issf mlp | – | – | – | – | 2956 | 3112 | 17175 | 147094 |
| | deepssf | – | – | – | – | 2802 | 2671 | 6919 | 93783 |
| | moveformer | – | – | – | – | 2839 | 2525 | 7017 | 146374 |
| Chambers et al. [51] Guerra et al. [131] | don’t move | 6.33 | 11.3 | 13.9 | 25.6 | 7.99 | 17.5 | 23.4 | 40 |
| | crw | 4.59 | 8.81 | 11 | 20.2 | 5.85 | 13.6 | 18.4 | 31 |
| | issf linear | 4.62 | 8.78 | 11.1 | 21.7 | 5.84 | 14 | 18.5 | 31.8 |
| | issf mlp | 4.55 | 8.66 | 10.8 | 19.4 | 5.81 | 13.5 | 18.1 | 30.1 |
| | deepssf | 4.55 | 8.5 | 10.6 | 19.5 | 5.89 | 13.5 | 18 | 30.5 |
| | moveformer | 4.24 | 8.1 | 10.6 | 20.6 | 5.51 | 12.9 | 17.2 | 31.5 |
| Harel and Nathan [137] | don’t move | 6735 | 7690 | 11595 | 11900 | 5988 | 8344 | 15210 | 15390 |
| | crw | 5939 | 6765 | 9890 | 10188 | 5377 | 7166 | 12554 | 12650 |
| | issf linear | 5795 | 6551 | 9443 | 9571 | 5340 | 6443 | 11860 | 12114 |
| | issf mlp | 5976 | 6262 | 10187 | 10922 | 5654 | 6495 | 12458 | 12547 |
| | deepssf | 5733 | 5232 | 9465 | 10059 | 5076 | 6089 | 12028 | 12269 |
| | moveformer | 5368 | 11658 | 11329 | 9612 | 4921 | 12281 | 13286 | 12648 |
| Hays et al. [140] | don’t move | 136 | 376 | 201 | 299 | 118 | 204 | 168 | 204 |
| | crw | 109 | 273 | 160 | 236 | 91.8 | 170 | 134 | 171 |
| | issf linear | 107 | 265 | 155 | 224 | 90.4 | 181 | 129 | 168 |
| | issf mlp | 104 | 244 | 153 | 207 | 91.9 | 194 | 135 | 213 |
| | deepssf | 108 | 234 | 164 | 199 | 113 | 438 | 140 | 429 |
| | moveformer | 103 | 192 | 151 | 210 | 91.7 | 139 | 120 | 153 |
| Esteban et al. [88] | don’t move | – | – | – | – | 473 | 2878 | 3181 | 11626 |
| | crw | – | – | – | – | 404 | 2454 | 3643 | 18485 |
| | issf linear | – | – | – | – | 401 | 2517 | 3672 | 18628 |
| | issf mlp | – | – | – | – | 397 | 2459 | 4041 | 34229 |
| | deepssf | – | – | – | – | 399 | 2593 | 3084 | 12825 |
| | moveformer | – | – | – | – | 410 | 3676 | 3638 | 27827 |
| Eggeman et al. [85] | don’t move | – | 1125 | 1388 | 2868 | 145 | 1100 | 1399 | 3394 |
| | crw | – | 829 | 1040 | 2137 | 115 | 815 | 1062 | 2606 |
| | issf linear | – | 846 | 1056 | 1797 | 108 | 850 | 1108 | 2489 |
| | issf mlp | – | 800 | 983 | 1745 | 116 | 792 | 1014 | 2323 |
| | deepssf | – | 726 | 966 | 1629 | 109 | 743 | 1009 | 2439 |
| | moveformer | – | 724 | 982 | 1725 | 108 | 725 | 1016 | 2395 |
| Hebblewhite and Merrill [141] | don’t move | 677 | 5173 | 7887 | 14701 | 376 | 4861 | 8172 | 14525 |
| | crw | 600 | 4121 | 6142 | 11103 | 369 | 3904 | 6451 | 10979 |
| | issf linear | 599 | 4157 | 6163 | 10958 | 360 | 3935 | 6502 | 10767 |
| | issf mlp | 607 | 4136 | 6169 | 14319 | 410 | 3891 | 6444 | 14237 |
| | deepssf | 577 | 4162 | 6096 | 11480 | 374 | 3969 | 6535 | 11221 |
| | moveformer | 559 | 4097 | 6139 | 10565 | 319 | 3896 | 6363 | 10679 |
| Hernández-Pliego et al. [146] | don’t move | 1718 | 2721 | 1842 | 2551 | 1584 | 2717 | 1900 | 2351 |
| | crw | 1432 | 2161 | 1521 | 2011 | 1303 | 2123 | 1557 | 1849 |
| | issf linear | 1377 | 1892 | 1432 | 2082 | 1250 | 1944 | 1405 | 1907 |
| | issf mlp | 1362 | 1561 | 1476 | 2028 | 1257 | 1727 | 1419 | 1822 |
| | deepssf | 1369 | 1627 | 1431 | 1731 | 1231 | 1743 | 1346 | 1616 |
| | moveformer | 1426 | 1973 | 1562 | 1995 | 1304 | 2071 | 1584 | 1733 |
| Holland et al. [154] | don’t move | 130 | 1937 | 4181 | 3027 | 170 | 3243 | 5175 | 4741 |
| | crw | 122 | 1659 | 3592 | 2324 | 160 | 2812 | 4409 | 3719 |
| | issf linear | 124 | 1637 | 3438 | 2007 | 162 | 2999 | 4355 | 3809 |
| | issf mlp | 125 | 1562 | 3314 | 1812 | 160 | 2761 | 4256 | 4088 |
| | deepssf | 116 | 1501 | 3166 | 2168 | 155 | 2802 | 4304 | 3734 |
| | moveformer | 116 | 1547 | 3373 | 2113 | 153 | 2613 | 4119 | 3452 |
| Egan et al. [83] | don’t move | 91.5 | 355 | 329 | 338 | 79.8 | 354 | 326 | 341 |
| | crw | 71.4 | 253 | 246 | 255 | 63.1 | 255 | 239 | 256 |
| | issf linear | 70.9 | 237 | 240 | 244 | 63.4 | 250 | 236 | 253 |
| | issf mlp | 70.8 | 323 | 226 | 234 | 62.9 | 318 | 237 | 254 |
| | deepssf | 69.6 | 211 | 229 | 232 | 63.4 | 242 | 239 | 251 |
| | moveformer | 70.7 | 203 | 208 | 233 | 63.4 | 203 | 208 | 241 |
| Yanco et al. [361] ( Anthropoides virgo ; d52006ff ) | don’t move | – | – | 16198 | 98420 | – | – | – | – |
| | crw | – | – | 12750 | 85361 | – | – | – | – |
| | issf linear | – | – | 12803 | 81344 | – | – | – | – |
| | issf mlp | – | – | 12073 | 80550 | – | – | – | – |
| | deepssf | – | – | 12791 | 85215 | – | – | – | – |
| | moveformer | – | – | 11866 | 74131 | – | – | – | – |
| Yanco et al. [361] ( Grus grus ; e82ecc51 ) | don’t move | – | – | 11411 | 186905 | – | – | 10234 | 175636 |
| | crw | – | – | 9086 | 172691 | – | – | 8247 | 161920 |
| | issf linear | – | – | 8362 | 175155 | – | – | 7814 | 162830 |
| | issf mlp | – | – | 8256 | 173834 | – | – | 7554 | 157535 |
| | deepssf | – | – | 9257 | 142483 | – | – | 8388 | 133910 |
| | moveformer | – | – | 8092 | 146321 | – | – | 7548 | 158764 |
| Irvine et al. [164] | don’t move | 3251 | 18460 | 21104 | 21331 | 2993 | 17532 | 18663 | 24525 |
| | crw | 1791 | 13141 | 15788 | 15672 | 1660 | 13084 | 14376 | 18446 |
| | issf linear | 1793 | 12706 | 15168 | 14855 | 1669 | 12839 | 13881 | 17042 |
| | issf mlp | 1950 | 12706 | 15167 | 14814 | 1799 | 12941 | 14106 | 16898 |
| | deepssf | 1812 | 13130 | 15213 | 14915 | 1687 | 13544 | 16580 | 17041 |
| | moveformer | 1746 | 12913 | 17227 | 15475 | 1686 | 12846 | 16880 | 21205 |
| Irvine et al. [163] | don’t move | 2724 | 20015 | 27696 | 47859 | 2860 | 25814 | 42057 | – |
| | crw | 1310 | 14075 | 20517 | 37511 | 1100 | 12667 | 23248 | – |
| | issf linear | 1308 | 13986 | 20392 | 37041 | 1100 | 12755 | 23064 | – |
| | issf mlp | 2724 | 20015 | 23533 | 37481 | 2860 | 25814 | 34810 | – |
| | deepssf | 1311 | 13975 | 21121 | 39867 | 1092 | 12671 | 23032 | – |
| | moveformer | 1287 | 14190 | 21099 | 40779 | 1080 | 13357 | 21995 | – |
| Isbell et al. [166] | don’t move | 266 | 1370 | 1407 | 1950 | 188 | 977 | 1020 | 2094 |
| | crw | 231 | 1080 | 1199 | 1685 | 171 | 802 | 905 | 1652 |
| | issf linear | 195 | 1080 | 1140 | 1597 | 174 | 945 | 944 | 1642 |
| | issf mlp | 195 | 927 | 1214 | 1700 | 191 | 911 | 1160 | 1857 |
| | deepssf | 180 | 861 | 1088 | 1484 | 159 | 914 | 1344 | 2370 |
| | moveformer | 179 | 926 | 1018 | 1643 | 147 | 716 | 909 | 1584 |
| Jeglinski et al. [167] | don’t move | 7933 | 74597 | 123847 | 152248 | 5721 | 50160 | 86768 | 93622 |
| | crw | 7127 | 62580 | 101318 | 122207 | 5414 | 43883 | 74042 | 76827 |
| | issf linear | 6559 | 59435 | 95048 | 113674 | 4846 | 41648 | 72053 | 73864 |
| | issf mlp | 8522 | 65422 | 102894 | 111216 | 7831 | 54370 | 89146 | 91012 |
| | deepssf | 6219 | 62196 | 97990 | 114924 | 4458 | 42584 | 65663 | 64557 |
| | moveformer | 5668 | 60833 | 104078 | 110257 | 3955 | 45333 | 69722 | 71461 |
| Jennings et al. [171] | don’t move | 348 | 2374 | 1314 | 2076 | 399 | 3179 | 2592 | 9726 |
| | crw | 333 | 1879 | 1290 | 2882 | 383 | 2477 | 2316 | 8462 |
| | issf linear | 330 | 1774 | 1247 | 2458 | 394 | 2598 | 2326 | 9095 |
| | issf mlp | 365 | 1810 | 1353 | 3725 | 443 | 2486 | 2355 | 8932 |
| | deepssf | 283 | 1896 | 1147 | 2110 | 452 | 2703 | 2345 | 8820 |
| | moveformer | 324 | 1085 | 1245 | 2706 | 394 | 1927 | 2531 | 8517 |
| Kays et al. [176] ( Ateles geoffroyi ) | don’t move | 145 | 506 | 803 | 1044 | 153 | 570 | 919 | 1141 |
| | crw | 112 | 379 | 609 | 794 | 117 | 432 | 710 | 879 |
| | issf linear | 111 | 347 | 538 | 622 | 118 | 431 | 676 | 852 |
| | issf mlp | 109 | 326 | 657 | 632 | 115 | 427 | 793 | 752 |
| | deepssf | 108 | 318 | 511 | 596 | 115 | 466 | 672 | 832 |
| | moveformer | 108 | 329 | 536 | 708 | 116 | 423 | 650 | 840 |
| Kays et al. [176] ( Cebus capucinus ) | don’t move | 163 | 406 | 434 | 423 | 144 | 398 | 442 | 449 |
| | crw | 109 | 289 | 311 | 301 | 96.7 | 288 | 318 | 321 |
| | issf linear | 109 | 276 | 317 | 295 | 97.4 | 294 | 348 | 321 |
| | issf mlp | 154 | 261 | 414 | 419 | 136 | 310 | 423 | 445 |
| | deepssf | 109 | 259 | 304 | 296 | 96.3 | 327 | 304 | 318 |
| | moveformer | 105 | 285 | 263 | 289 | 93.8 | 257 | 256 | 308 |
| Kays et al. [176] ( Nasua narica ) | don’t move | 126 | 298 | 399 | 410 | 149 | 361 | 420 | 447 |
| | crw | 103 | 246 | 322 | 331 | 110 | 273 | 306 | 331 |
| | issf linear | 102 | 233 | 296 | 318 | 131 | 296 | 321 | 344 |
| | issf mlp | 99.3 | 220 | 289 | 335 | 108 | 277 | 324 | 366 |
| | deepssf | 99 | 232 | 280 | 324 | 111 | 262 | 450 | 339 |
| | moveformer | 97.5 | 248 | 269 | 321 | 105 | 272 | 264 | 313 |
| Kays et al. [176] ( Pecari tajacu ) | don’t move | 151 | 331 | 321 | 389 | – | – | – | – |
| | crw | 118 | 233 | 229 | 284 | – | – | – | – |
| | issf linear | 116 | 185 | 186 | 235 | – | – | – | – |
| | issf mlp | 110 | 183 | 181 | 208 | – | – | – | – |
| | deepssf | 113 | 191 | 190 | 281 | – | – | – | – |
| | moveformer | 111 | 195 | 199 | 250 | – | – | – | – |
| Kays et al. [176] ( Potos flavus ) | don’t move | 143 | 244 | 232 | 270 | 127 | 254 | 223 | 248 |
| | crw | 108 | 176 | 172 | 194 | 97.2 | 188 | 172 | 188 |
| | issf linear | 106 | 164 | 170 | 194 | 99.8 | 172 | 174 | 188 |
| | issf mlp | 102 | 155 | 161 | 188 | 93.4 | 163 | 164 | 180 |
| | deepssf | 104 | 161 | 167 | 183 | 93.1 | 168 | 169 | 183 |
| | moveformer | 101 | 165 | 156 | 194 | 89 | 163 | 155 | 189 |
| Stabach et al. [322] | don’t move | 242 | 1392 | 1401 | 4578 | 232 | 1132 | 1036 | 2212 |
| | crw | 200 | 1100 | 1196 | 4082 | 194 | 906 | 909 | 2172 |
| | issf linear | 198 | 1062 | 1173 | 3874 | 197 | 890 | 947 | 2570 |
| | issf mlp | 198 | 1055 | 1169 | 3816 | 198 | 895 | 939 | 2750 |
| | deepssf | 190 | 1062 | 1164 | 3893 | 189 | 883 | 962 | 5041 |
| | moveformer | 187 | 964 | 1150 | 4325 | 188 | 801 | 879 | 2243 |
| Serieys et al. [298] | don’t move | 108 | 321 | 406 | 766 | – | – | – | – |
| | crw | 89.8 | 249 | 319 | 594 | – | – | – | – |
| | issf linear | 87.6 | 234 | 305 | 531 | – | – | – | – |
| | issf mlp | 87 | 232 | 305 | 529 | – | – | – | – |
| | deepssf | 86.1 | 236 | 312 | 571 | – | – | – | – |
| | moveformer | 87 | 241 | 315 | 634 | – | – | – | – |
| Kidd-Weaver et al. [181] | don’t move | 444 | 2900 | 1369 | 3828 | 489 | 2059 | 1061 | 3081 |
| | crw | 415 | 2374 | 1272 | 4314 | 455 | 1692 | 1000 | 3838 |
| | issf linear | 414 | 2366 | 1265 | 4800 | 464 | 2271 | 1065 | 4589 |
| | issf mlp | 424 | 2218 | 1411 | 5659 | 464 | 1542 | 1499 | 5719 |
| | deepssf | 402 | 1971 | 1227 | 3677 | 460 | 1611 | 1209 | 9861 |
| | moveformer | 448 | 1617 | 1189 | 4379 | 462 | 1047 | 905 | 3571 |
| Kleyheeg et al. [184] | don’t move | 132 | 1252 | 644 | 2458 | 84.4 | 420 | 195 | 355 |
| | crw | 118 | 1024 | 558 | 2193 | 78 | 341 | 207 | 681 |
| | issf linear | 122 | 1006 | 566 | 2234 | 78.4 | 349 | 218 | 451 |
| | issf mlp | 121 | 855 | 549 | 2267 | 90 | 344 | 204 | 699 |
| | deepssf | 116 | 925 | 553 | 2906 | 75.7 | 400 | 184 | 330 |
| | moveformer | 126 | 690 | 539 | 1362 | 77.6 | 316 | 220 | 812 |
| Kölzsch et al. [187] Kölzsch et al. [186] | don’t move | – | – | – | – | 405 | 4513 | 13188 | 180050 |
| | crw | – | – | – | – | 417 | 4239 | 13395 | 168265 |
| | issf linear | – | – | – | – | 421 | 4091 | 13513 | 180228 |
| | issf mlp | – | – | – | – | 482 | 4469 | 17229 | 180101 |
| | deepssf | – | – | – | – | 382 | 4462 | 13103 | 163205 |
| | moveformer | – | – | – | – | 370 | 3712 | 13548 | 150099 |
| Kölzsch et al. [189] ( Anser brachyrhynchus ) | don’t move | 424 | 7415 | 8461 | 44711 | 355 | 7032 | 6827 | 28668 |
| | crw | 424 | 6208 | 7860 | 37976 | 361 | 5794 | 5913 | 24589 |
| | issf linear | 421 | 6190 | 7798 | 36730 | 371 | 5968 | 6070 | 26875 |
| | issf mlp | 469 | 6004 | 8038 | 36191 | 407 | 5727 | 6422 | 24322 |
| | deepssf | 375 | 5173 | 7790 | 39985 | 316 | 5589 | 6147 | 26142 |
| | moveformer | 376 | 4234 | 7779 | 48554 | 317 | 4562 | 5676 | 31497 |
| Kölzsch et al. [189] ( Branta leucopsis ) | don’t move | 427 | 3505 | 3007 | 7204 | 401 | 3802 | 2621 | 8439 |
| | crw | 386 | 2763 | 2456 | 5557 | 368 | 3066 | 2190 | 7074 |
| | issf linear | 391 | 2502 | 2353 | 5186 | 370 | 2991 | 2197 | 6671 |
| | issf mlp | 416 | 2468 | 2368 | 4713 | 395 | 2977 | 2085 | 5921 |
| | deepssf | 363 | 1890 | 2329 | 4256 | 327 | 2704 | 2019 | 5861 |
| | moveformer | 325 | 2057 | 2306 | 5900 | 320 | 2057 | 2092 | 7651 |
| LaPoint et al. [199] | don’t move | 218 | 931 | 1317 | 1487 | 218 | 726 | 1003 | 1120 |
| | crw | 196 | 725 | 969 | 1071 | 185 | 560 | 747 | 815 |
| | issf linear | 195 | 690 | 896 | 975 | 181 | 528 | 711 | 741 |
| | issf mlp | 206 | 744 | 1317 | 1002 | 191 | 602 | 1003 | 752 |
| | deepssf | 184 | 661 | 873 | 982 | 176 | 626 | 926 | 753 |
| | moveformer | 181 | 678 | 878 | 967 | 177 | 533 | 685 | 740 |
| Gatt et al. [117] | don’t move | 4171 | 37629 | 61817 | 145956 | 7987 | 58991 | 97182 | 139981 |
| | crw | 3545 | 29231 | 46839 | 111110 | 6112 | 44923 | 72523 | 103931 |
| | issf linear | 3473 | 29098 | 46829 | 106858 | 6098 | 44372 | 71895 | 120201 |
| | issf mlp | 3397 | 28630 | 45686 | 142649 | 6003 | 44224 | 71556 | 137129 |
| | deepssf | 3043 | 28709 | 47440 | 101629 | 5452 | 43569 | 71650 | 100570 |
| | moveformer | 3014 | 33125 | 53812 | 137562 | 5011 | 40375 | 77315 | 138842 |
| Lamb et al. [194] | don’t move | 3125 | 7787 | 11885 | 43521 | 3513 | 9134 | 22657 | 36404 |
| | crw | 2804 | 6602 | 10440 | 39229 | 3146 | 7283 | 19488 | 31136 |
| | issf linear | 2803 | 6627 | 10384 | 38183 | 3116 | 7430 | 19646 | 29878 |
| | issf mlp | 2915 | 6908 | 10871 | 41397 | 3305 | 7082 | 19677 | 30945 |
| | deepssf | 2754 | 6967 | 11349 | 59069 | 3186 | 7373 | 20300 | 44089 |
| | moveformer | 2727 | 6520 | 10849 | 42998 | 3133 | 7552 | 18993 | 28370 |
| Latham and Boutin [201] | don’t move | 597 | 4336 | 6731 | 9806 | 716 | 4009 | 5397 | 5962 |
| | crw | 548 | 3524 | 5405 | 7745 | 639 | 3219 | 4245 | 4577 |
| | issf linear | 537 | 3550 | 5497 | 7867 | 646 | 3234 | 4304 | 4659 |
| | issf mlp | 567 | 3491 | 5345 | 7553 | 649 | 3250 | 4292 | 4743 |
| | deepssf | 533 | 3520 | 5333 | 7411 | 628 | 3199 | 4270 | 5979 |
| | moveformer | 526 | 3522 | 5172 | 7184 | 604 | 3203 | 4007 | 4437 |
| Baker et al. [13] | don’t move | 1256 | 8291 | 10450 | 34526 | 1337 | 9567 | 13403 | 59423 |
| | crw | 893 | 6427 | 8646 | 28527 | 929 | 7288 | 10429 | 48277 |
| | issf linear | 878 | 6405 | 8643 | 26974 | 920 | 7298 | 10509 | 45015 |
| | issf mlp | 861 | 6322 | 8560 | 27553 | 897 | 7218 | 10579 | 49793 |
| | deepssf | 858 | 6501 | 8723 | 34711 | 954 | 8042 | 10937 | 54964 |
| | moveformer | 789 | 6006 | 9178 | 30460 | 819 | 7054 | 11031 | 54303 |
| Gutowsky et al. [134] | don’t move | 768 | 3766 | 2477 | 3148 | 800 | 4744 | 2510 | 2861 |
| | crw | 561 | 2913 | 2069 | 2524 | 564 | 3496 | 2070 | 2340 |
| | issf linear | 482 | 2955 | 2046 | 2498 | 479 | 3509 | 2034 | 2279 |
| | issf mlp | 562 | 2695 | 2129 | 2484 | 556 | 3219 | 2128 | 2334 |
| | deepssf | 510 | 2201 | 1894 | 2146 | 520 | 2122 | 1875 | 1909 |
| | moveformer | 358 | 1792 | 1787 | 2121 | 335 | 1823 | 1744 | 1987 |
| van Toor et al. [337] | don’t move | – | – | – | – | – | 483 | 447 | 5327 |
| | crw | – | – | – | – | – | 537 | 536 | 10458 |
| | issf linear | – | – | – | – | – | 525 | 515 | 10065 |
| | issf mlp | – | – | – | – | – | 584 | 823 | 21280 |
| | deepssf | – | – | – | – | – | 502 | 521 | 8568 |
| | moveformer | – | – | – | – | – | 416 | 505 | 11321 |
| Michelot and Blackwell [219] | don’t move | 2898 | 18299 | 28639 | 104206 | – | – | – | – |
| | crw | 1887 | 13797 | 22018 | 79735 | – | – | – | – |
| | issf linear | 1704 | 13113 | 21377 | 79287 | – | – | – | – |
| | issf mlp | 1570 | 12788 | 20881 | 76939 | – | – | – | – |
| | deepssf | 1828 | 12647 | 21132 | 90770 | – | – | – | – |
| | moveformer | 1726 | 13155 | 21654 | 87859 | – | – | – | – |
| McMahon et al. [211] | don’t move | 18.6 | 32.7 | 25 | 28.9 | 29.9 | 59.9 | 54.2 | 87.2 |
| | crw | 14.3 | 24.7 | 19.1 | 23.2 | 22.3 | 45 | 42.3 | 64.5 |
| | issf linear | 13.4 | 24.7 | 18.6 | 28.9 | 21.9 | 45 | 41.6 | 87.1 |
| | issf mlp | 13.3 | 24.6 | 18.3 | 18.3 | 21.8 | 44.5 | 41.7 | 74.2 |
| | deepssf | 14.3 | 24.5 | 19 | 23.3 | 22.4 | 44 | 41.1 | 65.2 |
| | moveformer | 13.5 | 22.9 | 19.3 | 22.9 | 22.5 | 50 | 41.1 | 66.3 |
| Medici et al. [213] | don’t move | 204 | 937 | 975 | 998 | 210 | 1056 | 1097 | 1059 |
| | crw | 173 | 693 | 749 | 764 | 177 | 773 | 842 | 806 |
| | issf linear | 170 | 677 | 736 | 752 | 174 | 765 | 831 | 795 |
| | issf mlp | 171 | 931 | 732 | 773 | 176 | 1049 | 822 | 813 |
| | deepssf | 156 | 619 | 718 | 737 | 163 | 749 | 843 | 814 |
| | moveformer | 153 | 575 | 636 | 693 | 158 | 635 | 681 | 696 |
| Mertes et al. [216] | don’t move | 157 | 381 | 289 | 356 | 117 | 339 | 199 | 219 |
| | crw | 129 | 278 | 222 | 271 | 101 | 256 | 162 | 178 |
| | issf linear | 126 | 267 | 216 | 264 | 99.5 | 239 | 155 | 169 |
| | issf mlp | 126 | 275 | 214 | 258 | 101 | 239 | 156 | 172 |
| | deepssf | 121 | 266 | 220 | 264 | 91.7 | 225 | 174 | 194 |
| | moveformer | 119 | 233 | 205 | 267 | 92.3 | 194 | 146 | 177 |
| Potts et al. [269] | don’t move | – | 905 | 993 | 1219 | – | 860 | 922 | 1245 |
| | crw | – | 695 | 790 | 935 | – | 661 | 738 | 964 |
| | issf linear | – | 642 | 731 | 859 | – | 610 | 686 | 894 |
| | issf mlp | – | 630 | 738 | 847 | – | 596 | 690 | 879 |
| | deepssf | – | 631 | 736 | 863 | – | 601 | 690 | 909 |
| | moveformer | – | 595 | 708 | 864 | – | 558 | 637 | 875 |
| Morato et al. [222] | don’t move | 127 | 940 | 1454 | 3022 | 79.9 | 617 | 1059 | 3118 |
| | crw | 120 | 766 | 1147 | 2247 | 81.8 | 538 | 867 | 2456 |
| | issf linear | 119 | 762 | 1145 | 2293 | 79.6 | 541 | 865 | 2511 |
| | issf mlp | 119 | 749 | 1118 | 3002 | 83.8 | 555 | 863 | 3103 |
| | deepssf | 117 | 766 | 1164 | 2143 | 75.4 | 526 | 855 | 2509 |
| | moveformer | 106 | 788 | 1178 | 2026 | 69.6 | 602 | 890 | 2364 |
| Morganti et al. [225] | don’t move | 55.9 | 144 | 187 | 270 | – | – | – | – |
| | crw | 42 | 111 | 147 | 205 | – | – | – | – |
| | issf linear | 41.6 | 108 | 147 | 204 | – | – | – | – |
| | issf mlp | 41.5 | 106 | 141 | 188 | – | – | – | – |
| | deepssf | 41.4 | 111 | 143 | 161 | – | – | – | – |
| | moveformer | 40.7 | 107 | 141 | 205 | – | – | – | – |
| Aikens et al. [8] | don’t move | – | 1292 | 1910 | 5446 | – | 1170 | 1613 | 4149 |
| | crw | – | 985 | 1474 | 4307 | – | 891 | 1242 | 3331 |
| | issf linear | – | 988 | 1497 | 4315 | – | 893 | 1256 | 3393 |
| | issf mlp | – | 977 | 1613 | 4195 | – | 881 | 1347 | 3364 |
| | deepssf | – | 963 | 1465 | 4201 | – | 882 | 1263 | 3617 |
| | moveformer | – | 963 | 1460 | 4438 | – | 848 | 1218 | 3681 |
| Kölzsch et al. [187] | don’t move | – | – | – | – | 125 | 21658 | 48963 | 417997 |
| | crw | – | – | – | – | 209 | 21224 | 48021 | 355670 |
| | issf linear | – | – | – | – | 170 | 21221 | 47697 | 318805 |
| | issf mlp | – | – | – | – | 325 | 23339 | 56157 | 331584 |
| | deepssf | – | – | – | – | 147 | 21709 | 46260 | 323761 |
| | moveformer | – | – | – | – | 196 | 20544 | 60735 | 339856 |
| Benitez et al. [28] | don’t move | 468 | 3482 | 5118 | 13056 | 419 | 3299 | 5061 | 12616 |
| | crw | 347 | 2580 | 3911 | 10375 | 313 | 2437 | 3846 | 9880 |
| | issf linear | 346 | 2592 | 3943 | 10258 | 309 | 2455 | 3882 | 9887 |
| | issf mlp | 342 | 2543 | 3859 | 9999 | 305 | 2363 | 3773 | 11009 |
| | deepssf | 337 | 2580 | 3889 | 9735 | 305 | 2439 | 3898 | 13372 |
| | moveformer | 301 | 2458 | 3915 | 11268 | 270 | 2333 | 3870 | 11173 |
| Naniwadekar et al. [236] ( Buceros bicornis ) | don’t move | 251 | 577 | 604 | 1450 | 245 | 353 | 326 | 380 |
| | crw | 199 | 433 | 487 | 1296 | 187 | 264 | 261 | 555 |
| | issf linear | 196 | 443 | 483 | 1250 | 188 | 298 | 338 | 683 |
| | issf mlp | 191 | 479 | 478 | 1208 | 190 | 289 | 451 | 622 |
| | deepssf | 194 | 424 | 461 | 1180 | 191 | 339 | 334 | 373 |
| | moveformer | 196 | 444 | 522 | 1355 | 214 | 443 | 232 | 493 |
| Naniwadekar et al. [236] ( Rhyticeros undulatus ) | don’t move | 1160 | 2357 | 1743 | 2022 | – | – | – | – |
| | crw | 934 | 1667 | 1383 | 1579 | – | – | – | – |
| | issf linear | 931 | 1698 | 1343 | 1437 | – | – | – | – |
| | issf mlp | 875 | 1366 | 1209 | 1457 | – | – | – | – |
| | deepssf | 935 | 1621 | 1244 | 1289 | – | – | – | – |
| | moveformer | 884 | 1346 | 1377 | 1713 | – | – | – | – |
| Newman et al. [241] | don’t move | 96 | 454 | 514 | 801 | 92.1 | 460 | 455 | 499 |
| | crw | 82.4 | 352 | 408 | 608 | 77.8 | 339 | 356 | 390 |
| | issf linear | 81.9 | 336 | 400 | 608 | 80.7 | 339 | 354 | 396 |
| | issf mlp | 82.1 | 333 | 399 | 608 | 77 | 331 | 355 | 390 |
| | deepssf | 81.6 | 341 | 397 | 616 | 76.7 | 333 | 354 | 405 |
| | moveformer | 81 | 342 | 409 | 629 | 77.4 | 292 | 303 | 394 |
| Padget et al. [249] | don’t move | 5262 | 29011 | 40293 | 135491 | 6374 | 33488 | 49407 | 161104 |
| | crw | 4176 | 23694 | 33348 | 102634 | 5105 | 27116 | 40478 | 117479 |
| | issf linear | 4183 | 23299 | 32110 | 97593 | 5104 | 26621 | 39491 | 114606 |
| | issf mlp | 4116 | 23057 | 32437 | 96379 | 5063 | 26272 | 39554 | 110477 |
| | deepssf | 4067 | 25772 | 32702 | 84768 | 4937 | 28950 | 39094 | 100360 |
| | moveformer | 3916 | 24327 | 33376 | 121848 | 4798 | 27113 | 40288 | 121353 |
| Mestre et al. [218] | don’t move | 480 | 2667 | 1469 | 2360 | 886 | 1939 | 1073 | 1480 |
| | crw | 448 | 2159 | 1233 | 1962 | 878 | 1712 | 940 | 1367 |
| | issf linear | 431 | 1971 | 1235 | 2120 | 893 | 2182 | 977 | 1251 |
| | issf mlp | 518 | 1876 | 1199 | 1932 | 983 | 2615 | 989 | 1331 |
| | deepssf | 433 | 2152 | 1173 | 1984 | 855 | 2441 | 1304 | 1396 |
| | moveformer | 435 | 1716 | 1221 | 1866 | 860 | 1654 | 946 | 1331 |
| Pezzo et al. [258] | don’t move | 4376 | 22543 | 29582 | – | 5308 | 38295 | 46250 | – |
| | crw | 3740 | 19973 | 27563 | – | 4526 | 30188 | 37519 | – |
| | issf linear | 3746 | 19376 | 29185 | – | 4519 | 29854 | 39911 | – |
| | issf mlp | 3870 | 20498 | 31098 | – | 4566 | 30838 | 42171 | – |
| | deepssf | 3669 | 19315 | 24201 | – | 4462 | 30197 | 37931 | – |
| | moveformer | 3172 | 26565 | 42848 | – | 4011 | 31262 | 55931 | – |
| Piironen et al. [259] | don’t move | 260 | 3139 | 4710 | 104642 | 245 | 1945 | 3585 | 83899 |
| | crw | 233 | 2810 | 4972 | 111662 | 217 | 1877 | 4090 | 96556 |
| | issf linear | 234 | 2762 | 5355 | 106671 | 217 | 2059 | 4485 | 90096 |
| | issf mlp | 238 | 2760 | 5743 | 149005 | 220 | 1943 | 5124 | 126453 |
| | deepssf | 231 | 2705 | 4759 | 146902 | 213 | 1748 | 4066 | 140524 |
| | moveformer | 224 | 2235 | 5285 | 152317 | 209 | 1912 | 5086 | 127755 |
| Pillco Huarcaya et al. [261] | don’t move | 92 | 951 | 1362 | 2568 | – | – | – | – |
| | crw | 80.6 | 750 | 1065 | 2166 | – | – | – | – |
| | issf linear | 81.6 | 743 | 1034 | 2091 | – | – | – | – |
| | issf mlp | 79.6 | 752 | 1037 | 1951 | – | – | – | – |
| | deepssf | 78.4 | 758 | 1072 | 1457 | – | – | – | – |
| | moveformer | 81.7 | 773 | 1113 | 2450 | – | – | – | – |
| Pokrovsky et al. [264] | don’t move | 450 | 7585 | 17409 | 125350 | 427 | 6721 | 14448 | 78103 |
| | crw | 459 | 7951 | 17749 | 117720 | 428 | 7348 | 15564 | 80299 |
| | issf linear | 470 | 7667 | 16459 | 108337 | 438 | 6812 | 14377 | 78585 |
| | issf mlp | 528 | 8771 | 20690 | 135682 | 492 | 7808 | 18540 | 100959 |
| | deepssf | 415 | 7092 | 15990 | 91810 | 375 | 6222 | 13403 | 82680 |
| | moveformer | 475 | 8142 | 15968 | 98510 | 449 | 6553 | 15183 | 117513 |
| Porteus et al. [267] | don’t move | 149 | 354 | 314 | 325 | 152 | 414 | 283 | 347 |
| | crw | 129 | 269 | 247 | 252 | 129 | 313 | 219 | 268 |
| | issf linear | 127 | 267 | 240 | 245 | 126 | 317 | 218 | 268 |
| | issf mlp | 129 | 267 | 242 | 247 | 127 | 308 | 218 | 262 |
| | deepssf | 116 | 266 | 245 | 246 | 112 | 344 | 241 | 281 |
| | moveformer | 119 | 222 | 217 | 230 | 121 | 217 | 200 | 246 |
| Power et al. [273] | don’t move | – | – | 1474 | 2397 | – | – | 2286 | 5216 |
| | crw | – | – | 1213 | 1886 | – | – | 1845 | 4026 |
| | issf linear | – | – | 1139 | 1590 | – | – | 1943 | 3790 |
| | issf mlp | – | – | 1147 | 1481 | – | – | 1817 | 3826 |
| | deepssf | – | – | 1204 | 1516 | – | – | 1842 | 3838 |
| | moveformer | – | – | 1179 | 1617 | – | – | 1912 | 4448 |
| Power et al. [272] | don’t move | – | 721 | 1024 | 2156 | – | – | – | – |
| | crw | – | 651 | 959 | 2442 | – | – | – | – |
| | issf linear | – | 622 | 944 | 1875 | – | – | – | – |
| | issf mlp | – | 659 | 931 | 2387 | – | – | – | – |
| | deepssf | – | 619 | 861 | 1870 | – | – | – | – |
| | moveformer | – | 620 | 973 | 2943 | – | – | – | – |
| Prugh et al. [275] ( Canis latrans ) | don’t move | – | 1599 | 1866 | 2020 | – | 1529 | 1751 | 2012 |
| | crw | – | 1203 | 1417 | 1519 | – | 1152 | 1325 | 1514 |
| | issf linear | – | 1203 | 1371 | 1460 | – | 1188 | 1324 | 1504 |
| | issf mlp | – | 1186 | 1696 | 1447 | – | 1166 | 1557 | 1505 |
| | deepssf | – | 1174 | 1342 | 1432 | – | 1170 | 1341 | 1567 |
| | moveformer | – | 1069 | 1211 | 1340 | – | 1062 | 1187 | 1398 |
| Prugh et al. [275] ( Lynx rufus ) | don’t move | – | 1544 | 2346 | 3554 | – | 1794 | 2773 | 3552 |
| | crw | – | 1180 | 1787 | 2657 | – | 1376 | 2137 | 2667 |
| | issf linear | – | 1164 | 1747 | 2591 | – | 1451 | 2236 | 2710 |
| | issf mlp | – | 1190 | 2211 | 3158 | – | 1458 | 2672 | 3273 |
| | deepssf | – | 1140 | 1668 | 2522 | – | 1337 | 2098 | 2813 |
| | moveformer | – | 1134 | 1685 | 2455 | – | 1319 | 1959 | 2475 |
| Anderson et al. [11] ( Larus argentatus ; 4f193d93 ) | don’t move | 1496 | 13181 | 16022 | 40419 | 3381 | 15738 | 24221 | 89569 |
| | crw | 1506 | 11651 | 15103 | 38866 | 3135 | 14089 | 22226 | 82579 |
| | issf linear | 1461 | 10776 | 13983 | 41822 | 2980 | 13138 | 20769 | 84920 |
| | issf mlp | 1555 | 11454 | 15891 | 45585 | 2972 | 13581 | 21320 | 77892 |
| | deepssf | 1297 | 10615 | 13799 | 35720 | 2813 | 12655 | 20959 | 74779 |
| | moveformer | 1286 | 9985 | 13915 | 38517 | 2772 | 12878 | 21313 | 82189 |
| Ronconi and Shlepr [282] | don’t move | 3476 | 14286 | 10302 | 13435 | 3147 | 14146 | 10426 | 11578 |
| | crw | 3313 | 11564 | 9030 | 11541 | 3033 | 11631 | 9016 | 9821 |
| | issf linear | 3062 | 10180 | 8899 | 11339 | 2878 | 9821 | 8613 | 9580 |
| | issf mlp | 3570 | 9685 | 9454 | 11052 | 3530 | 9710 | 9085 | 9805 |
| | deepssf | 2982 | 7219 | 8204 | 12024 | 2707 | 6845 | 8070 | 10022 |
| | moveformer | 2680 | 7368 | 7769 | 10896 | 2787 | 7421 | 7461 | 9103 |
| Boardman et al. [33] | don’t move | 1237 | 3678 | 1014 | 1942 | 975 | 3030 | 1076 | 1792 |
| | crw | 1100 | 2973 | 932 | 1682 | 908 | 2471 | 996 | 1603 |
| | issf linear | 1069 | 1699 | 849 | 1567 | 927 | 2065 | 893 | 1385 |
| | issf mlp | 1140 | 836 | 1025 | 1588 | 1145 | 1052 | 1144 | 1482 |
| | deepssf | 974 | 1030 | 876 | 1678 | 756 | 1263 | 945 | 1572 |
| | moveformer | 961 | 1624 | 837 | 1680 | 868 | 2169 | 928 | 1701 |
| Hennig et al. [144] ( Equus ferus ) | don’t move | – | 1618 | 1685 | 2389 | – | 1540 | 1698 | 2452 |
| | crw | – | 1201 | 1261 | 1795 | – | 1149 | 1281 | 1888 |
| | issf linear | – | 1182 | 1257 | 1787 | – | 1159 | 1291 | 1906 |
| | issf mlp | – | 1176 | 1248 | 1776 | – | 1150 | 1282 | 1893 |
| | deepssf | – | 1168 | 1251 | 1726 | – | 1156 | 1295 | 2021 |
| | moveformer | – | 1012 | 1165 | 1671 | – | 1011 | 1176 | 1808 |
| Schloesing et al. [289] | don’t move | 1002 | 1950 | 1105 | 2784 | 1542 | 2763 | 1660 | 2518 |
| | crw | 930 | 1736 | 1031 | 2395 | 1402 | 2240 | 1445 | 2120 |
| | issf linear | 941 | 1757 | 1019 | 2784 | 1387 | 2311 | 1445 | 2518 |
| | issf mlp | 1011 | 1551 | 1131 | 2768 | 1416 | 2422 | 1575 | 2504 |
| | deepssf | 882 | 1690 | 971 | 2330 | 1428 | 2747 | 1538 | 2062 |
| | moveformer | 935 | 1620 | 953 | 2572 | 1436 | 2293 | 1327 | 2374 |
| Schweitzer et al. [292] | don’t move | 296 | 5325 | 9166 | 20655 | – | – | – | – |
| | crw | 327 | 5068 | 8615 | 18521 | – | – | – | – |
| | issf linear | 323 | 5083 | 8657 | 17890 | – | – | – | – |
| | issf mlp | 416 | 5283 | 9069 | 18600 | – | – | – | – |
| | deepssf | 295 | 6259 | 9911 | 18577 | – | – | – | – |
| | moveformer | 329 | 5151 | 7774 | 21592 | – | – | – | – |
| Schwemmer et al. [294] | don’t move | 514 | 10626 | 20471 | 196612 | 510 | 9545 | 17654 | 217026 |
| | crw | 524 | 12667 | 24973 | 201233 | 516 | 11837 | 22824 | 221971 |
| | issf linear | 552 | 13345 | 23575 | 179645 | 561 | 12709 | 22364 | 212204 |
| | issf mlp | 577 | 24789 | 51157 | 306610 | 591 | 23672 | 50636 | 359234 |
| | deepssf | 481 | 12145 | 24804 | 279114 | 533 | 13532 | 37551 | 176767 |
| | moveformer | 539 | 23740 | 31287 | 234637 | 577 | 13933 | 24884 | 157809 |
| Serieys et al. [297] | don’t move | 264 | 876 | 993 | 1196 | 371 | 1570 | 1932 | 1750 |
| | crw | 211 | 663 | 758 | 863 | 297 | 1168 | 1405 | 1244 |
| | issf linear | 209 | 650 | 767 | 840 | 291 | 1184 | 1494 | 1349 |
| | issf mlp | 208 | 719 | 993 | 1186 | 287 | 1336 | 1932 | 1739 |
| | deepssf | 209 | 654 | 756 | 857 | 284 | 1120 | 1328 | 1232 |
| | moveformer | 205 | 628 | 712 | 768 | 281 | 1103 | 1272 | 1208 |
| Serieys et al. [300] ( Lynx rufus ) | don’t move | 180 | 864 | 1078 | 1014 | 211 | 960 | 1121 | 1131 |
| | crw | 147 | 645 | 797 | 746 | 171 | 722 | 847 | 841 |
| | issf linear | 145 | 631 | 787 | 732 | 170 | 750 | 945 | 852 |
| | issf mlp | 146 | 638 | 773 | 738 | 166 | 713 | 853 | 832 |
| | deepssf | 141 | 689 | 817 | 775 | 169 | 874 | 1032 | 901 |
| | moveformer | 138 | 576 | 661 | 664 | 158 | 635 | 685 | 756 |
| Serieys et al. [300] ( Urocyon cinereoargenteus ) | don’t move | 172 | 499 | 526 | 420 | – | – | – | – |
| | crw | 139 | 360 | 380 | 301 | – | – | – | – |
| | issf linear | 132 | 306 | 304 | 292 | – | – | – | – |
| | issf mlp | 132 | 276 | 291 | 419 | – | – | – | – |
| | deepssf | 122 | 284 | 294 | 251 | – | – | – | – |
| | moveformer | 128 | 315 | 324 | 301 | – | – | – | – |
| Serieys et al. [295] | don’t move | 157 | 1101 | 1789 | 4090 | 161 | 639 | 721 | 1020 |
| | crw | 138 | 927 | 1476 | 3172 | 140 | 555 | 720 | 1321 |
| | issf linear | 136 | 907 | 1404 | 2856 | 134 | 561 | 753 | 1831 |
| | issf mlp | 133 | 917 | 1455 | 2879 | 134 | 582 | 835 | 1972 |
| | deepssf | 136 | 953 | 1462 | 3054 | 135 | 586 | 726 | 1528 |
| | moveformer | 129 | 886 | 1425 | 2826 | 130 | 591 | 607 | 999 |
| Setyawan et al. [302] | don’t move | 771 | 2902 | 3212 | 7373 | 1978 | 10325 | 11631 | 15687 |
| | crw | 625 | 2571 | 2873 | 6451 | 1458 | 8100 | 9094 | 11366 |
| | issf linear | 571 | 2310 | 2634 | 5752 | 1329 | 8014 | 9108 | 12840 |
| | issf mlp | 561 | 2271 | 2655 | 5615 | 1331 | 8115 | 9055 | 15216 |
| | deepssf | 645 | 2311 | 2567 | 5702 | 1435 | 9235 | 9660 | 15202 |
| | moveformer | 590 | 2263 | 2695 | 5907 | 1566 | 7974 | 9221 | 11503 |
| Yanco et al. [361] ( Grus nigricollis ) | don’t move | 660 | 3728 | 4160 | 10720 | 339 | 2183 | 2000 | 5597 |
| | crw | 582 | 3070 | 3662 | 10004 | 314 | 1783 | 1721 | 6135 |
| | issf linear | 569 | 2927 | 3545 | 9520 | 320 | 1802 | 1716 | 5985 |
| | issf mlp | 574 | 2849 | 3530 | 13272 | 318 | 2253 | 2014 | 9266 |
| | deepssf | 555 | 2746 | 3394 | 7816 | 285 | 2737 | 3287 | 16170 |
| | moveformer | 573 | 2769 | 3411 | 14107 | 326 | 1978 | 1811 | 7109 |
| Thaker et al. [326] | don’t move | 419 | 2924 | 3861 | 9946 | 319 | 2281 | 3185 | 8799 |
| | crw | 298 | 2090 | 2817 | 7373 | 230 | 1661 | 2351 | 6644 |
| | issf linear | 294 | 2084 | 2809 | 7142 | 229 | 1656 | 2354 | 6934 |
| | issf mlp | 294 | 2097 | 2808 | 6776 | 231 | 1660 | 2354 | 6886 |
| | deepssf | 277 | 2012 | 2778 | 6721 | 228 | 1667 | 2371 | 8356 |
| | moveformer | 268 | 2055 | 2975 | 8430 | 215 | 1665 | 2566 | 7485 |
| Spiegel et al. [318] ( Gyps africanus ) | don’t move | 5944 | 23875 | 39390 | 74083 | 8158 | 28338 | 39893 | 45743 |
| | crw | 5581 | 20812 | 31414 | 57064 | 7276 | 23555 | 30726 | 34846 |
| | issf linear | 5495 | 20655 | 30763 | 55020 | 7159 | 22935 | 29236 | 32358 |
| | issf mlp | 6528 | 21657 | 30805 | 52314 | 7738 | 23220 | 28017 | 30671 |
| | deepssf | 5305 | 19448 | 31601 | 58567 | 6884 | 21318 | 28914 | 37740 |
| | moveformer | 5018 | 19711 | 32400 | 63549 | 6381 | 22163 | 28378 | 36685 |
| Spiegel et al. [318] ( Torgos tracheliotus ) | don’t move | 7382 | 19596 | 28669 | 37143 | 4522 | 15600 | 23294 | 28064 |
| | crw | 6505 | 16756 | 22967 | 30665 | 4337 | 13487 | 18440 | 22256 |
| | issf linear | 6406 | 16294 | 21991 | 27772 | 4570 | 13815 | 18807 | 23487 |
| | issf mlp | 6955 | 16592 | 20980 | 25097 | 5683 | 16958 | 22023 | 26421 |
| | deepssf | 6007 | 15844 | 21578 | 27596 | 4038 | 24269 | 30279 | 35623 |
| | moveformer | 5809 | 16171 | 22970 | 30213 | 3915 | 12393 | 18743 | 20181 |
| Spiegel et al. [319] | don’t move | 7765 | 24048 | 37006 | 57605 | 6965 | 21582 | 36137 | 55551 |
| | crw | 6958 | 20486 | 29412 | 44750 | 6312 | 18631 | 29146 | 43773 |
| | issf linear | 6714 | 19062 | 27331 | 39248 | 6280 | 18973 | 30803 | 43798 |
| | issf mlp | 7548 | 19114 | 26032 | 37478 | 7169 | 19764 | 31633 | 45615 |
| | deepssf | 6823 | 19238 | 28817 | 39075 | 6233 | 17943 | 28478 | 48622 |
| | moveformer | 6174 | 19381 | 29366 | 46919 | 5973 | 17814 | 29438 | 47774 |
| Todd et al. [328] | don’t move | 21.4 | 63.9 | 40.4 | 38.3 | 28.5 | 164 | 124 | 30.7 |
| | crw | 17 | 46.1 | 31.7 | 35 | 23.2 | 130 | 96.9 | 26.7 |
| | issf linear | 17.4 | 42.7 | 26.6 | 33.5 | 24.9 | 182 | 122 | 27.2 |
| | issf mlp | 16.6 | 38.5 | 31.8 | 43.1 | 23.3 | 229 | 96.7 | 287 |
| | deepssf | 16.9 | 47.2 | 32.8 | 15.2 | 22.9 | 134 | 95.8 | 215 |
| | moveformer | 17.8 | 38.5 | 37.5 | 39.5 | 24.1 | 137 | 104 | 43.3 |
| Toivonen et al. [331] | don’t move | 16.1 | 650 | 663 | 852 | – | 1071 | 1275 | 2368 |
| | crw | 51.1 | 478 | 515 | 658 | – | 830 | 1019 | 1968 |
| | issf linear | 51.1 | 474 | 520 | 674 | – | 819 | 1034 | 1912 |
| | issf mlp | 51.1 | 473 | 513 | 641 | – | 813 | 985 | 1900 |
| | deepssf | 20.2 | 470 | 518 | 670 | – | 832 | 1002 | 1920 |
| | moveformer | 51.1 | 440 | 466 | 662 | – | 820 | 1008 | 1834 |
| Patterson et al. [251] | don’t move | – | 3964 | 6363 | 14732 | – | 835 | 827 | – |
| | crw | – | 3197 | 4972 | 10918 | – | 946 | 1190 | – |
| | issf linear | – | 3167 | 4874 | 10722 | – | 938 | 1158 | – |
| | issf mlp | – | 3126 | 4711 | 14732 | – | 1174 | 1359 | – |
| | deepssf | – | 3176 | 4936 | 11263 | – | 842 | 1148 | – |
| | moveformer | – | 3262 | 5479 | 9946 | – | 972 | 1779 | – |
| Wagner et al. [344] | don’t move | 125 | 170 | 190 | – | – | – | – | – |
| | crw | 96.6 | 119 | 152 | – | – | – | – | – |
| | issf linear | 95.2 | 78.2 | 144 | – | – | – | – | – |
| | issf mlp | 92 | 84.6 | 141 | – | – | – | – | – |
| | deepssf | 98.6 | 82.7 | 153 | – | – | – | – | – |
| | moveformer | 88.2 | 106 | 143 | – | – | – | – | – |
| Wall et al. [347] | don’t move | 288 | 2201 | 2208 | 6412 | – | – | – | – |
| | crw | 206 | 1673 | 1619 | 4277 | – | – | – | – |
| | issf linear | 218 | 1566 | 1587 | 4024 | – | – | – | – |
| | issf mlp | 201 | 1547 | 1592 | 4269 | – | – | – | – |
| | deepssf | 197 | 1607 | 1647 | 4188 | – | – | – | – |
| | moveformer | 175 | 1542 | 1906 | 7481 | – | – | – | – |
| Warret Rodrigues and Roth [349] ( Vulpes lagopus ) | don’t move | 975 | 2245 | 2189 | 2273 | 982 | 2378 | 2776 | 2608 |
| | crw | 796 | 1690 | 1643 | 1633 | 774 | 1741 | 2029 | 1871 |
| | issf linear | 784 | 1598 | 1559 | 1494 | 770 | 1789 | 2033 | 1810 |
| | issf mlp | 818 | 2028 | 1662 | 2273 | 811 | 2205 | 2197 | 2608 |
| | deepssf | 750 | 1540 | 1523 | 1456 | 763 | 1635 | 1978 | 1899 |
| | moveformer | 733 | 1378 | 1446 | 1571 | 794 | 1605 | 1768 | 1787 |
| Warret Rodrigues and Roth [349] ( Vulpes vulpes ) | don’t move | 676 | 2540 | 3729 | 4377 | 830 | 2437 | 2538 | 2528 |
| | crw | 593 | 2052 | 2921 | 3326 | 711 | 1815 | 1868 | 1869 |
| | issf linear | 588 | 2159 | 2994 | 3492 | 689 | 1721 | 1704 | 1705 |
| | issf mlp | 619 | 2093 | 3062 | 3406 | 696 | 1634 | 1685 | 1643 |
| | deepssf | 590 | 2006 | 2786 | 3048 | 680 | 1664 | 1893 | 1637 |
| | moveformer | 566 | 1877 | 2546 | 3065 | 645 | 1517 | 1617 | 1784 |
| Warwick-Evans et al. [351] | don’t move | 7271 | 52558 | 90473 | 73525 | 9733 | 64352 | 90686 | 122624 |
| | crw | 6499 | 43669 | 71126 | 60020 | 8441 | 52375 | 71783 | 98686 |
| | issf linear | 5907 | 41072 | 59664 | 71314 | 7857 | 49231 | 62384 | 97933 |
| | issf mlp | 7002 | 39171 | 45982 | 73525 | 8458 | 52348 | 63781 | 122623 |
| | deepssf | 5582 | 41393 | 65891 | 59772 | 7614 | 49717 | 65980 | 99022 |
| | moveformer | 4955 | 34198 | 42965 | 64683 | 7035 | 53870 | 70076 | 104950 |
| Wicks et al. [355] | don’t move | – | 535 | 835 | 2422 | – | – | – | – |
| | crw | – | 443 | 695 | 1951 | – | – | – | – |
| | issf linear | – | 444 | 686 | 1764 | – | – | – | – |
| | issf mlp | – | 442 | 698 | 1707 | – | – | – | – |
| | deepssf | – | 425 | 662 | 1949 | – | – | – | – |
| | moveformer | – | 434 | 780 | 1923 | – | – | – | – |
| EURODEER: Alta Val di Non ( Cervus elaphus ) | don’t move | 98.7 | 584 | 462 | 684 | – | – | – | – |
| | crw | 81.4 | 433 | 362 | 535 | – | – | – | – |
| | issf linear | 80.9 | 424 | 355 | 520 | – | – | – | – |
| | issf mlp | 79.7 | 392 | 352 | 514 | – | – | – | – |
| | deepssf | 79.1 | 377 | 352 | 508 | – | – | – | – |
| | moveformer | 74.8 | 288 | 329 | 513 | – | – | – | – |
| EURODEER: Bondone ( Capreolus capreolus ) | don’t move | 52.3 | 250 | 212 | 367 | – | – | – | – |
| | crw | 42.4 | 181 | 158 | 303 | – | – | – | – |
| | issf linear | 43.4 | 179 | 159 | 315 | – | – | – | – |
| | issf mlp | 42.2 | 175 | 158 | 301 | – | – | – | – |
| | deepssf | 43.4 | 171 | 161 | 308 | – | – | – | – |
| | moveformer | 41.5 | 142 | 148 | 291 | – | – | – | – |
| EURODEER: Val Rendena ( Capreolus capreolus ) | don’t move | – | 239 | 256 | 357 | – | – | – | – |
| | crw | – | 182 | 200 | 277 | – | – | – | – |
| | issf linear | – | 187 | 198 | 267 | – | – | – | – |
| | issf mlp | – | 178 | 195 | 266 | – | – | – | – |
| | deepssf | – | 181 | 197 | 270 | – | – | – | – |
| | moveformer | – | 158 | 187 | 270 | – | – | – | – |
| d’Entremont et al. [76] | don’t move | 6776 | 41347 | 54513 | 61573 | 7349 | 51197 | 64690 | 54927 |
| | crw | 5784 | 31337 | 40833 | 46754 | 6126 | 39427 | 49138 | 40988 |
| | issf linear | 5841 | 29193 | 36462 | 45079 | 6207 | 38599 | 45114 | 41468 |
| | issf mlp | 5742 | 27334 | 33526 | 52714 | 6087 | 36630 | 42956 | 46648 |
| | deepssf | 5437 | 27802 | 32051 | 46754 | 5760 | 35824 | 42235 | 41864 |
| | moveformer | 5632 | 30090 | 38185 | 47647 | 5847 | 38612 | 46287 | 39377 |
| Ágústsdóttir and Þórisson [3] | don’t move | 93.1 | 1707 | 2787 | 8333 | 162 | 1553 | 2474 | 7035 |
| | crw | 78.7 | 1342 | 2188 | 6441 | 140 | 1205 | 1925 | 5654 |
| | issf linear | 79.8 | 1366 | 2263 | 6841 | 143 | 1231 | 2001 | 5799 |
| | issf mlp | 78.9 | 1337 | 2179 | 6455 | 138 | 1196 | 1875 | 5622 |
| | deepssf | 78.2 | 1343 | 2153 | 6495 | 138 | 1212 | 1875 | 5710 |
| | moveformer | 82.7 | 1287 | 2146 | 7202 | 138 | 1196 | 1909 | 5903 |
| Škrábal et al. [314] | don’t move | 8772 | 46423 | 97432 | 311740 | 8522 | 53622 | 101891 | 502389 |
| | crw | 7337 | 38241 | 74771 | 232074 | 6961 | 43427 | 73605 | 366348 |
| | issf linear | 6886 | 35309 | 63346 | 137801 | 6672 | 42596 | 64294 | 184205 |
| | issf mlp | 6961 | 37504 | 66286 | 134687 | 6392 | 41563 | 64997 | 135069 |
| | deepssf | 6384 | 29905 | 62736 | 131940 | 6418 | 36298 | 70729 | 203753 |
| | moveformer | 4658 | 29057 | 61781 | 183790 | 5328 | 31420 | 59382 | 251480 |
| van Toor et al. [336] | don’t move | – | – | – | – | 78.2 | 929 | 748 | 1576 |
| | crw | – | – | – | – | 78.6 | 862 | 825 | 1644 |
| | issf linear | – | – | – | – | 77.2 | 765 | 696 | 1605 |
| | issf mlp | – | – | – | – | 84.7 | 894 | 1027 | 1667 |
| | deepssf | – | – | – | – | 77 | 897 | 875 | 1795 |
| | moveformer | – | – | – | – | 77.9 | 579 | 835 | 2256 |
| van Toor et al. [339] | don’t move | – | – | – | – | 111 | 688 | 3297 | 49638 |
| | crw | – | – | – | – | 118 | 723 | 3859 | 59314 |
| | issf linear | – | – | – | – | 108 | 636 | 3711 | 66730 |
| | issf mlp | – | – | – | – | 177 | 717 | 5105 | 71088 |
| | deepssf | – | – | – | – | 171 | 678 | 3424 | 220520 |
| | moveformer | – | – | – | – | 131 | 665 | 4032 | 82869 |
| Kölzsch et al. [188] ( Branta leucopsis ; 181634a2 ) | don’t move | 9499 | 2030 | 6081 | 106578 | 10065 | 1327 | 3777 | 85952 |
| | crw | 8489 | 1724 | 6220 | 110392 | 9140 | 1193 | 4234 | 94397 |
| | issf linear | 6823 | 1685 | 6399 | 103331 | 7644 | 1231 | 4596 | 88331 |
| | issf mlp | 7633 | 1689 | 6883 | 144270 | 7959 | 1263 | 5183 | 136868 |
| | deepssf | 9120 | 1637 | 5460 | 78603 | 9896 | 1147 | 5106 | 69450 |
| | moveformer | 8780 | 1608 | 5630 | 134593 | 7415 | 1071 | 3907 | 146546 |
| Yanco et al. [361] ( Grus grus ; 346009bb ) | don’t move | 750 | 3495 | 3432 | 36654 | 708 | 3755 | 3879 | 27280 |
| | crw | 705 | 2831 | 3199 | 38501 | 672 | 3082 | 3555 | 29470 |
| | issf linear | 720 | 2774 | 3305 | 39410 | 691 | 3036 | 3809 | 30053 |
| | issf mlp | 735 | 2721 | 3337 | 51747 | 707 | 2943 | 3745 | 37218 |
| | deepssf | 667 | 2671 | 3124 | 37624 | 637 | 2868 | 3496 | 29063 |
| | moveformer | 694 | 2452 | 3276 | 41766 | 622 | 2609 | 3563 | 29954 | 
Table 12 : Energy score results (continued). 
### G.2 Cross-population results 
Figure 5 : Example results evaluating methods that are trained on animals from one study population and evaluated on animals of the same species from a different study population. The MoveBench individual split tests generalization of models to held out individuals from the same study population as those used for training. We explore a further generalization challenge in Fig. 5 of generalizing to new individuals of the same species but from a different study population. To do so, we find all species that appear in more than one study in MoveBench . For every study, we use models trained on that study and evaluate them on the held-out individual test set of each other study containing the same species, and average the results. We evaluate three methods: the correlated random walk baseline, iSSF Linear, and deepSSF. iSSF and deepSSF use the same configuration as the best performing models in our main results, e.g. , they use AlphaEarth features as covariates. Note that we do not include MoveFormer in this comparison because it is trained across studies, while other methods are not. We see that consistently, methods generalize worse to individuals outside their population, an intuitive result given that populations may be observed in very different environments. This may present an interesting challenge for future work. 

### G.3 Per-study MoveFormer 
Figure 6 : Training one MoveFormer model per study per time horizon vs. training one MoveFormer model across all studies for each time horizon. The latter is the published default that is used in our main experiments. MoveFormer is the only method we benchmarked that is designed to train across studies. For comparison with the other methods, which train one model per-study, we also experimented with per-study MoveFormer training. On average, cross-study training was beneficial. See Fig. 6 . 

### G.4 Predicting on candidates vs. grid 
Figure 7 : Comparing forecasts produced by evaluating methods on the full $101\times 101$ evaluation grid vs. only on $100$ points sampled from parametric step-length and turn-angle distributions. The effect of evaluating on the full grid is small for both iSSF and MoveFormer, but introduces additional storage and data loading requirements. By default we evaluate all methods on the same $101\times 101$ grid for fair comparison. This includes iSSF and MoveFormer, which are trained on subsampled “candidate” points and typically predict over a set of candidates as well. In Fig. 7 we compare energy scores when using 100 candidate points instead of the full grid at prediction time. We see that for both methods the effect of full-grid prediction is small, though it is larger for MoveFormer. Because full-grid prediction requires full rasters, rather than subsampled point features, this may be preferable for users developing SSF-style methods. 

### G.5 Probability calibration curves 
Figure 8 : Calibration gaps for all methods across time scales, averaged over all studies. The $y$ -axis shows the difference between how often the true location falls within a predicted region (observed coverage) and how often it is expected to fall within that region (nominal coverage). Positive values indicate overcoverage, negative values indicate undercoverage, and values close to zero indicate good calibration. We assess the calibration of the baselines across time scales in Fig. 8 by comparing how often the true location falls within a predicted region with the probability assigned to that region. For a well-calibrated method, a region containing, e.g. , 90% of the predicted probability mass should contain the true location approximately 90% of the time. Deviations from this expected coverage indicate miscalibration. 

Overall, none of the baselines are consistently well calibrated across time scales and evaluation splits. Most methods overcover at lower nominal coverage levels and undercover at higher nominal coverage levels.
CRW exhibits particularly pronounced overcoverage, especially at shorter time scales. The remaining methods tend to exhibit stronger undercoverage at longer time scales. Calibration is generally poorer under the individual split. 

### G.6 Compute and storage requirements 
We trained 3,360 study-specific models across 147 studies, each evaluating one method at one timescale, and four shared MoveFormer training runs that were trained across all studies at each timescale as in the original implementation.
Baseline and iSSF variants can be run quickly on a CPU, whereas deepSSF and MoveFormer benefit from GPU based training. 

We used a heterogeneous SLURM cluster for our experiments for efficiency but note that a cluster is not required to use the benchmark codebase or reproduce our results.
Our SLURM jobs were allocated 16 CPU cores and 64 GB RAM by default, however this is more than required for most experiments. Baseline and iSSF variants ran CPU-only, whereas deepSSF and MoveFormer used a single GPU on either A100, V100, L40S, H100, H200, RTX3090/3080, A6000, or RTX6000 Ada nodes. 

Unless noted otherwise, the numbers below are median (over studies) wall-clock times of completed tasks, with both training and evaluation included. Note that jobs were assigned to GPU nodes randomly, and run time is affected by both the size of the study and the number of covariates used, so the times below may not be indicative of run time on a particular GPU generally. 

• The “don’t move” baseline took 1.1 min, and the correlated random walk baseline took 1.9 min. 

• Linear iSSF took 6.9 min, and MLP iSSF took 11.2 min. 

• deepSSF took 11.0 min overall. Medians by GPU were 8.4 min on L40S, 9.7 min on H200, 10.7 min on H100, 12.1 min on A100, 13.1 min on A6000,
and 17.3 min on V100. 

• Training the four shared MoveFormer models took 7.3 h (1 h timescale), 13.4 h (12 h), 5.1 h (1 d), and 6.0 h (7 d), each on one A100, for a
total of 31.7 GPU-hours. Subsequent per-study scoring took 4.6 min overall: 4.7 min on A100 and 4.4 min on L40S. 

• The 90th-percentile runtimes were 28.5 min for linear iSSF, 36.0 min for MLP iSSF, 107.1 min for deepSSF, and 55.7 min for MoveFormer
scoring. 

Table 13 : Storage by environmental layer and timescale, summed over all studies. 
| Layer | N bands | 1h GB | 12h GB | 1d GB | 7d GB | All GB |
|---|---|---|---|---|---|---|
| AlphaEarth | 64 | 81.85 | 23.55 | 16.45 | 6.75 | 128.60 |
| Bathymetry | 1 | 0.01 | 0.01 | 0.01 | 0.01 | 0.04 |
| BioClim | 19 | 10.77 | 10.77 | 10.77 | 10.77 | 43.08 |
| Chlorophyll | 1 | 0.22 | 1.70 | 3.50 | 11.41 | 16.83 |
| DEM | 1 | 1.40 | 0.41 | 0.28 | 0.13 | 2.22 |
| Distance to shore | 1 | 0.22 | 0.11 | 0.06 | 0.03 | 0.42 |
| Distance to water | 1 | 1.21 | 0.31 | 0.20 | 0.09 | 1.81 |
| Dynamic World | 9 | 604.10 | 949.59 | 964.36 | – | 2518.05 |
| ERA5 (Daily) | 13 | 9.97 | 63.89 | 131.56 | 440.52 | 645.94 |
| ERA5 (Hourly) | 16 | 12.29 | 78.66 | 161.95 | 542.20 | 795.10 |
| Human Impact Index | 1 | 22.15 | 22.15 | 22.15 | 22.15 | 88.60 |
| HYCOM Surface current | 3 | 0.66 | 5.11 | 10.49 | 34.23 | 50.49 |
| Landsat | 7 | 469.85 | 738.56 | 750.05 | 467.13 | 2425.59 |
| MODIS CVF | 3 | 2.70 | 0.83 | 0.57 | 0.25 | 4.35 |
| MODIS LC | 1 | 0.17 | 0.08 | 0.05 | 0.02 | 0.32 |
| SST | 2 | 0.44 | 3.41 | 7.00 | 22.82 | 33.67 |
| Total | | 1218.01 | 1899.14 | 2079.45 | 1558.51 | 6755.11 | 
The MoveBench Python package enables download of any subset of covariate layers, timescales, and studies. These are downloaded directly from a hosted archive. Storage requirements for each layer and timescale, summed over all 147 studies, are provided in Tab. 13 . All values are for layers in 32-bit floating point precision. We plan to also release quantized versions of every layer that will reduce storage at the cost of some precision. 

All covariates for all timescales for all studies in the benchmark total 6.8 terabytes using 32-bit floating point representations. The most storage intensive layers are the ones with high spatial and temporal resolution (Landsat and Dynamic World). 

However, we foresee that most users of the benchmark will not require all of this data. For instance, they may train models with a subset of covariates and/or for a subset of studies. For example, if one requested only the “lite” covariates (NDVI and DEM) for all studies for all timescales, this would require $\frac{2}{7}\times 2425.59+2.22=695$ GB, as computing NDVI would require downloading only 2 of the 7 Landsat bands (see Tab. 10 ). 16-bit floating point and 8-bit integer quantization would reduce this to 348 GB or 174 GB, respectively, while introducing some rounding errors.
For additional reference, the “lite” set of covariates ( Tab. 2 ) for all timescales of MoveBench -Mini totals approximately 20 gigabytes as 32-bit float. 

For any covariates or timescales not included in our experiments, the MoveBench package also enables downloading arbitrary layers, timescales, and studies (including custom studies that a user can import themselves), via Google Earth Engine.
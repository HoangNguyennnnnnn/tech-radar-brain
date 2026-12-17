---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23737
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# DeCaF: Decoder-Calibrated Flow Matching Preserves Stimulus Information in Synthetic Visual EEG

> Nguồn: https://arxiv.org/abs/2612.23737 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23737v1 Announce Type: new 
Abstract: Generative models of neural activity can now synthesize EEG responses to natural images that closely match recorded trials in their waveforms and spectra. Whether these synthetic responses also carry the information about the image that evoked them, however, has not been tested directly. We address this question with EEG-to-image decoding, measuring how well images are retrieved from synthetic EEG and how well decoders trained on synthetic EEG transfer to real recordings. Under this evaluation, several existing generators lose most of the image-specific information despite matching the signal statistics of real EEG. We introduce Decoder-Calibrated Flow (DeCaF), an image-conditioned flow-matching model that is calibrated during training by a frozen EEG decoder that rewards recoverable stimulus information. On THINGS-EEG2, DeCaF achieves the highest retrieval among the tested generators, its synthetic trials train the decoders that transfer best to real EEG, and it has the lowest spectral distance to recorded single trials. Adding DeCaF trials to the recordings raises top-5 retrieval on averaged real EEG from 71.8% to 82.6%, almost three times the gain of the strongest baseline, and gives the largest gain for single trials as well. These results show that synthetic EEG can complement recorded data, letting neuroscience experiments and visual brain-computer interfaces learn from image collections beyond the recordings that can be collected. Our code is open source and available on https://github.com/moritzandres/decaf.

---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/reduce-reference-bias-and-improve-splice-junction-detection-with-nvidia-parabricks-and-deepsap/
published: "2026-12-08T17:25:01Z"
---

# Reduce Reference Bias and Improve Splice Junction Detection with NVIDIA Parabricks and DeepSAP

> Nguồn: https://developer.nvidia.com/blog/reduce-reference-bias-and-improve-splice-junction-detection-with-nvidia-parabricks-and-deepsap/ · 📅 2026-12-08T17:25:01Z

Data Science 
Reduce Reference Bias and Improve Splice Junction Detection with NVIDIA Parabricks and DeepSAP 
Dec 08, 2026 
By Chelsea Gomatam , TJ Chen , Pankaj Vats , Nikhil Patel and Fadel Berakdar 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
NVIDIA Parabricks v4.8 accelerates RNA-seq alignment with minimap2, achieving a 1.5x speedup on 4 RTX PRO 6000 GPUs by moving seeding to the GPU alongside chaining. 
DeepSAP, an open-source model co-developed by NVIDIA and Genentech, reaches an F1 score of 0.971 for splice-junction detection on the Baruzzo simulated human benchmark and can be combined with aligners such as STAR for higher accuracy. 
Giraffe v1.75.1 in Parabricks v4.8 adds CRAM input and output support, enabling direct integration into existing pipelines while delivering 1.1x faster paired-end and 1.4x faster single-end alignment on 4 RTX PRO 6000 GPUs. 
Parabricks v4.8 also introduces BWA-MEM 0.7.17 compatibility, Hi-C support in fq2bam for genome assembly, and Rubin support with CUDA 13.3.1. 
Next Steps 
Download NVIDIA Parabricks v4.8 from NVIDIA NGC to begin GPU-accelerated genomic analysis. 
Download the DeepSAP container from NVIDIA NGC for enhanced splice-junction detection. 
Join the NVIDIA Parabricks Developer Forum to engage with the community. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Precision medicine is grounded in understanding how unique genetic signatures can change in individuals. These changes can occur throughout the central dogma. Better understanding these changes in DNA and RNA help create powerful tools to further diagnostics and therapeutic discovery. 
One gap that exists is in DNA analysis. Most pipelines align reads to a single linear reference genome assembled largely from one person’s DNA. One sequence can’t represent variation across human populations, so reads that differ from it align poorly, variants are missed or mis-called, and the errors fall hardest on people whose genomes differ most from it, often people from populations underrepresented in genomics. 
Two patients can also carry the same DNA mutation and still respond differently to the same drug, partly because of differences in which genes are active and how they’re expressed through RNA. RNA sequencing (RNA-seq) depends on aligning reads and detecting splice junctions accurately. Splice junctions are critical for core biological processes, and changes can have impact in many disease types including cancer. 
This post covers both with GPU-accelerated tools from NVIDIA. You’ll align RNA-seq reads with minimap2 in NVIDIA Parabricks v4.8 and improve splice-junction detection with NVIDIA DeepSAP, an open-source model co-developed by NVIDIA and Genentech. Then you’ll align DNA reads to a pangenome with Giraffe, which maps against thousands of genomes instead of a single reference. 
Improve RNA-seq alignment with Minimap2 and DeepSAP 
Unlike DNA sequencing, which reveals the genetic variants a person carries, RNA sequencing (RNA-seq) shows which genes are active and creates a more dynamic picture of what is happening in a cell or tissue. 
This is why RNA-seq is particularly valuable for understanding disease and drug efficacy. Gene expression can differ even when two patients carry the same DNA mutation, which helps explain why a tumor is more aggressive in one patient or why they respond better to a specific drug. 
To analyze RNA-seq data, there are widely used tools for alignment, splice junction detection, quantification, and RNA-based variant calling. Parabricks provides GPU-accelerated versions of many of the most widely used RNA-seq tools. 
One of these tools is minimap2, which is most commonly used for long-read RNA alignment. On 4 RTX PRO 6000 GPUs, minimap2 saw a 1.5x speedup, going from 15.6 minutes in v4.7 release to 10.17 in v4.8. Minimap2 now includes seeding that runs on the GPU alongside chaining to reduce the overall CPU load and provide the largest speedups for short-read RNA alignment. 
Get started with minimap2 
# This command assumes all the inputs are in the current working directory and all the outputs go to the same place.
docker run --rm --gpus all --volume $(pwd):/workdir --volume $(pwd):/outputdir \
--workdir /workdir \
nvcr.io/nvidia/clara/clara-parabricks:4.8.0-1 \
pbrun minimap2 \
--preset splice:sr \
--ref /workdir/${REFERENCE_FILE} \
--in-fq /workdir/${INPUT_FASTQ} \
--out-bam /outputdir/${OUTPUT_BAM} 
Another tool for RNA-seq data is DeepSAP, an open-source model co-developed by NVIDIA and Genentech, that improves splice-junction detection, indel identification, and resolution of complex splicing. On the Baruzzo simulated human benchmark, it achieved the highest F1 score (0.971) for splice-junction detection, outperforming other RNA-seq aligners in insertion detection. 
To further improve RNA-seq alignment, developers can combine DeepSAP’s Transcriptome-Guided Genomic Alignment (TGGA) or other trusted aligners like STAR with DeepSAP’s Transformer-based Splice Junction Scoring (TSJS), pairing sensitive alignment with filtering of low-confidence splice junctions to improve accuracy. 
Get started with DeepSAP 
Visit NVIDIA NGC to download the container and see additional steps for running DeepSAP. DeepSAP is currently available as its own standalone container outside of Parabricks v4.8. 
# This command assumes all the inputs are in the current working directory and all the outputs go to the same place.# Pull the DeepSAP Parabricks Docker image
docker pull nvcr.io/nvidia/clara/clara-parabricks-deepsap:latest
# Run DeepSAP
docker run --gpus 1 --ulimit memlock=-1 --ulimit stack=67108864 --rm \
--user "$(id -u):$(id -g)" \
--volume "$(pwd):/workdir:rw" \
nvcr.io/nvidia/clara/clara-parabricks-deepsap:latest \
--mode GSNAP+TSJS \
--out /workdir/ \
--prefix "$OUTPUT_PREFIX" \
--mate_1 "/workdir/$FASTQ1" \
--mate_2 "/workdir/$FASTQ2" \
--fasta "/workdir/$GENOME_FASTA" \
--gtf "/workdir/$GTF" 
Improve pangenome alignment with Giraffe 
A large subset of genomic research was built on DNA from a small subset of individuals, historically of European ancestry. This introduces reference bias and inaccurate or missing variants from underrepresented populations. Giraffe, a pangenome alignment tool developed by researchers at the University of California, Santa Cruz, maps sequence reads against thousands of genomes instead of a single linear reference. 
The latest release of Parabricks v4.8 includes updates to Giraffe v1.75.1, which adds CRAM input and output. This allows it to be slotted into existing pipelines and removes the need for any file conversions, saving time and resources. The update includes more complete detection of large structural variants and faster single-end and paired-end alignment. 
On 4 RTX PRO 6000s, the latest v4.8 release results in 1.1x faster paired-end Giraffe and 1.4x faster single-end Giraffe. Runtime decreased from 30.62 minutes (paired-end) and 11.3 minutes (single-end) in v4.7 to 27.92 minutes (paired-end) and 7.98 minutes (single-end) in v4.8. 
Get started with Giraffe 
# This command assumes all the inputs are in the current working directory and all the outputs go to the same place.
docker run --rm --gpus all --volume $(pwd):/workdir --volume $(pwd):/outputdir \
--workdir /workdir \
nvcr.io/nvidia/clara/clara-parabricks:4.8.0-1 \
pbrun giraffe --read-group "sample_rg1" \
--sample "sample-name" --read-group-library "library" \
--read-group-platform "platform" --read-group-pu "pu" \
--gbz-name /workdir/hprc-v1.1-mc-grch38.d9.gbz \
--dist-name /workdir/hprc-v1.1-mc-grch38.d9.autoindex.1.75.1.dist \
--minimizer-name /workdir/hprc-v1.1-mc-grch38.d9.autoindex.1.75.1.shortread.withzip.min \
--zipcodes-name /workdir/hprc-v1.1-mc-grch38.d9.autoindex.1.75.1.shortread.zipcodes \
--ref-paths /workdir/hprc-v1.1-mc-grch38.d9.paths.sub \
--in-fq /workdir/${INPUT_FASTQ_1} /workdir/${INPUT_FASTQ_2} \
--out-bam /outputdir/${OUTPUT_BAM} 
What’s new in Parabricks 4.8 
The latest release of v4.8 includes updated tools to deliver improvements across workflows to help genomic medicine, diagnostics, and biopharma R&D organizations reduce turnaround time and cost. Parabricks v4.8 is complemented by DeepSAP, a deep learning open-source model co-developed by NVIDIA and Genentech that enhances splice junction detection in RNA-seq data. 
New features: 
Giraffe v1.75.1 with support for CRAM and Ultima tags 
BWA-MEM 0.7.17 compatibility for less re-validation 
Hi-C support in fq2bam for genome assembly 
Rubin support (CUDA 13.3.1) 
Improved features: 
Faster pangenome alignment with Giraffe speedups 
Faster variant calling with DeepVariant speedups 
Faster methylation alignment with fq2bam_meth speedups 
Faster RNA-seq alignment with minimap2 speedups 
More predictable runs: improved reliability for user-set --memory-limit across alignment tools 
Download Parabricks today 
Download NVIDIA Parabricks v4. 8 and the DeepSAP container from NVIDIA NGC to get started with GPU-accelerated genomic analysis and join the conversation on the NVIDIA Parabricks Developer Forum . 

Discuss (0) 

Tags 

Data Science | Developer Tools & Techniques | Healthcare & Life Sciences | Parabricks | Intermediate Technical | Deep dive 

About the Authors 

About Chelsea Gomatam 
Chelsea Gomatam is the product marketing manager for genomics at NVIDIA, where she leads product positioning for NVIDIA accelerated computing and genomics analysis software, including NVIDIA Parabricks. Her product marketing background spans across a range of industries, including e-commerce and FinTech. Prior to NVIDIA, she was the associate director of product marketing at Bolt, where she led go-to-marketing strategy for the e-commerce checkout company. She has also worked at Feedzai, an AI fraud prevention company, and as an account manager at Oracle. Chelsea has a bachelor’s degree from UC Berkeley. View all posts by Chelsea Gomatam 

About TJ Chen 
T.J. leads product management for genomics and biology foundation model research at NVIDIA, including NVIDIA Parabricks, for accelerated genomics analysis on GPU. She is responsible for leveraging NVIDIA expertise in AI, HPC, and data analytics stacks to address genomics workflows with accelerated high-accuracy solutions. 

Before NVIDIA, T.J. led a team at Chan-Zuckerberg Initiative with contributions to the single-cell, imaging, rare disease, and infectious disease communities. Her interests and experience focus on cloud platforms, machine learning, data analysis and interpretation, supporting R&D through to Clinical applications. She received a Ph.D. from Stanford University in Biomedical Informatics and a B.S. in Computer Science/Biology from Duke University. View all posts by TJ Chen 

About Pankaj Vats 
Pankaj Vats, PhD, is senior bioinformatics scientist for NVIDIA Clara Parabricks and serves as an internal subject matter expert with respect to research and development of innovative applications applied to the analysis of large, complex genomic datasets. He has over 15 years of experience in the field of genomics and has contributed significantly to the scientific community with his outstanding research in the field of cancer genomics and precision medicine. View all posts by Pankaj Vats 

About Nikhil Patel 
Nikhil Patel is a product manager for genomics and diagnostics at NVIDIA, including NVIDIA Parabricks, for accelerated genomics analysis on GPU. He is responsible for bringing GPU-accelerated, high-accuracy solutions to sequencing, clinical, and research genomics workflows, working closely with partners and customers across the field. His interests and experience focus on genomics, sequencing technologies, and machine learning, supporting scientific research through to clinical applications. He received a Ph.D. in Genetics from the University of Nottingham and a B.Sc. in Biochemistry and Neuroscience from Keele University. View all posts by Nikhil Patel 

About Fadel Berakdar 
Fadel Berakdar is a high-performance computing engineer at NVIDIA Clara Parabricks, where his research focuses on the development of DeepSAP, an RNA-seq aligner that pairs classical computer science algorithms with Transformer models to detect complex splice junctions in RNA-seq data. Prior to NVIDIA, he developed NovoSplice RNA-seq aligner at Novocraft Technologies. View all posts by Fadel Berakdar 

Comments

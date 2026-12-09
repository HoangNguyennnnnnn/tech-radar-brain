---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/aws-adds-training-and-deployment-forms-to-sagemaker-hyperpod-studio?utm_source=rss
published: "Mon, 07 Dec 2026 21:20:42 GMT"
---

# AWS adds training and deployment forms to SageMaker HyperPod Studio

> Nguồn: https://digestai.news/story/aws-adds-training-and-deployment-forms-to-sagemaker-hyperpod-studio?utm_source=rss · 📅 Mon, 07 Dec 2026 21:20:42 GMT

AWS enables form-based submission of PyTorch and Ray training jobs in SageMaker Studio. 
Model deployment now uses a form interface with sources including JumpStart, S3, and FSx. 
Observability metrics and logs are consolidated in Studio, removing the need for separate Grafana access. 
AWS has introduced new developer experience capabilities for Amazon SageMaker HyperPod, integrating training job submission, model deployment, and observability directly into Amazon SageMaker Studio. Previously, data scientists using HyperPod clusters with Amazon EKS orchestration had to write Kubernetes manifests and run kubectl commands to submit PyTorch or Ray training jobs and deploy models. Now, these tasks can be completed through single-page forms with a live YAML preview, eliminating the need for manual command-line configuration. The update also consolidates monitoring tools. The SageMaker HyperPod Observability add-on now surfaces metrics and logs directly within Studio’s workload detail pages, combining Kubernetes conditions, events, and CloudWatch logs. This allows users to diagnose failures without switching between Amazon Managed Grafana and CloudWatch consoles. Additionally, users with appropriate permissions can define reusable compute configurations as validated presets and manage workload priority through a unified task queue view powered by Kueue. These features are available in AWS Regions where SageMaker HyperPod is supported for EKS-orchestrated clusters. 
Sources: AWS Machine Learning Blog

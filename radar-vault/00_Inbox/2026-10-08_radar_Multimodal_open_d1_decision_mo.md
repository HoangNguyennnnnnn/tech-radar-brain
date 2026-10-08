---
type: rss-capture
created: 2026-10-08
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/blog/LiquidAI/open-d1
published: "Wed, 07 Oct 2026 16:54:33 GMT"
---

# Multimodal open d1 decision models for the edge

> Nguồn: https://huggingface.co/blog/LiquidAI/open-d1 · 📅 Wed, 07 Oct 2026 16:54:33 GMT

Back to Articles 
 Multimodal open d1 decision models for the edge 
 Team Article Published
 October 7, 2026 
 
 
 Upvote 17 
 
 
 
 
 
 
 
 
 
 
 
 
 Aurelien Lac Aurelien-Lac 
 
 
 
 LiquidAI 
 
 
 Fernando Fernandes Neto fernandofernandes 
 
 
 
 LiquidAI 
 
 
 Edoardo Mosca EdoardoMosca 
 
 
 
 LiquidAI 
 
 
 Maxime Labonne mlabonne 
 
 
 
 LiquidAI 
 
 
 Leonie Monigatti iamleonie 
 
 
 
 LiquidAI 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Today, we release two open decision models in our d1 decision model family : d1-3B and d1-omni-600M (experimental). 
 Best decision model under 10B on the Decision Index 0.2.1: d1-3B scores 48.57, ahead of every 4B and 9B model and of Decider 35B-A3B (47.11). 
 Multimodal: d1-3B supports text and images, while d1-omni-600M supports text and images or text and audio 
 Fast: d1-3B answers a question in 16 ms on an NVIDIA Jetson AGX Thor, 26 ms on a Jetson AGX Orin, and 50ms on a Jetson Orin Nano 
 How we built decision models for the edge 
 These open d1 decision models are built on our Liquid Foundation Models (LFMs). Unlike our generative models, decision models don’t produce tokens but answer in a single forward pass. 
 d1-3B and d1-omni-600M are trained from two very different backbones: 
 d1-3B is trained from LFM2.5-VL-3B , our latest VLM, which is decoder-only. It accepts text and images as inputs. 
 d1-omni-600M is trained from LFM2.5-Encoder-350M , a bidirectional encoder. It adds vision and audio encoders to handle all three modalities. It accepts either text and image, or text and audio as inputs. This model is currently in an early research release and is undergoing further development. 
 Benchmark results 
 We benchmarked d1-3B and d1-omni-600M on seven public datasets spanning reading comprehension, toxicity detection, intent classification, medical QA, and cross-lingual understanding. d1-3B achieves a mean score of 82.9, the highest in the table and above Decider 4B. d1-omni-600M scores 78.4, surpassing Decider 2B (77.1) with only a quarter of the parameters. 
 Benchmark d1-omni-600M d1-3B Decider 2B Decider 4B 
 SQuAD 2.0 74.0 83.3 67.7 76.0 
 Civil Comments 95.8 93.3 93.6 92.8 
 MASSIVE intent 86.1 86.9 81.1 88.3 
 PubMedQA 61.3 68.3 65.7 63.3 
 BoolQ 77.7 86.3 87.3 89.0 
 XNLI 74.7 85.6 85.0 88.6 
 PAWS-X 79.5 76.4 59.5 69.8 
 Mean 78.4 82.9 77.1 81.1 
 
 We validated that d1-3B retains the vision capabilities of its LFM2.5-VL-3B backbone on standard vision benchmarks, and that d1-omni-600M handles all three modalities. We do not report any vision or audio benchmarks, as the Decision Index v0.3 includes only a private vision split and audio decision benchmarks are currently an open problem. 
 Speed 
 In collaboration with NVIDIA, we evaluated d1-3B on the NVIDIA stack across NVIDIA GeForce RTX 4090, NVIDIA Jetson AGX Thor, Jetson AGX Orin 64 GB, and Jetson Orin Nano. Since d1-omni-600M is an early research release, we don’t report any speed numbers for it in this release. 
 Edge inference. d1-3B answers a single question in under 50 ms on every measured device. Three questions take only 1.3x the time of one, with the AGX Thor going from 16 ms to 20 ms. 
 One question 3 questions 3.4K-token state 384px image 64 states, packed 
 Apple M5 Pro 30 ms 41 ms 640 ms 62 ms 78 / s 
 Jetson AGX Thor 16 ms 20 ms 220 ms 35 ms 262 / s 
 Jetson AGX Orin 64 GB 26 ms 35 ms 560 ms 83 ms 110 / s 
 Jetson Orin Nano 50 ms 73 ms 1,640 ms 202 ms 38 / s 
 
 GPU inference. On GPU, d1-3B answers a question in under 10 ms and processes a 384px image in under 18 ms on both platforms. 
 One question 3 questions 3.4K-token state 384px image 64 states, packed 
 NVIDIA RTX 4090 8 ms 21 ms 102 ms 17 ms 475 / s 
 AMD MI325X 9 ms 14 ms 44 ms 18 ms 1,106 / s 
 
 How to use open d1 decision models 
 Reach for d1 decision models when you need fast, structured decisions, including multimodal inputs. d1-3B delivers the highest decision quality at its size, while d1-omni-600M fits where footprint matters. 
 Install the dependencies (requires transformers>=5.14 ): 
 pip install "transformers>=5.14" torch torchvision pillow These model ship their own code, so load it with trust_remote_code=True : 
 import io import urllib.request import torch from PIL import Image from transformers import AutoModel

device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu" model = AutoModel.from_pretrained( "LiquidAI/d1-3B" , trust_remote_code= True ,
 dtype=torch.float32 if device == "cpu" else torch.bfloat16).to(device) # Several named questions over one text state, answered in one pass questions = { "refund" : { "type" : "noul" , "instructions" : "Is the customer asking for a refund?" }, "team" : { "type" : "choice" , "instructions" : "Which team should handle this?" , "criteria" : { "billing" : "Charges, refunds, invoices" , "technical" : "App or site faults" , "fraud" : "Suspected unauthorised use" }}, "urgency" : { "type" : "score" , "instructions" : "How urgent is this?" , "criteria" : [ "Can wait" , "Today" , "Blocking the customer now" ]},
} print (model.system_one( "I was charged twice this month, please refund one of them." , questions)) # An image as the whole state url = "http://images.cocodataset.org/val2017/000000039769.jpg" # two cats on a sofa photo = Image. open (io.BytesIO(urllib.request.urlopen(url).read())) print (model.system_one( None , { "cats" : { "type" : "choice" , "instructions" : "How many cats are there?" , "criteria" : { "one" : "One" , "two" : "Two" , "more" : "Three or more" }}},
 images=[photo])) # Many requests, packed together with no padding tickets = [ "Where is my parcel? It was due Monday." , "The app crashes when I open settings." ] print (model.system_one_batch([(t, { "team" : questions[ "team" ]}) for t in tickets])) For brevity, we only include the example for d1-3B. See the d1-omni-600M model card for instructions on how to run it. 
 Get Started with open d1 decision models 
 Both decision models are open-weight and available on Hugging Face today: 
 Download: d1-3B and d1-omni-600M on Hugging Face. 
 Try: run the demos in our System One Arcade Hugging Face Space. 
 We can't wait to see what you build. 
 Citation 
 If you use this work, please cite the release blog: 
 @article{liquidAI2026opend1,
 author = {Liquid AI},
 title = {Open d1: Edge decision models for text, vision, and audio},
 journal = {Liquid AI Blog},
 year = {2026},
 note = {www.liquid.ai/blog/open-d1},
} 
 
 
 Models mentioned in this article 3 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Spaces mentioned in this article 1 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 More from this author 
 
 
 
 
 
 Accelerating vision-language models with LFM2.5-VL-DSpark 
 
 
 
 51 
 September 24, 2026 
 
 
 
 
 
 
 
 
 Up to 3.2x Faster Inference with LFM2.5-DSpark 
 
 
 
 57 
 August 20, 2026 
 
 
 
 
 
 
 Community 
 
 
 liamanderson85 
 about 7 hours ago 
 
 
 
 Intresting work 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 liamanderson85 
 about 7 hours ago • 
 edited about 7 hours ago 
 
 
 
 Why Is My AOL Account Locked? Step-by-Step Unlock and Recovery Guide 
 If you are seeing a message that your ** 1-820-200-7370 AOL account is locked**, 1-820-200-7370 cannot sign in to AOL Mail, or keep getting asked to verify your account, there are several possible reasons. An 1-820-200-7370 AOL account may have a temporary sign-in restriction, a password problem, an account-verification issue, or another security-related access problem. 
 The good news is that an account lock does not necessarily mean your AOL account has been permanently closed. 
 This guide explains ** 1-820-200-7370 why an AOL account gets locked, how to unlock an AOL account, how AOL account recovery works, and 1-820-200-7370 what to do if you cannot sign in**. 
 Why Is My AOL Account Locked? 1-820-200-7370 
 There are several reasons you may be unable to access an AOL account. 
 Common possibilities include: 
 Entering an incorrect password several times 1-820-200-7370 
 Unusual or unfamiliar sign-in activity 
 Attempting to sign in from a new device or location 
 Being asked to complete an additional security verification 
 Having an outdated recovery phone number or email address 
 Forgetting the AOL account password 
 Experiencing repeated AOL login or sign-in errors 
 Having difficulty completing the account recovery process 1-820-200-7370 
 A locked AOL account can therefore be a temporary security or access problem rather than a permanent account closure. 
 AOL Account Locked After Too Many Login Attempts 1-820-200-7370 
 One common situation is entering the wrong AOL password repeatedly. 
 If you have tried several passwords and none of them worked, stop attempting random passwords. Repeated unsuccessful sign-in attempts can make it harder to determine whether the problem is simply an incorrect password or another account-access issue.1-820-200-7370 
 Instead, use AOL's official password recovery process.1-820-200-7370 
 If you know the correct username but cannot remember the password, the appropriate solution is generally to reset the password rather than continue guessing. 
 How to Unlock an AOL Account 
 If your AOL account is locked, start with the following steps.1-820-200-7370 
 Step 1: Confirm Your AOL Username 
 Make sure you are entering the correct AOL email address or username.1-820-200-7370 
 An incorrect username can look like a password problem because the sign-in process will not authenticate the account. 
 Check for: 
 Spelling mistakes1-820-200-7370 
 Missing characters1-820-200-7370 
 Incorrect email domains 
 Extra spaces 
 An old AOL username you no longer use1-820-200-7370 
 Step 2: Check Your Password 
 If you recently changed your password, make sure you are using the newest password rather than an older one saved in your browser or password manager. 
 Do not repeatedly guess passwords. 
 If you cannot remember the password, use AOL's official password-reset process.1-820-200-7370 
 Step 3: Complete Any Security Verification 
 AOL may ask you to complete an additional verification step when you sign in. 
 For example, you may be asked to verify information associated with the account. 
 If you receive a verification prompt, follow the instructions displayed by AOL rather than attempting to bypass the security process. 
 AOL maintains account-recovery information such as a recovery phone number or email address specifically to help users regain access when they encounter account or password problems. 
 Step 4: Use AOL Account Recovery 
 1-820-200-7370 If you cannot sign in normally, use AOL's account-recovery or password-reset options. 1-820-200-7370 Recovery is particularly important if: 
 You forgot your password 
 Your password is no longer working 
 You cannot complete normal AOL login 
 Your account asks for verification 
 You changed phones or email addresses 
 Your recovery information is outdated 
 The recovery options available to you can depend on the information currently associated with your AOL account. 
 What If My AOL Account Is Locked but My Password Is Correct?1-820-200-7370 
 A correct password does not necessarily mean there is no account-access problem. 
 If your password is correct but AOL still prevents you from signing in, look carefully at the message displayed on the screen. 
 You may be dealing with: 
 An account verification request 
 A temporary account lock 
 A security-related sign-in restriction1-820-200-7370 
 A browser or login-session problem1-820-200-7370 
 An account recovery issue 
 In this situation, avoid repeatedly entering the same password. Instead, follow the recovery or verification instructions provided by AOL. 
 AOL Account Locked After Suspicious Activity1-820-200-7370 
 Another possibility is unusual activity associated with the account. 
 For example, you may notice a sign-in problem after: 
 Signing in from a new device 
 Traveling 
 Changing your internet connection 
 Using a different browser 
 Attempting several unsuccessful logins 
 Changing account-security information 
 A security prompt is designed to help protect the account. 1-820-200-7370 If you believe someone else may have accessed your AOL account, prioritize recovering the account and securing the password rather than simply trying to bypass the lock. 1-820-200-7370 
 How to Recover a Locked AOL Email Account 
 If your AOL Mail account is inaccessible, the recovery process generally starts with identifying the account and following the available recovery instructions. 
 Once access has been restored, review the account-security information associated with the account. 
 AOL recommends keeping a valid recovery phone number or email address on the account so that you have a way to verify ownership if you lose your password or encounter an account-verification prompt. 
 What If I Don't Have My Old Recovery Phone Number? 
 1-820-200-7370 This can make account recovery more difficult. 
 If the recovery phone number associated with your AOL account is no longer active, look for another recovery method offered during the official AOL recovery process. 
 Do not give your AOL password or verification codes to an unknown person claiming to be able to unlock the account. 
 After you regain access, update your recovery information. 
 AOL's current account-security instructions allow users to add, replace, or remove recovery phone numbers and email addresses after signing in. 
 AOL Login Not Working After Resetting the Password 
 Sometimes the password has been successfully changed but the AOL login still does not work. 
 Try these basic troubleshooting steps: 
 Close the AOL login page. 
 Open a new browser window. 
 Make sure you are using the correct AOL username. 
 Enter the newly created password carefully. 
 Check that Caps Lock is not causing a problem.1-820-200-7370 
 If necessary, try another supported browser or device. 
 Follow any additional verification instructions shown by AOL. 
 If the problem continues, return to the official AOL account-recovery or support options. 
 AOL Verification Code Not Working 
 If AOL asks you for a verification code, make sure you are using the most recent code. 
 Avoid repeatedly requesting codes and then entering an older code. 
 Also check: 
 Whether the code was sent to the correct recovery method 
 Whether you entered every character correctly 
 Whether a newer verification code has replaced an older one 
 Whether you still have access to the recovery phone or email1-820-200-7370 
 If you cannot complete verification, use the account-recovery options provided by AOL. 
 How to Prevent Your AOL Account From Getting Locked Again 
 Once you regain access, take a few steps to make future recovery easier. 
 Keep Recovery Information Updated 
 Maintain an active recovery phone number or email address. 
 AOL specifically recommends keeping valid recovery information available for situations involving forgotten passwords or account verification. 
 Use a Strong, Unique

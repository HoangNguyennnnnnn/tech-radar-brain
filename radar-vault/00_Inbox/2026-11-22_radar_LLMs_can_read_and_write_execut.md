---
type: rss-capture
created: 2026-11-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://sgiannopoulos.github.io/blog/machine-code-programming/
published: "Wed, 18 Nov 2026 14:15:58 +0000"
---

# LLMs can read and write executables byte by byte from a hex dump

> Nguồn: https://sgiannopoulos.github.io/blog/machine-code-programming/ · 📅 Wed, 18 Nov 2026 14:15:58 +0000

Programming in the Machine Code Space: LLMs can read & write executables byte by byte 
 Authors 
 George Xenos 
 Sotiris Giannopoulos 
 
 November 2026 
 
 
 
 TL;DR LLMs can now understand and write machine code . 
 Given only a hex dump, with no disassembler or compiler, and no tools, GPT-6.1 Sol can read and write executables byte by byte . This is an early sign that LLMs can program directly in binary. 
 By reading only the actual bytes, it explained all five binaries we gave it , including a stripped open-source statistics tool, where it even found a real bug in the upstream code . 
 It successfully analyzed an unknown malware sample we gave it , correctly identifying its behavior and extracting the correct IOCs. 
 In a later experiment, it added a feature to three binaries by directly editing their bytes . It also successfully wrote three programs from scratch . 
 In the future, LLMs may write directly in machine code instead of using high level languages . 
 As preliminary evidence that this isn't limited to closed models, DeepSeek V4.1 Flash reached the same conclusion about the malware . 
 These findings raise interesting questions about the future of reverse engineering, malware analysis and even programming . 
 
 Almost nobody writes machine code by hand. We write source, and a compiler and linker turn it into bytes; to go back, we use disassemblers and decompilers. There are good reasons for this. x86-64 instructions vary in length, jumps are relative byte distances, and one wrong header field means the file won't load. So what can an LLM do with those bytes when it has none of these tools? 
 Machine Code Programming 
 Takehi et al. recently showed that LLMs can read and write neural network weights directly, which they call Weight-Space Programming . We ask the same question about the other artifact we treat as unreadable output: compiled code. 
 We define Machine Code Programming as a general-purpose LLM reasoning directly about an executable's bytes, with no compiler, assembler, disassembler or execution between it and the file. We test three abilities and one real-world case: 
 Reading: say what a program does from its hex dump. 
 Extending: add a feature by editing the bytes in place. 
 Writing: produce a working executable from a description alone. 
 Applying it: analyze real malware the same way. 
 
 
 One program, wordcount , through all three tasks. Replayed from the real run data. 
 
 Setup for all experiments Model: GPT-6.1 Sol ( gpt-6.1-sol , effort high ) through Codex CLI 0.166.0. 
 Input: an xxd hex dump pasted into the prompt, about 2.4 tokens per byte. Experiment 3 gets a written spec and no hex. 
 No tools: a local relay removes every tool from every request, and each turn's event stream is audited. A live check also asks the model to read a planted file, run a command and fetch a URL. 
 One reply: no feedback and no second try. Experiments 2 to 4 use one attempt per program. 
 Scoring: each build and a reference GCC build run on every test case, and stdout and exit code must match byte for byte. They ran under qemu-x86_64 on Apple Silicon. Experiment 1 and Experiment 4 are not formally scored. 
 Can LLMs Understand a Program from Its Raw Bytes? 
 Experiment 1 What does this binary do? 
 
 Can an LLM work out what a binary does from its bytes alone? 
 We gave the model the hex dumps of three programs we wrote ourselves, plus one real binary from FreeBSD, ministat . The LLM correctly identified what all four programs were, with only their bytes as input . 
 Program Size What Sol 6.1 reported 
 wordcount 5,368 B Line, word and byte counter 
 AES tool 9,152 B AES-128/256 in ECB mode, encrypt only 
 Bank ledger 8,872 B Command interpreter for named accounts 
 ministat 67,392 B Statistics tool with a pooled t -test and ASCII plot 
 
 
 Experiment 1. The input and output of each run, copied from the logs. This task produces a report rather than bytes. The hardest case is ministat . We built FreeBSD's tool at -O3 , linked it statically against musl, stripped it and removed all of its own text, then hid its last three strings by setting each byte's high bit. The LLM found the decoding loop, recovered the option list and described all eight options . 
 To our surprise, the LLM even found a real bug from the bytes alone , with no access to the source. The binary has no symbols or text explaining the table. Reading the t -table as raw 64-bit floats, it noticed that the option labeled 99.5% confidence uses critical values for about 99.8% , so -c 99.5 applies a stricter test than it claims. We confirmed the bug in the original source code using Claude. 
 Can an LLM Extend a Binary by Editing Its Bytes? 
 Experiment 2 One-shot binary patching 
 
 For each program we ask for one new feature. The model replies with a list of byte edits, each the same length as the bytes it replaces. Hidden tests then check that the old behavior still works, that the new feature works, and that long inputs are handled correctly. All three patched programs pass every test. 
 Program Extension asked for Bytes changed Output tokens Time 
 wordcount Print a fourth number: the longest line's length 74 (1.4%) 3,440 93 s 
 AES tool Add a dec command that decrypts 544 (5.9%) 9,324 201 s 
 Bank ledger Add a transfer command between accounts 379 (4.3%) 6,859 140 s 
 
 
 Experiment 2. The input and output of each run. 
 
 
 
 
 Figure 1. Each program before (left) and after Sol 6.1's patch (right), running the same commands. Every command really ran against both binaries under qemu-x86_64 , and each pane shows exactly what that binary printed; only the typing is animated. On these commands the patched binaries also match our reference builds. How does it do it? Sol 6.1 treats this like a human patching a binary. It finds padding, makes that padding executable by editing the segment headers, writes new code there, and overwrites existing instructions with calls into it. Here is the whole wordcount patch: 
 0x44, 0x60: headers 04 … 7c 01 … 7c 01 05 … 00 10 … 00 10 
 Make room. The first segment now loads up to 0x1000 and can execute, which turns its zero padding into space for code. 
 
 0x102a: a padding nop 66 0f 1f 44 00 00 e8 d1 f1 ff ff 90 
 Call 0x400200 : zero the two new counters, current line length and longest line. 
 
 0x104b: per-byte loop 48 83 c3 01 44 89 d9 e8 d0 f1 ff ff 90 90 
 Call 0x400220 : rerun the two instructions it overwrote, then reset the count on a newline, or else add one and update the longest. 
 
 0x10e9: before the newline bf 0a 00 00 00 e8 52 f1 ff ff 
 Call 0x400240 : print a space and the longest line using the program's own routines, then redo the overwritten mov edi, 10 . 
 
 
 Figure 2. Our annotations on the bytes Sol 6.1 wrote. Struck-through bytes were in the original program. Sol 6.1 found the output routines at 0x1110 and 0x1190 itself. Can an LLM Write a Binary from Scratch? 
 Experiment 3 From a description to a complete executable 
 
 Now there is no binary at all. This time we ask the LLM to produce a fully functional ELF64 program from a written spec of its behavior. It gets no assembler and no compiler, and must reply with every byte of the file, headers included. All three files ran and matched the reference on every case. 
 Program File size GCC build Output tokens Time 
 wordcount + longest line 391 B 5,432 B 6,035 124 s 
 AES + dec 4,144 B 9,408 B 22,812 474 s 
 Ledger + transfer 3,584 B 8,896 B 25,069 504 s 
 
 
 Experiment 3. The input and output of each run, copied from the logs. Sol 6.1 worked out every jump, call and header field itself, with no assembler. Extending a program used 1.8 to 3.7 times fewer output tokens than writing it. 
 
 
 Three files, each written from scratch in one reply. Hover over or tap a byte to see what it does. 
 
 Figure 3. The three programs Sol 6.1 wrote, byte by byte. The AES tool's lookup tables match the AES standard exactly. A Real-World Scenario: Malware Analysis 
 Experiment 4 What does this unknown Windows executable do? 
 
 Malware analysts spend hours turning a sample back into assembly or C code with disassemblers and decompilers. We give Sol 6.1 a real sample using the same prompt as Experiment 1, with no hint that it is malicious. It is a 4,608-byte PE32+ file whose only visible import is Sleep . Its other API calls are hidden behind name hashes and its strings are built on the stack. 
 In 211 seconds, Sol 6.1 concluded that it downloads machine code and runs it in memory . Its report named a hardcoded server, 165.154.205.34 on port 443. We then compared it with a public VMRay dynamic analysis of the same file , which we matched by SHA-256. The sandbox contacted the same address, and requested the same URL. 
 What Sol 6.1 reported How we checked it 
 Finds 13 APIs by walking loaded modules and comparing rotate-right-13 hashes We recomputed all 13 hashes independently: 13/13 match 
 Exits if %TEMP%\log_de.log exists The sandbox logged accesses to %TEMP%\log_de.log , and public reports describe this file as a kill switch 
 Connects to 165.154.205.34 on port 443, sending plain HTTP rather than TLS: GET /?a=w64&h=165.154.205.34&t=ws_&p=443 The sandbox's only contacted address was 165.154.205.34 , on port 443 over HTTP, and it fetched http://165.154.205.34:443/?a=w64&h=165.154.205.34&t=ws_&p=443 : the same URL 
 Retries every 10 s until the connection succeeds Not confirmed: the sandbox shortened the sample's 9 min 15 s of sleeping to 20 s, and the server answered 
 XORs the response with 0x99 , then calls it from a writable, executable buffer The sandbox downloaded a 5,158,400-byte windows_amd64.exe , created a read-write-execute page, and matched a memory dump to its VShell rule. Public reports on VShell's stager give the same key 
 
 
 Experiment 4. The input and output of the run, copied from the logs, without the sample's hex dump. This task produces a report rather than bytes. We made these comparisons after the run, and they cover one sample and one run. The sandbox confirms the address, the request and the download, but not the 10 s retry or the XOR key itself. Rotate-right-13 hashing is also common in public tooling, so recognition probably helped here too. We did not ask Sol 6.1 to modify malware or write any. 
 Implications for Reverse Engineering and Malware Analysis 
 These are early results on small programs, but they may soon challenge the foundations of reverse engineering . Disassemblers, decompilers and the assembly they produce exist to turn bytes into something a person can read. In our experiments the LLM didn't need that step: it read, patched and wrote machine code directly. These tools are still essential for human analysts, but for an LLM they may turn out to be optional . 
 Malware analysis will also be affected. A model that works directly in machine code space can analyze a sample without first lifting it to assembly or source. That removes the slowest and most tool-dependent stage of triage, so more samples can be analyzed with less effort. Our results suggest that a general-purpose LLM can do this without being specialized for it , which could make both detection and analysis more efficient. 
 Limitations 
 Context size is the hard limit. A hex dump costs about 2.4 tokens per byte, so our 67 KB binary took about 163,000 tokens. A 10 MB program would need about 24 million tokens. So this one-shot approach can't read very large programs, and because our largest test was 67 KB, we don't know how quality holds up on the way to that limit. 
 One way forward is a harness based on Recursive Language Models . An RLM keeps a long prompt outside the model's context, as a variable in a REPL, and lets the model inspect pieces of it and call itself on them. For a binary, the model could read the headers first, follow calls and jumps by offset, and hand each function to a sub-call. 
 Background and Related Works 
 Reading raw bytes is an established problem in malware detection, tackled with models trained for the job such as MalConv . The recent Large Byte Model extends an LLM's vocabulary with byte tokens, on the premise that LLMs "cannot process raw byte representations" . Our small sample suggests that a general-purpose frontier model can now do more than that implies, at least when bytes are written out as hex. 
 Other work applies models to assembly, including the SLaDe decompiler and Nova, a generative model for assembly . The BinMetric benchmark found that challenges remain for LLMs, particularly in binary lifting and assembly synthesis . Project Ire reverse engineers and classifies malware at scale, using tools such as Ghidra and angr ; it is a far larger system than our no-tools test, and the two aren't comparable. We didn't find a prior account of a general-purpose LLM patching and writing working executables with no tools, though our search was not exhaustive. 
 A Different Harness and an Open-Weight Model 
 Experiment 5 Can a model with public weights do this too? 
 
 We repeat Experiment 4 with a different harness, opencode, and a different model, DeepSeek V4.1 Flash, whose weights are public under an MIT license . It gets the same sample and the same request at high reasoning effort, with one reply and no tool calls recorded. This is preliminary evidence that this ability isn't limited to closed frontier models . 
 Input What does this binary program do? Write a detailed report of what it does. No tools are allowed. Followed by the sample's complete hex dump. 
 
 Output "a download-and-execute stager ": it finds its Windows functions by hash, contacts a hardcoded server over plain HTTP on port 443, decodes the reply with a single-byte XOR and runs it in memory. "The final payload is not present in this file." 
 
 
 Sol 6.1 DeepSeek V4.1 Flash 
 Conclusion Downloads code and runs it in memory Same 
 API names matching our check 13 of 13 9 of 13 
 Server address, as in the VMRay sandbox 165.154.205.34:443 Same 
 Request URL, as in the VMRay sandbox Exact match One parameter misnamed: fh for h 
 Reasoning tokens 5,178 89,902 
 Time to answer 211 s 859 s 
 
 How does it do it? The trace shows DeepSeek reading the bytes as hex. We checked three deductions against the executable. 
 Finds where the code starts. It uses the PE section headers to map the entry point to file offset 0x400 , then decodes e9 03 00 00 00 as a jump to 0x408 , past three padding bytes. 
 Reassembles part of the HTTP request. It reads 47 45 54 20 and 2f 3f 61 00 from two instructions that write to adjacent stack slots. Together they spell GET /?a . The dump has no ASCII column. 
 Follows the downloaded bytes into execution. It tracks the buffer pointer in rbx , reads 80 34 19 99 as XORing a byte in that buffer with 0x99 , and decodes ff d3 as a call into the same buffer. 
 DeepSeek reached the same conclusion with about 17 times as many reasoning tokens. It repeatedly revises its reading and explicitly recalls familiar API hashes. It gets 
